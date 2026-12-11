package com.javaweb.servlet;


import com.javaweb.utils.ViewResolver;
import com.javaweb.dao.LogHeThongDAO;
import com.javaweb.model.LogHeThong;
import com.javaweb.model.NguoiDung;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;
import java.io.PrintWriter;
import java.nio.charset.StandardCharsets;
import java.util.List;

@WebServlet(name = "AdminAuditLogServlet", urlPatterns = {"/admin/logs"})
public class AdminAuditLogServlet extends HttpServlet {
    private final LogHeThongDAO logDAO = new LogHeThongDAO();
    private static final int PAGE_SIZE = 25;

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        NguoiDung currentUser = com.javaweb.utils.AuthUtil.requireAdmin(request, response);
        if (currentUser == null) {
            return;
        }

        String action = request.getParameter("action");
        String keyword = request.getParameter("keyword");
        String targetTable = request.getParameter("table");
        String fromDate = request.getParameter("fromDate");
        String toDate = request.getParameter("toDate");

        if ("export".equals(action)) {
            exportLogsToCsv(response, keyword, targetTable, fromDate, toDate);
            return;
        }

        int page = 1;
        String pageStr = request.getParameter("page");
        if (pageStr != null && !pageStr.trim().isEmpty()) {
            try {
                page = Math.max(1, Integer.parseInt(pageStr.trim()));
            } catch (NumberFormatException ignored) {}
        }

        int offset = (page - 1) * PAGE_SIZE;
        List<LogHeThong> logs;
        int totalLogs;

        boolean hasFilter = (keyword != null && !keyword.trim().isEmpty()) ||
                           (targetTable != null && !targetTable.trim().isEmpty() && !"ALL".equalsIgnoreCase(targetTable)) ||
                           (fromDate != null && !fromDate.trim().isEmpty()) ||
                           (toDate != null && !toDate.trim().isEmpty());

        if (hasFilter) {
            logs = logDAO.searchLogs(keyword, targetTable, fromDate, toDate, PAGE_SIZE, offset);
            totalLogs = logDAO.countSearchLogs(keyword, targetTable, fromDate, toDate);
        } else {
            logs = logDAO.getAllLogs(PAGE_SIZE, offset);
            totalLogs = logDAO.countAllLogs();
        }

        int totalPages = (int) Math.ceil((double) totalLogs / PAGE_SIZE);
        List<String> distinctTables = logDAO.getDistinctTables();

        request.setAttribute("logs", logs);
        request.setAttribute("distinctTables", distinctTables);
        request.setAttribute("currentPage", page);
        request.setAttribute("totalPages", totalPages);
        request.setAttribute("totalLogs", totalLogs);
        request.setAttribute("keyword", keyword);
        request.setAttribute("selectedTable", targetTable);
        request.setAttribute("fromDate", fromDate);
        request.setAttribute("toDate", toDate);

        request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "manage_logs")).forward(request, response);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        NguoiDung currentUser = com.javaweb.utils.AuthUtil.requireAdmin(request, response);
        if (currentUser == null) {
            return;
        }

        if (!com.javaweb.utils.CSRFUtils.validateToken(request)) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return;
        }

        HttpSession session = request.getSession(false);
        String action = request.getParameter("action");
        if ("delete".equals(action)) {
            String idStr = request.getParameter("id");
            if (idStr != null) {
                try {
                    int id = Integer.parseInt(idStr.trim());
                    logDAO.deleteLog(id);
                    try {
                        logDAO.insertLog(currentUser.getMaNguoiDung(), "Xóa bản ghi nhật ký #" + id, "LOG_HE_THONG");
                    } catch (Exception ignored) {}
                    if (session != null) session.setAttribute("successMessage", "Xóa bản ghi nhật ký thành công!");
                } catch (NumberFormatException ignored) {}
            }
        } else if ("clearAll".equals(action)) {
            String confirmClear = request.getParameter("confirmClear");
            if (!"DELETE_ALL_LOGS".equals(confirmClear)) {
                if (session != null) {
                    session.setAttribute("errorMessage", "Thao tác bị từ chối: Vui lòng nhập chính xác mã xác nhận DELETE_ALL_LOGS để xóa nhật ký kiểm toán.");
                }
            } else {
                logDAO.clearAllLogs();
                try {
                    logDAO.insertLog(currentUser.getMaNguoiDung(), "CẢNH BÁO BẢO MẬT: Toàn bộ nhật ký hệ thống đã được dọn sạch bởi Quản trị viên (ID: " + currentUser.getMaNguoiDung() + " - " + currentUser.getHoTen() + ")", "LOG_HE_THONG");
                } catch (Exception ignored) {}
                if (session != null) session.setAttribute("successMessage", "Đã dọn dẹp nhật ký hệ thống và khởi tạo nhật ký bảo mật mới!");
            }
        }

        response.sendRedirect(request.getContextPath() + "/admin/logs");
    }

    private void exportLogsToCsv(HttpServletResponse response, String keyword, String targetTable, String fromDate, String toDate) throws IOException {
        List<LogHeThong> logs = logDAO.searchLogs(keyword, targetTable, fromDate, toDate, 5000, 0);
        response.setContentType("text/csv; charset=UTF-8");
        response.setHeader("Content-Disposition", "attachment; filename=\"audit_logs_" + System.currentTimeMillis() + ".csv\"");

        // Write UTF-8 BOM BEFORE constructing PrintWriter
        response.getOutputStream().write(0xEF);
        response.getOutputStream().write(0xBB);
        response.getOutputStream().write(0xBF);

        try (PrintWriter writer = new PrintWriter(response.getOutputStream(), true, StandardCharsets.UTF_8)) {
            writer.println("Mã Log,Mã Người Dùng,Bảng Tác Động,Hành Động,Thời Gian");
            for (LogHeThong log : logs) {
                String uid = log.getMaNguoiDung() != null ? String.valueOf(log.getMaNguoiDung()) : "Hệ thống";
                String tbl = escapeCsvCell(log.getBangTacDong());
                String act = escapeCsvCell(log.getHanhDong());
                String time = escapeCsvCell(log.getThoiGian() != null ? log.getThoiGian().toString() : "");
                writer.println(String.format("%d,\"%s\",\"%s\",\"%s\",\"%s\"", log.getMaLog(), escapeCsvCell(uid), tbl, act, time));
            }
        }
    }

    private String escapeCsvCell(String value) {
        if (value == null) return "";
        String str = value.replace("\r\n", " ").replace("\r", " ").replace("\n", " ");
        if (!str.isEmpty()) {
            char first = str.charAt(0);
            if (first == '=' || first == '+' || first == '-' || first == '@' || first == '\t' || first == '\r') {
                str = "'" + str;
            }
        }
        return str.replace("\"", "\"\"");
    }
}
