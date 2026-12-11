package com.javaweb.servlet;


import com.javaweb.utils.ViewResolver;
import com.javaweb.dao.OrderDAO;
import com.javaweb.dao.ThongBaoDAO;
import com.javaweb.dao.UserDAO;
import com.javaweb.model.ChiTietDonHang;
import com.javaweb.model.DonHang;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.ThongBao;
import com.javaweb.service.LoyaltyService;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;
import java.util.List;

/**
 * FR-28: Quản lý đơn hàng.
 * Cập nhật trạng thái đơn hàng & tự động phát sinh thông báo (FR-NEW-01).
 */
@WebServlet(name = "AdminOrderServlet", urlPatterns = {"/admin/orders"})
public class AdminOrderServlet extends HttpServlet {
    private final OrderDAO orderDAO = new OrderDAO();
    private final UserDAO userDAO = new UserDAO();
    private final ThongBaoDAO thongBaoDAO = new ThongBaoDAO();

    private void prepareOrderList(HttpServletRequest request) {
        List<DonHang> orders = orderDAO.getAllOrders();
        List<NguoiDung> users = userDAO.getAllUsers();
        java.util.Map<Integer, String> userNames = new java.util.HashMap<>();
        java.util.Map<Integer, NguoiDung> userMap = new java.util.HashMap<>();
        for (NguoiDung u : users) {
            com.javaweb.utils.AuthUtil.stripCredentials(u);
            userNames.put(u.getMaNguoiDung(), u.getHoTen());
            userMap.put(u.getMaNguoiDung(), u);
        }
        request.setAttribute("userNames", userNames);
        request.setAttribute("userMap", userMap);
        request.setAttribute("orders", orders);
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        HttpSession session = request.getSession(false);
        NguoiDung currentUser = (session != null) ? (NguoiDung) session.getAttribute("user") : null;
        if (currentUser == null || !currentUser.isAdmin()) {
            response.sendRedirect(request.getContextPath() + "/login");
            return;
        }
        com.javaweb.utils.CSRFUtils.getToken(session);

        String action = request.getParameter("action");
        if ("viewDetail".equals(action)) {
            try {
                int orderId = Integer.parseInt(request.getParameter("id"));
                DonHang orderDetail = orderDAO.getOrderById(orderId);
                if (orderDetail != null) {
                    NguoiDung customer = userDAO.findById(orderDetail.getMaNguoiDung());
                    List<ChiTietDonHang> details = orderDAO.getOrderDetails(orderId);
                    request.setAttribute("orderDetail", orderDetail);
                    request.setAttribute("customerInfo", customer);
                    request.setAttribute("orderDetailsList", details);
                }
            } catch (Exception ignored) {}
            prepareOrderList(request);
            request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "manage_order")).forward(request, response);
        } else {
            prepareOrderList(request);
            request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "manage_order")).forward(request, response);
        }
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");
        boolean isAjax = com.javaweb.utils.AjaxResponseUtil.isAjaxRequest(request);
        HttpSession session = request.getSession(false);
        NguoiDung currentUser = (session != null) ? (NguoiDung) session.getAttribute("user") : null;
        if (currentUser == null) {
            if (isAjax) {
                com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_UNAUTHORIZED, "UNAUTHORIZED", "Vui lòng đăng nhập.");
                return;
            }
            response.sendRedirect(request.getContextPath() + "/login");
            return;
        }
        if (!currentUser.isAdmin()) {
            if (isAjax) {
                com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_FORBIDDEN, "FORBIDDEN", "Bạn không có quyền thực hiện thao tác quản trị.");
                return;
            }
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Access Denied");
            return;
        }

        // Validate CSRF Token
        String sessionCsrf = (String) session.getAttribute("csrfToken");
        String requestCsrf = request.getParameter("csrfToken");
        if (requestCsrf == null || requestCsrf.trim().isEmpty()) {
            requestCsrf = request.getHeader("X-CSRF-TOKEN");
        }
        if (!com.javaweb.utils.CSRFUtils.validateToken(sessionCsrf, requestCsrf)) {
            if (isAjax) {
                com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_FORBIDDEN, "INVALID_CSRF", "Phiên làm việc hết hạn hoặc CSRF token không hợp lệ.");
                return;
            }
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return;
        }
        String action = request.getParameter("action");
        if ("updateStatus".equals(action)) {
            try {
                int id = Integer.parseInt(request.getParameter("id"));
                String status = request.getParameter("status");
                if (status != null) {
                    status = status.trim();
                }
                boolean ok = orderDAO.updateOrderStatus(id, status);
                if (ok) {
                    DonHang dh = orderDAO.getOrderById(id);
                    if (dh != null) {
                        ThongBao tb = new ThongBao();
                        tb.setMaNguoiDung(dh.getMaNguoiDung());
                        tb.setTieuDe("Cập nhật đơn hàng #" + id);
                        tb.setNoiDung("Đơn hàng #" + id + " của bạn đã được chuyển sang trạng thái: " + status);
                        tb.setLoaiThongBao("ORDER");
                        tb.setLienKet(request.getContextPath() + "/order/detail?id=" + id);
                        thongBaoDAO.insertNotification(tb);

                        // Tự động đồng bộ Điểm Tích Lũy & Hạng VIP cho khách hàng
                        LoyaltyService.getInstance().syncCustomerLoyalty(dh.getMaNguoiDung());
                    }
                    if (isAjax) {
                        com.javaweb.utils.AjaxResponseUtil.writeSuccess(response, "Cập nhật trạng thái đơn hàng #" + id + " thành công!", java.util.Map.of("id", id, "status", status != null ? status : "", "displayValue", status != null ? status : ""));
                        return;
                    }
                    response.sendRedirect(request.getContextPath() + "/admin/orders?message=status_updated");
                } else {
                    if (isAjax) {
                        com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "ORDER_STATUS_FAILED", "Không thể cập nhật trạng thái đơn hàng #" + id);
                        return;
                    }
                    response.sendRedirect(request.getContextPath() + "/admin/orders?error=status_update_failed");
                }
                return;
            } catch (NumberFormatException ignored) {
                if (isAjax) {
                    com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "INVALID_ORDER_ID", "Mã đơn hàng không hợp lệ.");
                    return;
                }
            }
        }
        response.sendRedirect(request.getContextPath() + "/admin/orders");
    }
}
