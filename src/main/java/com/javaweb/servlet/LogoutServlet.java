package com.javaweb.servlet;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;
import jakarta.servlet.http.Cookie;
import java.io.IOException;

/**
 * FR-03: Đăng xuất — Hỗ trợ cả POST và GET, Xóa session, xóa cookie remember me, redirect về trang chủ.
 */
@WebServlet(name = "LogoutServlet", urlPatterns = {"/logout"})
public class LogoutServlet extends HttpServlet {

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        performLogout(request, response);
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        performLogout(request, response);
    }

    private void performLogout(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        // Xóa session
        HttpSession session = request.getSession(false);
        if (session != null) {
            session.invalidate();
        }

        // Ngăn trình duyệt lưu cache phiên đã đăng xuất
        response.setHeader("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0");
        response.setHeader("Pragma", "no-cache");
        response.setDateHeader("Expires", 0L);

        // Xóa cookie remember me trên cả "/" và contextPath
        Cookie[] cookies = request.getCookies();
        String ctxPath = request.getContextPath();
        if (cookies != null) {
            for (Cookie cookie : cookies) {
                if ("rememberEmail".equals(cookie.getName()) || "rememberToken".equals(cookie.getName())) {
                    Cookie rootClear = new Cookie(cookie.getName(), "");
                    rootClear.setMaxAge(0);
                    rootClear.setPath("/");
                    rootClear.setHttpOnly(true);
                    response.addCookie(rootClear);
                    if (ctxPath != null && !ctxPath.isEmpty() && !"/".equals(ctxPath)) {
                        Cookie ctxClear = new Cookie(cookie.getName(), "");
                        ctxClear.setMaxAge(0);
                        ctxClear.setPath(ctxPath);
                        ctxClear.setHttpOnly(true);
                        response.addCookie(ctxClear);
                    }
                }
            }
        }

        response.sendRedirect(request.getContextPath() + "/home");
    }
}
