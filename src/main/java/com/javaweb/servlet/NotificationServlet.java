package com.javaweb.servlet;

import com.javaweb.dao.ThongBaoDAO;
import com.javaweb.dao.UserDAO;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.ThongBao;
import com.javaweb.utils.AdminServletHelper;
import com.javaweb.utils.AjaxResponseUtil;
import com.javaweb.utils.AuthUtil;
import com.javaweb.utils.CSRFUtils;
import com.javaweb.utils.RedirectUtil;
import com.javaweb.utils.ValidationUtils;
import com.javaweb.utils.ViewResolver;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.TimeZone;

@WebServlet(name = "NotificationServlet", urlPatterns = {
        "/notifications", "/notifications/read", "/notifications/read-all", "/admin/notifications"
})
public class NotificationServlet extends HttpServlet {
    private final ThongBaoDAO thongBaoDAO = new ThongBaoDAO();
    private final UserDAO userDAO = new UserDAO();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        boolean isAdminRoute = isAdminRoute(request);
        HttpSession session = request.getSession();
        NguoiDung user = isAdminRoute
                ? AuthUtil.requireAdmin(request, response)
                : (NguoiDung) session.getAttribute("user");

        if (user == null) {
            if (!isAdminRoute) {
                if ("unread-count".equals(request.getParameter("action")) || "recent".equals(request.getParameter("action"))
                        || "list".equals(request.getParameter("action"))) {
                    AjaxResponseUtil.writeError(response, HttpServletResponse.SC_UNAUTHORIZED, "UNAUTHORIZED", "Chưa đăng nhập.");
                    return;
                }
                response.sendRedirect(request.getContextPath() + "/login?redirect=" + request.getContextPath() + "/notifications");
            }
            return;
        }

        String action = request.getParameter("action");
        if ("unread-count".equals(action)) {
            int count = thongBaoDAO.getUnreadCount(user.getMaNguoiDung());
            session.setAttribute("unreadNotificationCount", count);
            if (AjaxResponseUtil.isAjaxRequest(request)) {
                AjaxResponseUtil.writeSuccess(response, "OK", Map.of("unreadCount", count));
            } else {
                response.setContentType("text/plain;charset=UTF-8");
                response.getWriter().write(String.valueOf(count));
            }
            return;
        }

        if ("recent".equals(action) || "list".equals(action)) {
            int limit = 10;
            if ("list".equals(action)) {
                limit = 50;
            }
            String limitParam = request.getParameter("limit");
            if (limitParam != null && !limitParam.trim().isEmpty()) {
                try {
                    limit = Math.max(1, Math.min(50, Integer.parseInt(limitParam.trim())));
                } catch (NumberFormatException ignored) {
                }
            }
            List<ThongBao> items = "list".equals(action)
                    ? thongBaoDAO.getNotificationsByUserId(user.getMaNguoiDung())
                    : thongBaoDAO.getRecentNotifications(user.getMaNguoiDung(), limit);
            int unreadCount = thongBaoDAO.getUnreadCount(user.getMaNguoiDung());
            session.setAttribute("unreadNotificationCount", unreadCount);
            String csrfToken = CSRFUtils.getToken(session);

            SimpleDateFormat fmt = new SimpleDateFormat("dd/MM HH:mm");
            fmt.setTimeZone(TimeZone.getTimeZone("Asia/Ho_Chi_Minh"));
            List<Map<String, Object>> payloadItems = new ArrayList<>();
            for (ThongBao tb : items) {
                Map<String, Object> m = new LinkedHashMap<>();
                m.put("id", tb.getMaThongBao());
                m.put("title", tb.getTieuDe() != null ? tb.getTieuDe() : "");
                m.put("content", tb.getNoiDung() != null ? tb.getNoiDung() : "");
                m.put("type", tb.getLoaiThongBao() != null ? tb.getLoaiThongBao() : "SYSTEM");
                m.put("link", tb.getLienKet() != null ? tb.getLienKet() : "");
                m.put("read", tb.isDaDoc());
                m.put("time", tb.getNgayTao() != null ? fmt.format(tb.getNgayTao()) : "");
                payloadItems.add(m);
            }
            Map<String, Object> data = new LinkedHashMap<>();
            data.put("items", payloadItems);
            data.put("unreadCount", unreadCount);
            data.put("csrfToken", csrfToken);
            AjaxResponseUtil.writeSuccess(response, "OK", data);
            return;
        }

        if (!isAdminRoute && user.isAdmin()) {
            response.sendRedirect(request.getContextPath() + "/admin/notifications");
            return;
        }

        List<ThongBao> notifications = thongBaoDAO.getNotificationsByUserId(user.getMaNguoiDung());
        int unreadCount = thongBaoDAO.getUnreadCount(user.getMaNguoiDung());
        session.setAttribute("unreadNotificationCount", unreadCount);
        request.setAttribute("notifications", notifications);
        request.setAttribute("unreadCount", unreadCount);

        if (isAdminRoute) {
            AdminServletHelper.applyThemeFlag(request);
            request.setAttribute("usersList", userDAO.getAllUsers());
            request.getRequestDispatcher("/views/admin/notifications.jsp").forward(request, response);
            return;
        }

        request.getRequestDispatcher(ViewResolver.resolve(request, "client", "notifications")).forward(request, response);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");
        boolean isAdminRoute = isAdminRoute(request);
        HttpSession session = request.getSession();
        NguoiDung user = isAdminRoute
                ? AuthUtil.requireAdmin(request, response)
                : (NguoiDung) session.getAttribute("user");

        if (user == null) {
            if (!isAdminRoute) {
                response.sendRedirect(request.getContextPath() + "/login");
            }
            return;
        }

        boolean isAjax = AjaxResponseUtil.isAjaxRequest(request);
        String sessionCsrf = (String) session.getAttribute(CSRFUtils.CSRF_TOKEN_SESSION_ATTR);
        String requestCsrf = CSRFUtils.extractToken(request);
        if (!CSRFUtils.validateToken(sessionCsrf, requestCsrf)) {
            if (isAjax) {
                AjaxResponseUtil.writeError(response, HttpServletResponse.SC_FORBIDDEN, "INVALID_CSRF",
                        "Phiên làm việc hết hạn hoặc CSRF token không hợp lệ.");
                return;
            }
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return;
        }

        String action = request.getParameter("action");
        if (action == null) {
            String path = request.getServletPath();
            if ("/notifications/read-all".equals(path)) {
                action = "read-all";
            } else if ("/notifications/read".equals(path)) {
                action = "read";
            }
        }

        if ("read-all".equals(action)) {
            thongBaoDAO.markAllAsRead(user.getMaNguoiDung());
            session.setAttribute("unreadNotificationCount", 0);
        } else if ("read".equals(action)) {
            String idStr = request.getParameter("id");
            if (idStr != null && !idStr.isEmpty()) {
                try {
                    int id = Integer.parseInt(idStr);
                    thongBaoDAO.markAsRead(id, user.getMaNguoiDung());
                    session.setAttribute("unreadNotificationCount", thongBaoDAO.getUnreadCount(user.getMaNguoiDung()));
                } catch (NumberFormatException ignored) {
                }
            }
        } else if ("delete".equals(action)) {
            String idStr = request.getParameter("id");
            if (idStr != null && !idStr.isEmpty()) {
                try {
                    int id = Integer.parseInt(idStr);
                    thongBaoDAO.deleteNotification(id, user.getMaNguoiDung());
                    session.setAttribute("unreadNotificationCount", thongBaoDAO.getUnreadCount(user.getMaNguoiDung()));
                } catch (NumberFormatException ignored) {
                }
            }
        } else if ("send".equals(action) && user.isAdmin()) {
            handleAdminSendNotification(request, session, user);
        }

        if (isAjax) {
            Object countObj = session.getAttribute("unreadNotificationCount");
            int unread = (countObj instanceof Integer) ? (Integer) countObj : thongBaoDAO.getUnreadCount(user.getMaNguoiDung());
            AjaxResponseUtil.writeSuccess(response, "Cập nhật thông báo thành công.", Map.of("unreadCount", unread));
            return;
        }

        String fallback = (isAdminRoute || user.isAdmin()) ? "/admin/notifications" : "/notifications";
        String redirect = request.getParameter("redirect");
        response.sendRedirect(RedirectUtil.sanitize(request, redirect, fallback));
    }

    private void handleAdminSendNotification(HttpServletRequest request, HttpSession session, NguoiDung admin) {
        String targetMode = safeTrim(request.getParameter("targetMode"));
        String title = ValidationUtils.escapeHtml(safeTrim(request.getParameter("tieuDe")));
        String content = ValidationUtils.escapeHtml(safeTrim(request.getParameter("noiDung")));
        String type = safeTrim(request.getParameter("loaiThongBao")).toUpperCase();
        String link = safeTrim(request.getParameter("lienKet"));

        if (title.isEmpty() || content.isEmpty()) {
            session.setAttribute("errorMessage", "Vui lòng nhập đầy đủ Tiêu đề và Nội dung thông báo.");
            return;
        }
        if (type.isEmpty()) {
            type = "SYSTEM";
        }
        if (!link.isEmpty() && !link.startsWith("/")) {
            link = "/" + link;
        }

        int sentCount = 0;
        if ("ALL_ADMINS".equals(targetMode)) {
            sentCount = thongBaoDAO.notifyAdmins(userDAO.getAdminUsers(), type, title, content, link);
        } else if ("ALL_CUSTOMERS".equals(targetMode)) {
            for (NguoiDung u : userDAO.getAllUsers()) {
                if (u != null && !u.isAdmin() && "Active".equalsIgnoreCase(u.getTrangThai())) {
                    if (thongBaoDAO.insertNotification(new ThongBao(u.getMaNguoiDung(), title, content, type, link))) {
                        sentCount++;
                    }
                }
            }
        } else {
            try {
                int targetUserId = Integer.parseInt(safeTrim(request.getParameter("targetUserId")));
                if (targetUserId > 0 && userDAO.findById(targetUserId) != null) {
                    if (thongBaoDAO.insertNotification(new ThongBao(targetUserId, title, content, type, link))) {
                        sentCount = 1;
                    }
                }
            } catch (NumberFormatException ignored) {
            }
        }

        if (sentCount > 0) {
            AdminServletHelper.recordAudit(request, admin, "THONG_BAO", "SEND_NOTIFICATION",
                    "Sent [" + type + "] '" + title + "' to " + sentCount + " recipient(s)");
            session.setAttribute("successMessage", "Đã gửi thành công thông báo tới " + sentCount + " người nhận (đã lưu THONG_BAO).");
        } else {
            session.setAttribute("errorMessage", "Không thể gửi thông báo. Vui lòng kiểm tra người nhận hợp lệ.");
        }
    }

    private boolean isAdminRoute(HttpServletRequest request) {
        String servletPath = request.getServletPath();
        if (servletPath != null && servletPath.startsWith("/admin/")) {
            return true;
        }
        String uri = request.getRequestURI();
        return uri != null && uri.toLowerCase().contains("/admin/notifications");
    }

    private String safeTrim(String s) {
        return s != null ? s.trim() : "";
    }
}
