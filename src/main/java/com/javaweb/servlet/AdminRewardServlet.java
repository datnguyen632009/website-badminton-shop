package com.javaweb.servlet;


import com.javaweb.utils.ViewResolver;
import com.javaweb.dao.UserDAO;
import com.javaweb.model.NguoiDung;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.util.List;

@WebServlet(name = "AdminRewardServlet", urlPatterns = {"/admin/rewards"})
public class AdminRewardServlet extends HttpServlet {
    private UserDAO userDAO = new UserDAO();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        NguoiDung currentUser = com.javaweb.utils.AuthUtil.requireAdmin(request, response);
        if (currentUser == null) {
            return;
        }

        // List all users to manage their points
        List<NguoiDung> users = userDAO.getAllUsers();
        for (NguoiDung u : users) {
            com.javaweb.utils.AuthUtil.stripCredentials(u);
        }
        request.setAttribute("users", users);
        request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "manage_reward")).forward(request, response);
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

        String action = request.getParameter("action");
        if ("sync".equals(action)) {
            try {
                String userIdStr = request.getParameter("userId");
                if (userIdStr != null && !userIdStr.trim().isEmpty()) {
                    int userId = Integer.parseInt(userIdStr.trim());
                    com.javaweb.service.LoyaltyService.getInstance().syncCustomerLoyalty(userId);
                } else {
                    List<NguoiDung> allUsers = userDAO.getAllUsers();
                    for (NguoiDung u : allUsers) {
                        com.javaweb.service.LoyaltyService.getInstance().syncCustomerLoyalty(u.getMaNguoiDung());
                    }
                }
                response.sendRedirect(request.getContextPath() + "/admin/rewards?message=synced");
                return;
            } catch (Exception e) {
                response.sendRedirect(request.getContextPath() + "/admin/rewards?error=sync_failed");
                return;
            }
        } else if ("update".equals(action)) {
            try {
                int userId = Integer.parseInt(request.getParameter("userId").trim());
                int deltaPoints = Integer.parseInt(request.getParameter("points").trim());
                if (deltaPoints == 0) {
                    response.sendRedirect(request.getContextPath() + "/admin/rewards?message=success");
                    return;
                }

                boolean success = userDAO.updateUserPoints(userId, deltaPoints);
                if (success) {
                    try {
                        String verb = deltaPoints > 0 ? "Cộng " + deltaPoints : "Trừ " + Math.abs(deltaPoints);
                        new com.javaweb.dao.LogHeThongDAO().insertLog(currentUser.getMaNguoiDung(), verb + " điểm thưởng thành viên #" + userId, "DIEM_THUONG");
                    } catch (Exception ignored) {}
                    response.sendRedirect(request.getContextPath() + "/admin/rewards?message=success");
                } else {
                    response.sendRedirect(request.getContextPath() + "/admin/rewards?error=failed");
                }
            } catch (NumberFormatException e) {
                response.sendRedirect(request.getContextPath() + "/admin/rewards?error=invalid_number");
            }
        } else {
            response.sendRedirect(request.getContextPath() + "/admin/rewards");
        }
    }
}
