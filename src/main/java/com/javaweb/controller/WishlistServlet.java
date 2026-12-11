package com.javaweb.controller;


import com.javaweb.utils.ViewResolver;
import com.javaweb.dao.SanPhamYeuThichDAO;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.SanPhamYeuThich;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.util.List;

@WebServlet("/wishlist")
public class WishlistServlet extends HttpServlet {
    private final SanPhamYeuThichDAO wishlistDAO = new SanPhamYeuThichDAO();

    @Override
    protected void doGet(HttpServletRequest req, HttpServletResponse resp) throws ServletException, IOException {
        NguoiDung user = (NguoiDung) req.getSession().getAttribute("user");
        if (user == null) {
            resp.sendRedirect(req.getContextPath() + "/login?message=login_required");
            return;
        }

        List<SanPhamYeuThich> wishlist = wishlistDAO.getWishlistByUserId(user.getMaNguoiDung());
        req.setAttribute("wishlist", wishlist);
        req.getSession().setAttribute("wishlistCount", wishlist.size());
        
        req.getRequestDispatcher(ViewResolver.resolve(req, "client", "wishlist")).forward(req, resp);
    }

    @Override
    protected void doPost(HttpServletRequest req, HttpServletResponse resp) throws ServletException, IOException {
        boolean isAjax = com.javaweb.utils.AjaxResponseUtil.isAjaxRequest(req);
        NguoiDung user = (NguoiDung) req.getSession().getAttribute("user");
        if (user == null) {
            if (isAjax) {
                com.javaweb.utils.AjaxResponseUtil.writeError(resp, HttpServletResponse.SC_UNAUTHORIZED,
                        "AUTH_REQUIRED", "Vui lòng đăng nhập để lưu sản phẩm yêu thích.");
                return;
            }
            resp.sendRedirect(req.getContextPath() + "/login?message=login_required");
            return;
        }

        // Validate CSRF Token (param or X-CSRF-TOKEN header)
        String sessionCsrf = (String) req.getSession().getAttribute("csrfToken");
        String requestCsrf = req.getParameter("csrfToken");
        if (requestCsrf == null || requestCsrf.isEmpty()) {
            requestCsrf = req.getHeader("X-CSRF-TOKEN");
        }
        if (sessionCsrf != null && (requestCsrf == null || !sessionCsrf.equals(requestCsrf))) {
            if (isAjax) {
                com.javaweb.utils.AjaxResponseUtil.writeError(resp, HttpServletResponse.SC_FORBIDDEN,
                        "INVALID_CSRF", "Phiên làm việc không hợp lệ. Vui lòng tải lại trang.");
                return;
            }
            resp.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return;
        }

        String action = req.getParameter("action");
        String prodIdStr = req.getParameter("productId");
        int productId = 0;
        boolean inWishlist = false;
        boolean ok = false;
        String message = "Mã sản phẩm không hợp lệ.";

        if (prodIdStr != null) {
            try {
                productId = Integer.parseInt(prodIdStr.trim());
                if ("add".equals(action)) {
                    ok = wishlistDAO.addToWishlist(user.getMaNguoiDung(), productId);
                    inWishlist = ok;
                    message = ok ? "Đã lưu sản phẩm vào danh sách yêu thích!" : "Không thể thêm vào danh sách yêu thích.";
                } else if ("remove".equals(action)) {
                    ok = wishlistDAO.removeFromWishlist(user.getMaNguoiDung(), productId);
                    inWishlist = false;
                    message = "Đã xóa sản phẩm khỏi danh sách yêu thích.";
                } else if ("toggle".equals(action)) {
                    if (wishlistDAO.checkExists(user.getMaNguoiDung(), productId)) {
                        ok = wishlistDAO.removeFromWishlist(user.getMaNguoiDung(), productId);
                        inWishlist = false;
                        message = "Đã bỏ sản phẩm khỏi danh sách yêu thích.";
                    } else {
                        ok = wishlistDAO.addToWishlist(user.getMaNguoiDung(), productId);
                        inWishlist = ok;
                        message = "Đã lưu vào danh sách yêu thích!";
                    }
                }
            } catch (NumberFormatException ignored) {}
        }

        // Update count
        int count = wishlistDAO.getWishlistByUserId(user.getMaNguoiDung()).size();
        req.getSession().setAttribute("wishlistCount", count);

        if (isAjax) {
            if (ok) {
                com.javaweb.utils.AjaxResponseUtil.writeSuccess(resp, message, java.util.Map.of(
                        "productId", productId,
                        "inWishlist", inWishlist,
                        "wishlistCount", count
                ));
            } else {
                com.javaweb.utils.AjaxResponseUtil.writeError(resp, HttpServletResponse.SC_BAD_REQUEST,
                        "WISHLIST_UPDATE_FAILED", message);
            }
            return;
        }

        String referer = req.getHeader("Referer");
        resp.sendRedirect(sanitizeRedirect(req, referer, "/wishlist"));
    }

    private String sanitizeRedirect(HttpServletRequest req, String targetUrl, String defaultUrl) {
        String ctx = req != null ? req.getContextPath() : "";
        String fallback = (defaultUrl != null && !defaultUrl.startsWith(ctx)) ? (ctx + defaultUrl) : defaultUrl;
        if (targetUrl == null || targetUrl.trim().isEmpty() || targetUrl.contains("\r") || targetUrl.contains("\n")) {
            return fallback;
        }
        String url = targetUrl.trim();
        if (url.contains("://") || url.toLowerCase().startsWith("javascript:") || url.toLowerCase().startsWith("data:")) {
            return fallback;
        }
        if (url.startsWith("/")) {
            return url.startsWith(ctx) ? url : (ctx + url);
        }
        return fallback;
    }
}
