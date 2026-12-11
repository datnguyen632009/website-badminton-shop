package com.javaweb.servlet;


import com.javaweb.utils.ViewResolver;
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
import java.util.List;

@WebServlet("/admin/reviews")
public class AdminReviewServlet extends HttpServlet {
    private ReviewDAO reviewDAO;

    @Override
    public void init() throws ServletException {
        reviewDAO = new ReviewDAO();
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        NguoiDung user = com.javaweb.utils.AuthUtil.requireAdmin(request, response);
        if (user == null) {
            return;
        }
        com.javaweb.utils.CSRFUtils.getToken(request.getSession(false));

        List<DanhGia> reviews = reviewDAO.getAllReviews();
        request.setAttribute("reviews", reviews);
        request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "manage_review")).forward(request, response);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        NguoiDung user = com.javaweb.utils.AuthUtil.requireAdmin(request, response);
        if (user == null) {
            return;
        }
        if (!com.javaweb.utils.CSRFUtils.validateToken(request)) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return;
        }
        HttpSession session = request.getSession(false);

        String action = request.getParameter("action");
        if ("delete".equals(action)) {
            try {
                int id = Integer.parseInt(request.getParameter("id"));
                boolean success = reviewDAO.deleteReview(id);
                if (success) {
                    session.setAttribute("successMessage", "Đã xóa đánh giá thành công.");
                } else {
                    session.setAttribute("errorMessage", "Không thể xóa đánh giá.");
                }
            } catch (NumberFormatException e) {
                session.setAttribute("errorMessage", "ID không hợp lệ.");
            }
        }
        response.sendRedirect(request.getContextPath() + "/admin/reviews");
    }
}
