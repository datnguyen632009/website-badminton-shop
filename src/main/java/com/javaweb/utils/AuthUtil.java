package com.javaweb.utils;

import com.javaweb.model.NguoiDung;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpSession;

/**
 * Tiện ích quản lý xác thực và phân quyền người dùng trong phiên làm việc (Session).
 * Đáp ứng 100% chuẩn kỹ thuật FPT Polytechnic Lab 4 - Bài 1.
 */
public final class AuthUtil {

    public static final String SESSION_USER_KEY = "user";

    private AuthUtil() {
        // Utility class
    }

    public static void stripCredentials(NguoiDung user) {
        if (user != null) {
            user.setMatKhau(null);
            user.setSalt(null);
        }
    }

    /**
     * Lưu trữ đối tượng người dùng vào Session sau khi xác thực thành công (chống Session Fixation).
     */
    public static void setUser(HttpServletRequest request, NguoiDung user) {
        if (request == null) {
            return;
        }
        stripCredentials(user);
        HttpSession oldSession = request.getSession(false);
        Object oldCart = (oldSession != null) ? oldSession.getAttribute("cart") : null;
        Object oldTotal = (oldSession != null) ? oldSession.getAttribute("totalCartPrice") : null;
        Object oldTotalFmt = (oldSession != null) ? oldSession.getAttribute("totalCartPriceFormatted") : null;
        Object oldWishlist = (oldSession != null) ? oldSession.getAttribute("wishlistCount") : null;
        Object siteVersion = (oldSession != null) ? oldSession.getAttribute("SITE_VERSION") : null;
        Object startupId = (oldSession != null) ? oldSession.getAttribute("SESSION_STARTUP_ID") : null;
        if (oldSession != null) {
            try {
                oldSession.invalidate();
            } catch (IllegalStateException ignored) {
            }
        }
        HttpSession session = request.getSession(true);
        if (oldCart != null) session.setAttribute("cart", oldCart);
        if (oldTotal != null) session.setAttribute("totalCartPrice", oldTotal);
        if (oldTotalFmt != null) session.setAttribute("totalCartPriceFormatted", oldTotalFmt);
        if (oldWishlist != null) session.setAttribute("wishlistCount", oldWishlist);
        if (siteVersion != null) session.setAttribute("SITE_VERSION", siteVersion);
        if (startupId != null) session.setAttribute("SESSION_STARTUP_ID", startupId);
        session.setAttribute(SESSION_USER_KEY, user);
        session.setMaxInactiveInterval(30 * 60);
        CSRFUtils.rotateToken(session);
    }

    /**
     * Trích xuất đối tượng người dùng hiện tại từ Session.
     * @return NguoiDung nếu đã đăng nhập, ngược lại trả về null.
     */
    public static NguoiDung getUser(HttpServletRequest request) {
        if (request == null) {
            return null;
        }
        HttpSession session = request.getSession(false);
        if (session == null) {
            return null;
        }
        Object obj = session.getAttribute(SESSION_USER_KEY);
        if (obj instanceof NguoiDung) {
            return (NguoiDung) obj;
        }
        return null;
    }

    /**
     * Kiểm tra xem người dùng hiện tại đã đăng nhập vào hệ thống hay chưa.
     */
    public static boolean isAuthenticated(HttpServletRequest request) {
        return getUser(request) != null;
    }

    /**
     * Kiểm tra xem người dùng hiện tại có vai trò quản lý (Admin / Quản trị viên) hay không.
     */
    public static boolean isManager(HttpServletRequest request) {
        NguoiDung user = getUser(request);
        if (user == null) {
            return false;
        }
        return user.isAdmin() || "Admin".equalsIgnoreCase(user.getVaiTro()) || "Manager".equalsIgnoreCase(user.getVaiTro());
    }

    /**
     * Xác thực quyền Admin cho Servlet: trả về NguoiDung hợp lệ nếu đủ quyền,
     * ngược lại tự động redirect /login (chưa đăng nhập) hoặc trả về 403 Forbidden (sai vai trò).
     */
    public static NguoiDung requireAdmin(HttpServletRequest request, jakarta.servlet.http.HttpServletResponse response)
            throws java.io.IOException {
        HttpSession session = (request != null) ? request.getSession(false) : null;
        NguoiDung user = (session != null && session.getAttribute(SESSION_USER_KEY) instanceof NguoiDung u) ? u : null;
        if (user == null) {
            response.sendRedirect(request.getContextPath() + "/login");
            return null;
        }
        if (!user.isAdmin()) {
            response.sendError(jakarta.servlet.http.HttpServletResponse.SC_FORBIDDEN, "Access Denied");
            return null;
        }
        return user;
    }

    /**
     * Xóa sạch thông tin phiên làm việc của người dùng (Đăng xuất an toàn).
     */
    public static void clear(HttpServletRequest request) {
        if (request == null) {
            return;
        }
        HttpSession session = request.getSession(false);
        if (session != null) {
            session.removeAttribute(SESSION_USER_KEY);
            session.invalidate();
        }
    }
}
