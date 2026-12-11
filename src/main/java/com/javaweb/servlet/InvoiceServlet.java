package com.javaweb.servlet;


import com.javaweb.utils.ViewResolver;
import com.javaweb.dao.HoaDonDAO;
import com.javaweb.dao.OrderDAO;
import com.javaweb.dao.ThanhToanDAO;
import com.javaweb.dao.UserDAO;
import com.javaweb.model.ChiTietDonHang;
import com.javaweb.model.DonHang;
import com.javaweb.model.HoaDon;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.ThanhToan;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;
import java.util.List;

@WebServlet(name = "InvoiceServlet", urlPatterns = {"/order/invoice", "/admin/orders/invoice"})
public class InvoiceServlet extends HttpServlet {
    private static final long serialVersionUID = 1L;

    private final transient OrderDAO orderDAO = new OrderDAO();
    private final transient ThanhToanDAO thanhToanDAO = new ThanhToanDAO();
    private final transient UserDAO userDAO = new UserDAO();
    private final transient HoaDonDAO hoaDonDAO = new HoaDonDAO();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        HttpSession session = request.getSession();
        NguoiDung currentUser = (NguoiDung) session.getAttribute("user");
        if (currentUser == null) {
            response.sendRedirect(request.getContextPath() + "/login");
            return;
        }

        boolean isAdmin = (currentUser != null && (currentUser.isAdmin() || "Admin".equalsIgnoreCase(currentUser.getVaiTro())));
        String fallbackUrl = (request.getRequestURI().contains("/admin/") || isAdmin) ? "/admin/orders" : "/order-history";

        String idStr = request.getParameter("id");
        if (idStr == null || idStr.trim().isEmpty()) {
            response.sendRedirect(request.getContextPath() + fallbackUrl);
            return;
        }

        int orderId;
        try {
            orderId = Integer.parseInt(idStr.trim());
        } catch (NumberFormatException ignored) {
            response.sendRedirect(request.getContextPath() + fallbackUrl);
            return;
        }

        DonHang order = orderDAO.getOrderById(orderId);
        if (order == null) {
            response.sendError(HttpServletResponse.SC_NOT_FOUND, "Không tìm thấy đơn hàng #" + orderId);
            return;
        }

        // Security / IDOR Check: Customer can only view their own invoice; Admin can view any invoice
        if (!isAdmin && order.getMaNguoiDung() != currentUser.getMaNguoiDung()) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Bạn không có quyền truy cập hóa đơn này.");
            return;
        }

        // Ưu tiên nạp dữ liệu Snapshot bất biến từ HOA_DON
        HoaDon hoaDon = hoaDonDAO.getHoaDonByMaDonHang(orderId);
        List<ChiTietDonHang> items = orderDAO.getOrderDetails(orderId);
        ThanhToan payment = thanhToanDAO.getPaymentByOrderId(orderId);
        NguoiDung customer = userDAO.findById(order.getMaNguoiDung());

        com.javaweb.dao.DiscountDAO discountDAO = new com.javaweb.dao.DiscountDAO();
        com.javaweb.model.MaGiamGia voucher = null;
        if (order.getMaGiamGia() != null && order.getMaGiamGia() > 0) {
            voucher = discountDAO.getDiscountById(order.getMaGiamGia());
        }

        java.math.BigDecimal orderSubtotal = java.math.BigDecimal.ZERO;
        if (items != null) {
            for (ChiTietDonHang d : items) {
                if (d.getGiaBan() != null) {
                    orderSubtotal = orderSubtotal.add(d.getGiaBan().multiply(java.math.BigDecimal.valueOf(d.getSoLuong())));
                }
            }
        }
        java.math.BigDecimal orderDiscountAmount = orderSubtotal.subtract(order.getTongTien() != null ? order.getTongTien() : java.math.BigDecimal.ZERO);
        if (orderDiscountAmount.compareTo(java.math.BigDecimal.ZERO) < 0) {
            orderDiscountAmount = java.math.BigDecimal.ZERO;
        }

        request.setAttribute("hoaDon", hoaDon);
        request.setAttribute("order", order);
        request.setAttribute("items", items);
        request.setAttribute("payment", payment);
        request.setAttribute("customer", customer);
        request.setAttribute("voucher", voucher);
        request.setAttribute("orderSubtotal", orderSubtotal);
        request.setAttribute("orderDiscountAmount", orderDiscountAmount);

        request.getRequestDispatcher(ViewResolver.resolve(request, "client", "order_invoice")).forward(request, response);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        HttpSession session = request.getSession(false);
        NguoiDung currentUser = session != null ? (NguoiDung) session.getAttribute("user") : null;
        if (currentUser == null || (!currentUser.isAdmin() && !"Admin".equalsIgnoreCase(currentUser.getVaiTro()))) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Chỉ quản trị viên mới có quyền duyệt hóa đơn.");
            return;
        }

        // Validate CSRF
        String sessionCsrf = (String) session.getAttribute("csrfToken");
        String requestCsrf = request.getParameter("csrfToken");
        if (requestCsrf == null || requestCsrf.trim().isEmpty()) {
            requestCsrf = request.getHeader("X-CSRF-TOKEN");
        }
        if (!com.javaweb.utils.CSRFUtils.validateToken(sessionCsrf, requestCsrf)) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return;
        }

        String action = request.getParameter("action");
        String orderIdStr = request.getParameter("orderId");
        if ("approve".equalsIgnoreCase(action) && orderIdStr != null) {
            try {
                int orderId = Integer.parseInt(orderIdStr.trim());
                HoaDon hd = hoaDonDAO.getHoaDonByMaDonHang(orderId);
                if (hd != null) {
                    hoaDonDAO.approveHoaDon(hd.getMaHoaDon(), currentUser.getHoTen());
                    try {
                        new com.javaweb.dao.LogHeThongDAO().insertLog(currentUser.getMaNguoiDung(), 
                                "Duyệt & Đóng dấu điện tử thành công hóa đơn #" + hd.getMaHoaDon() + " (Đơn #" + orderId + ")", "HOA_DON");
                    } catch (Exception ignored) {}
                }
                response.sendRedirect(request.getContextPath() + "/order/invoice?id=" + orderId + "&msg=approved");
                return;
            } catch (Exception ignored) {}
        }
        response.sendRedirect(request.getContextPath() + "/admin/orders");
    }
}
