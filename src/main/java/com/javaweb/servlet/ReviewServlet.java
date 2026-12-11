package com.javaweb.servlet;

import com.javaweb.dao.ReviewDAO;
import com.javaweb.model.DanhGia;
import com.javaweb.model.NguoiDung;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;

/**
 * FR-22: Gửi đánh giá sản phẩm
 */
@WebServlet(name = "ReviewServlet", urlPatterns = {"/review"})
public class ReviewServlet extends HttpServlet {
    private ReviewDAO reviewDAO = new ReviewDAO();

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        HttpSession session = request.getSession(false);
        NguoiDung user = session != null ? (NguoiDung) session.getAttribute("user") : null;

        if (user == null) {
            response.sendRedirect(request.getContextPath() + "/login");
            return;
        }

        // Validate CSRF Token
        String sessionCsrf = (String) session.getAttribute("csrfToken");
        String requestCsrf = request.getParameter("csrfToken");
        if (sessionCsrf != null && (requestCsrf == null || !sessionCsrf.equals(requestCsrf))) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return;
        }

        boolean isAjax = com.javaweb.utils.AjaxResponseUtil.isAjaxRequest(request);
        String productIdStr = request.getParameter("productId");

        try {
            int productId = Integer.parseInt(productIdStr);
            int rating = Integer.parseInt(request.getParameter("rating"));
            String comment = request.getParameter("comment");
            
            if (!com.javaweb.utils.ValidationUtils.isValidRating(rating)) {
                if (isAjax) {
                    com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "INVALID_RATING", "Điểm đánh giá phải từ 1 đến 5 sao.");
                    return;
                }
                response.sendRedirect(request.getContextPath() + "/product/detail?id=" + productId + "&error=rating");
                return;
            }

            // Kiểm tra xem đã mua hàng và giao thành công chưa
            if (!reviewDAO.canUserReview(user.getMaNguoiDung(), productId)) {
                if (isAjax) {
                    com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_FORBIDDEN, "NOT_PURCHASED", "Bạn cần mua và nhận hàng thành công trước khi đánh giá sản phẩm này.");
                    return;
                }
                response.sendRedirect(request.getContextPath() + "/product/detail?id=" + productId + "&error=not_purchased");
                return;
            }

            // Kiểm tra xem đã từng đánh giá sản phẩm này chưa (chống spam/flooding)
            if (reviewDAO.hasUserReviewed(user.getMaNguoiDung(), productId)) {
                if (isAjax) {
                    com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_CONFLICT, "ALREADY_REVIEWED", "Bạn đã đánh giá sản phẩm này trước đó.");
                    return;
                }
                response.sendRedirect(request.getContextPath() + "/product/detail?id=" + productId + "&error=already_reviewed");
                return;
            }

            // Phòng thủ Stored XSS: Làm sạch HTML và giới hạn tối đa 1000 ký tự
            String sanitizedComment = com.javaweb.utils.ValidationUtils.sanitizePlainText(comment, 1000);
            sanitizedComment = com.javaweb.utils.ValidationUtils.escapeHtml(sanitizedComment);

            DanhGia dg = new DanhGia();
            dg.setMaNguoiDung(user.getMaNguoiDung());
            dg.setMaSanPham(productId);
            dg.setSoDiemDanhGia(rating);
            dg.setBinhLuan(sanitizedComment);

            boolean success = reviewDAO.insertReview(dg);
            if (isAjax) {
                if (success) {
                    com.javaweb.utils.AjaxResponseUtil.writeSuccess(response, "Cảm ơn bạn đã gửi đánh giá sản phẩm!", java.util.Map.of("productId", productId, "rating", rating));
                } else {
                    com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_INTERNAL_SERVER_ERROR, "REVIEW_FAILED", "Không thể lưu đánh giá lúc này.");
                }
                return;
            }
            if (success) {
                response.sendRedirect(request.getContextPath() + "/product/detail?id=" + productId + "&message=review_success");
            } else {
                response.sendRedirect(request.getContextPath() + "/product/detail?id=" + productId + "&error=review_failed");
            }
            
        } catch (NumberFormatException e) {
            if (isAjax) {
                com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "INVALID_PARAMS", "Tham số đánh giá không hợp lệ.");
                return;
            }
            response.sendRedirect(request.getContextPath() + "/home");
        }
    }
}
