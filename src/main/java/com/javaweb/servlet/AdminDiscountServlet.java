package com.javaweb.servlet;


import com.javaweb.utils.ViewResolver;
import com.javaweb.dao.DiscountDAO;
import com.javaweb.dao.LogHeThongDAO;
import com.javaweb.model.MaGiamGia;
import com.javaweb.model.NguoiDung;
import com.javaweb.utils.ValidationUtils;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;
import java.math.BigDecimal;
import java.sql.Timestamp;
import java.text.SimpleDateFormat;
import java.util.List;
import java.util.logging.Level;
import java.util.logging.Logger;

@WebServlet(urlPatterns = {"/admin/discounts", "/admin/discounts/add", "/admin/discounts/edit", "/admin/discounts/delete"})
public class AdminDiscountServlet extends HttpServlet {
    private static final Logger LOGGER = Logger.getLogger(AdminDiscountServlet.class.getName());

    private DiscountDAO discountDAO;
    private final LogHeThongDAO logDAO = new LogHeThongDAO();

    @Override
    public void init() throws ServletException {
        discountDAO = new DiscountDAO();
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        NguoiDung user = com.javaweb.utils.AuthUtil.requireAdmin(request, response);
        if (user == null) {
            return;
        }
        com.javaweb.utils.CSRFUtils.getToken(request.getSession(false));

        String path = request.getServletPath();
        String action = request.getParameter("action");
        if ("/admin/discounts/add".equals(path) || "add".equals(action) || "new".equals(action)) {
            request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "discount_form")).forward(request, response);
        } else if ("/admin/discounts/edit".equals(path) || "edit".equals(action)) {
            String code = request.getParameter("code");
            MaGiamGia mg = discountDAO.getDiscountByCode(code);
            if (mg != null) {
                request.setAttribute("discount", mg);
                request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "discount_form")).forward(request, response);
            } else {
                response.sendRedirect(request.getContextPath() + "/admin/discounts");
            }
        } else {
            List<MaGiamGia> list = discountDAO.getAllDiscounts();
            request.setAttribute("discounts", list);
            request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "manage_discount")).forward(request, response);
        }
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

        String path = request.getServletPath();
        String action = request.getParameter("action");
        
        boolean isAjax = com.javaweb.utils.AjaxResponseUtil.isAjaxRequest(request);
        if ("/admin/discounts/delete".equals(path) || "delete".equals(action)) {
            boolean ok = false;
            String msg = "Xóa mã giảm giá thất bại. Vui lòng kiểm tra lại liên kết dữ liệu.";
            int deletedId = 0;
            try {
                int id = Integer.parseInt(request.getParameter("id"));
                deletedId = id;
                ok = discountDAO.deleteDiscount(id);
                if (ok) {
                    logDAO.insertLog(currentUser.getMaNguoiDung(), "Xóa mã giảm giá #" + id, "MA_GIAM_GIA");
                    msg = "Xóa mã giảm giá thành công.";
                    session.setAttribute("successMessage", msg);
                } else {
                    msg = "Xóa mã giảm giá thất bại (có thể mã đang được liên kết với đơn hàng).";
                    session.setAttribute("errorMessage", msg);
                }
            } catch (Exception e) {
                LOGGER.log(Level.SEVERE, "Lỗi xóa mã giảm giá: " + e.getMessage(), e);
                session.setAttribute("errorMessage", msg);
            }
            if (isAjax) {
                if (ok) {
                    com.javaweb.utils.AjaxResponseUtil.writeSuccess(response, msg, java.util.Map.of("id", deletedId, "action", "delete"));
                } else {
                    com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "DISCOUNT_DELETE_FAILED", msg);
                }
                return;
            }
            response.sendRedirect(request.getContextPath() + "/admin/discounts");
            return;
        }

        try {
            String programType = request.getParameter("programType");
            boolean isFlashSale = "FLASH_SALE".equalsIgnoreCase(programType) || "true".equalsIgnoreCase(request.getParameter("isFlashSale"));

            String maCode = request.getParameter("maCode");
            BigDecimal giaTriGiam = ValidationUtils.parseCurrency(request.getParameter("giaTriGiam"));
            BigDecimal donToiThieu = ValidationUtils.parseCurrency(request.getParameter("donToiThieu"));
            int soLuong = ValidationUtils.parseIntSafe(request.getParameter("soLuongDung"), 0);
            int loaiGiamGia = ValidationUtils.parseIntSafe(request.getParameter("loaiGiamGia"), 0);

            String encodedCode = maCode != null
                    ? java.net.URLEncoder.encode(maCode.trim(), java.nio.charset.StandardCharsets.UTF_8)
                    : "";
            String redirectTarget = "/admin/discounts/edit".equals(path)
                    ? "/admin/discounts/edit?code=" + encodedCode
                    : "/admin/discounts/add";

            if (maCode == null || maCode.trim().isEmpty()) {
                session.setAttribute("errorMessage", "Mã code giảm giá không được để trống!");
                response.sendRedirect(request.getContextPath() + redirectTarget);
                return;
            }
            if (donToiThieu.compareTo(BigDecimal.ZERO) < 0) {
                session.setAttribute("errorMessage", "Giá trị đơn tối thiểu không được nhỏ hơn 0!");
                response.sendRedirect(request.getContextPath() + redirectTarget);
                return;
            }
            if (loaiGiamGia == 1 && (giaTriGiam.compareTo(BigDecimal.ZERO) <= 0 || giaTriGiam.compareTo(BigDecimal.valueOf(100)) > 0)) {
                session.setAttribute("errorMessage", "Giá trị giảm theo phần trăm phải nằm trong khoảng từ 1% đến 100%!");
                response.sendRedirect(request.getContextPath() + redirectTarget);
                return;
            }
            if (loaiGiamGia == 0 && giaTriGiam.compareTo(BigDecimal.ZERO) <= 0) {
                session.setAttribute("errorMessage", "Giá trị giảm cố định bằng tiền phải lớn hơn 0 đồng!");
                response.sendRedirect(request.getContextPath() + redirectTarget);
                return;
            }
            if (soLuong <= 0) {
                session.setAttribute("errorMessage", "Số lượng sử dụng phải lớn hơn 0!");
                response.sendRedirect(request.getContextPath() + redirectTarget);
                return;
            }

            Timestamp ngayBatDau = null;
            Timestamp ngayHetHan = null;

            if (isFlashSale) {
                // Hỗ trợ cả 2 dạng: (startDate, startHour, startMinute) hoặc ngayBatDau ISO string
                String startDate = request.getParameter("startDate");
                String startHour = request.getParameter("startHour");
                String startMinute = request.getParameter("startMinute");

                String endDate = request.getParameter("endDate");
                String endHour = request.getParameter("endHour");
                String endMinute = request.getParameter("endMinute");

                if (startDate != null && !startDate.trim().isEmpty() && startHour != null && startMinute != null) {
                    int sH = Math.max(0, Math.min(23, Integer.parseInt(startHour.trim())));
                    int sM = Math.max(0, Math.min(59, Integer.parseInt(startMinute.trim())));
                    String sTimeStr = String.format("%s %02d:%02d:00", startDate.trim(), sH, sM);
                    SimpleDateFormat sdfFull = new SimpleDateFormat("yyyy-MM-dd HH:mm:ss");
                    ngayBatDau = new Timestamp(sdfFull.parse(sTimeStr).getTime());
                } else if (request.getParameter("ngayBatDau") != null && !request.getParameter("ngayBatDau").trim().isEmpty()) {
                    String sStr = request.getParameter("ngayBatDau").trim();
                    SimpleDateFormat sdfIso = new SimpleDateFormat(sStr.contains("T") ? "yyyy-MM-dd'T'HH:mm" : "yyyy-MM-dd HH:mm:ss");
                    ngayBatDau = new Timestamp(sdfIso.parse(sStr).getTime());
                } else {
                    ngayBatDau = new Timestamp(System.currentTimeMillis());
                }

                if (endDate != null && !endDate.trim().isEmpty() && endHour != null && endMinute != null) {
                    int eH = Math.max(0, Math.min(23, Integer.parseInt(endHour.trim())));
                    int eM = Math.max(0, Math.min(59, Integer.parseInt(endMinute.trim())));
                    String eTimeStr = String.format("%s %02d:%02d:00", endDate.trim(), eH, eM);
                    SimpleDateFormat sdfFull = new SimpleDateFormat("yyyy-MM-dd HH:mm:ss");
                    ngayHetHan = new Timestamp(sdfFull.parse(eTimeStr).getTime());
                } else if (request.getParameter("ngayHetHan") != null && !request.getParameter("ngayHetHan").trim().isEmpty()) {
                    String eStr = request.getParameter("ngayHetHan").trim();
                    SimpleDateFormat sdfIso = new SimpleDateFormat(eStr.contains("T") ? "yyyy-MM-dd'T'HH:mm" : "yyyy-MM-dd HH:mm:ss");
                    ngayHetHan = new Timestamp(sdfIso.parse(eStr).getTime());
                }

                // Server-side validation: Chặn kết thúc <= bắt đầu
                if (ngayHetHan == null || ngayBatDau == null || !ngayHetHan.after(ngayBatDau)) {
                    session.setAttribute("errorMessage", "Thời gian kết thúc Flash Sale phải sau thời gian bắt đầu!");
                    response.sendRedirect(request.getContextPath() + redirectTarget);
                    return;
                }
            } else {
                // Mã Giảm Giá thông thường: Giữ nguyên cơ chế hiện tại 100%
                String dateStr = request.getParameter("ngayHetHan");
                if (dateStr != null && !dateStr.trim().isEmpty()) {
                    SimpleDateFormat sdf = new SimpleDateFormat(dateStr.contains("T") ? "yyyy-MM-dd'T'HH:mm" : "yyyy-MM-dd");
                    java.util.Date parsedDate = sdf.parse(dateStr.trim());
                    ngayHetHan = new Timestamp(parsedDate.getTime());
                }
                ngayBatDau = null;
            }

            MaGiamGia mg = new MaGiamGia();
            mg.setMaCode(maCode.trim().toUpperCase());
            mg.setGiaTriGiam(giaTriGiam);
            mg.setDonToiThieu(donToiThieu);
            mg.setSoLuongDung(soLuong);
            mg.setLoaiGiamGia(loaiGiamGia);
            mg.setNgayHetHan(ngayHetHan);
            mg.setFlashSale(isFlashSale);
            mg.setNgayBatDau(ngayBatDau);

            if ("/admin/discounts/add".equals(path)) {
                if (discountDAO.insertDiscount(mg)) {
                    String logMsg = (isFlashSale ? "Tạo Flash Sale mới: " : "Thêm mã giảm giá mới: ") + mg.getMaCode();
                    logDAO.insertLog(currentUser.getMaNguoiDung(), logMsg, "MA_GIAM_GIA");
                    session.setAttribute("successMessage", (isFlashSale ? "⚡ Tạo chương trình Flash Sale thành công!" : "💰 Thêm mã giảm giá thành công!"));
                } else {
                    session.setAttribute("errorMessage", "Thêm chương trình thất bại (Mã code có thể đã tồn tại).");
                }
            } else if ("/admin/discounts/edit".equals(path)) {
                mg.setMaGiamGia(ValidationUtils.parseIntSafe(request.getParameter("maGiamGia"), 0));
                if (discountDAO.updateDiscount(mg)) {
                    String logMsg = (isFlashSale ? "Cập nhật Flash Sale #" : "Cập nhật mã giảm giá #") + mg.getMaGiamGia();
                    logDAO.insertLog(currentUser.getMaNguoiDung(), logMsg, "MA_GIAM_GIA");
                    session.setAttribute("successMessage", (isFlashSale ? "⚡ Cập nhật Flash Sale thành công!" : "💰 Cập nhật mã giảm giá thành công!"));
                } else {
                    session.setAttribute("errorMessage", "Cập nhật thất bại.");
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
            session.setAttribute("errorMessage", "Có lỗi xảy ra khi lưu mã giảm giá. Vui lòng kiểm tra lại thông tin.");
        }
        
        response.sendRedirect(request.getContextPath() + "/admin/discounts");
    }
}
