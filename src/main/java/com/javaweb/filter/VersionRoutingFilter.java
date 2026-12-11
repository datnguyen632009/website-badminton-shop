package com.javaweb.filter;

import jakarta.servlet.*;
import jakarta.servlet.annotation.WebFilter;
import jakarta.servlet.http.Cookie;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;
import java.io.IOException;

/**
 * Điều phối định tuyến 3 tầng URL linh hoạt cho toàn hệ thống:
 * 1. Link gốc : http://localhost:8080/badmintonshop.vn/admin/ (đọc session/cookie)
 * 2. Link V1  : http://localhost:8080/badmintonshop.vn/v1/admin/ (ép buộc V1)
 * 3. Link V2  : http://localhost:8080/badmintonshop.vn/v2/admin/ (ép buộc V2)
 */
@WebFilter(filterName = "VersionRoutingFilter", urlPatterns = {"/*"})
public class VersionRoutingFilter implements Filter {

    public static final String SESSION_VERSION = "SITE_VERSION";
    public static final String COOKIE_VERSION = "badminton_site_version";

    @Override
    public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain)
            throws IOException, ServletException {

        HttpServletRequest req = (HttpServletRequest) request;
        HttpServletResponse res = (HttpServletResponse) response;
        HttpSession session = req.getSession(true);

        String uri = req.getRequestURI();
        String contextPath = req.getContextPath();
        String path = (contextPath != null && !contextPath.isEmpty() && uri.startsWith(contextPath))
                ? uri.substring(contextPath.length())
                : uri;

        // Bỏ qua tài nguyên tĩnh (css, js, hình ảnh, font chữ, webp, svg...)
        if (path.startsWith("/assets/") || path.startsWith("/views/") || path.contains(".css")
                || path.contains(".js") || path.contains(".png") || path.contains(".jpg")
                || path.contains(".svg") || path.contains(".webp") || path.contains(".woff")
                || path.contains(".ttf")) {
            chain.doFilter(request, response);
            return;
        }

        ServletContext ctx = req.getServletContext();
        String startupId = (String) ctx.getAttribute("APP_STARTUP_ID");
        if (startupId == null) {
            startupId = String.valueOf(System.currentTimeMillis());
            ctx.setAttribute("APP_STARTUP_ID", startupId);
        }

        // Hỗ trợ tham số URL query ?site_version=v1 hoặc ?site_version=v2 hoặc ?v=v1|v2 hoặc ?version=v1|v2
        String queryVersion = req.getParameter("site_version");
        if (queryVersion == null || queryVersion.isEmpty()) {
            queryVersion = req.getParameter("v");
        }
        if (queryVersion == null || queryVersion.isEmpty()) {
            queryVersion = req.getParameter("version");
        }
        if (queryVersion != null && (queryVersion.equalsIgnoreCase("v1") || queryVersion.equalsIgnoreCase("v2"))) {
            String v = queryVersion.toLowerCase();
            applyVersionPreference(session, res, v, startupId);
        }

        // Đồng bộ số thông báo chưa đọc thật từ SQL cho mọi trang Customer (tránh cache cũ trong session)
        syncCustomerNotifications(req, session, path);

        // 1. Phân giải URL cố định Phiên bản V1 (/v1/...)
        if (path.startsWith("/v1/") || path.equals("/v1")) {
            applyVersionPreference(session, res, "v1", startupId);
            String targetPath = path.length() > 3 ? path.substring(3) : "/home";
            if (targetPath.isEmpty() || targetPath.equals("/")) {
                targetPath = "/home";
            }
            targetPath = sanitizeTargetPath(targetPath);
            req.getRequestDispatcher(targetPath).forward(req, res);
            return;
        }

        // 2. Phân giải URL cố định Phiên bản V2 (/v2/...)
        if (path.startsWith("/v2/") || path.equals("/v2")) {
            applyVersionPreference(session, res, "v2", startupId);
            String targetPath = path.length() > 3 ? path.substring(3) : "/home";
            if (targetPath.isEmpty() || targetPath.equals("/")) {
                targetPath = "/home";
            }
            targetPath = sanitizeTargetPath(targetPath);
            req.getRequestDispatcher(targetPath).forward(req, res);
            return;
        }

        // 3. Link gốc không tiền tố (/admin/..., /home, ...)
        // Khi chạy/run project lên (khởi động server mới, phiên duyệt mới hoặc chưa có session):
        // MẶC ĐỊNH 100% LÀ GIAO DIỆN V1 CLASSIC (Không phụ thuộc vào cookie v2 của phiên chạy cũ).
        String sessionStartupId = (String) session.getAttribute("SESSION_STARTUP_ID");
        if (session.isNew() || session.getAttribute(SESSION_VERSION) == null || !startupId.equals(sessionStartupId)) {
            applyVersionPreference(session, res, "v1", startupId);
        }

        chain.doFilter(request, response);
    }

    private void applyVersionPreference(HttpSession session, HttpServletResponse res, String version, String startupId) {
        session.setAttribute(SESSION_VERSION, version);
        session.setAttribute("SESSION_STARTUP_ID", startupId);
        setVersionCookie(res, version);
    }

    private void setVersionCookie(HttpServletResponse res, String version) {
        Cookie c = new Cookie(COOKIE_VERSION, version);
        c.setMaxAge(30 * 24 * 60 * 60); // 30 ngày
        c.setPath("/");
        c.setHttpOnly(true);
        res.addCookie(c);
    }

    private String sanitizeTargetPath(String targetPath) {
        if (targetPath == null || targetPath.isEmpty() || targetPath.equals("/")) {
            return "/home";
        }
        String normalized = targetPath.trim();
        int semi = normalized.indexOf(';');
        if (semi >= 0) {
            normalized = normalized.substring(0, semi);
        }
        normalized = normalized.replaceAll("/{2,}", "/");
        String upper = normalized.toUpperCase();
        if (normalized.contains("..") || normalized.contains("\\") || normalized.contains("://")
                || upper.startsWith("/WEB-INF") || upper.startsWith("/META-INF")) {
            return "/home";
        }
        if (normalized.startsWith("/views/")) {
            if (normalized.contains("home")) return "/home";
            if (normalized.contains("product_list")) return "/products";
            if (normalized.contains("product_detail")) return "/products";
            if (normalized.contains("cart")) return "/cart";
            if (normalized.contains("checkout")) return "/checkout";
            if (normalized.contains("profile")) return "/profile";
            if (normalized.contains("login")) return "/login";
            if (normalized.contains("register")) return "/register";
            if (normalized.contains("dashboard") || normalized.contains("/admin/")) return "/admin/dashboard";
            return "/home";
        }
        return normalized;
    }

    private void syncCustomerNotifications(HttpServletRequest req, HttpSession session, String path) {
        if (session == null || !"GET".equalsIgnoreCase(req.getMethod()) || path == null) {
            return;
        }
        String lower = path.toLowerCase();
        if (lower.startsWith("/admin") || lower.startsWith("/v1/admin") || lower.startsWith("/v2/admin")
                || lower.startsWith("/manager") || lower.startsWith("/notifications") || lower.startsWith("/api/")) {
            return;
        }
        Object userObj = session.getAttribute("user");
        if (!(userObj instanceof com.javaweb.model.NguoiDung currentUser) || currentUser.getMaNguoiDung() <= 0) {
            return;
        }
        try {
            com.javaweb.dao.ThongBaoDAO tbDao = new com.javaweb.dao.ThongBaoDAO();
            int unreadCount = tbDao.getUnreadCount(currentUser.getMaNguoiDung());
            session.setAttribute("unreadNotificationCount", unreadCount);
            req.setAttribute("customerUnreadCount", unreadCount);
            req.setAttribute("customerNotifications", tbDao.getRecentNotifications(currentUser.getMaNguoiDung(), 6));
        } catch (Exception ignored) {
        }
    }
}
