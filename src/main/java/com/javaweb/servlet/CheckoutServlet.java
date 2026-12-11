package com.javaweb.servlet;


import com.javaweb.utils.ViewResolver;
import com.javaweb.dao.DiscountDAO;
import com.javaweb.dao.LogHeThongDAO;
import com.javaweb.dao.OrderDAO;
import com.javaweb.dao.ProductDAO;
import com.javaweb.dao.ThongBaoDAO;
import com.javaweb.dao.UserDAO;
import com.javaweb.model.CartItem;
import com.javaweb.model.ChiTietDonHang;
import com.javaweb.model.DonHang;
import com.javaweb.model.MaGiamGia;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.SanPham;
import com.javaweb.model.ThanhToan;
import com.javaweb.model.ThongBao;
import com.javaweb.service.ProvinceService;
import com.javaweb.utils.AuthUtil;
import com.javaweb.utils.ValidationUtils;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;
import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.List;
import java.util.logging.Level;
import java.util.logging.Logger;

/**
 * FR-17, FR-18: Xử lý đặt hàng và thanh toán.
 * Server-side dynamic price recalculation and strict transaction management.
 */
@WebServlet(name = "CheckoutServlet", urlPatterns = {"/checkout"})
public class CheckoutServlet extends HttpServlet {
    private static final Logger LOGGER = Logger.getLogger(CheckoutServlet.class.getName());

    private final OrderDAO orderDAO = new OrderDAO();
    private final ProductDAO productDAO = new ProductDAO();
    private final DiscountDAO discountDAO = new DiscountDAO();
    private final ThongBaoDAO thongBaoDAO = new ThongBaoDAO();
    private final LogHeThongDAO logDAO = new LogHeThongDAO();
    private final UserDAO userDAO = new UserDAO();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        String action = request.getParameter("action");
        if ("validate-coupon".equalsIgnoreCase(action) || "check-coupon".equalsIgnoreCase(action)) {
            handleValidateCoupon(request, response);
            return;
        }
        HttpSession session = request.getSession();
        NguoiDung user = (NguoiDung) session.getAttribute("user");
        
        if (user == null) {
            response.sendRedirect(request.getContextPath() + "/login");
            return;
        }

        // PRG Pattern: Hiển thị trang đặt hàng thành công qua GET
        if ("true".equals(request.getParameter("success"))) {
            Integer lastOrderId = (Integer) session.getAttribute("lastOrderId");
            if (lastOrderId != null) {
                DonHang order = orderDAO.getOrderById(lastOrderId);
                if (order != null && (order.getMaNguoiDung() == user.getMaNguoiDung() || "Admin".equalsIgnoreCase(user.getVaiTro()))) {
                    request.setAttribute("order", order);
                    request.getRequestDispatcher(ViewResolver.resolve(request, "client", "checkout_success")).forward(request, response);
                    return;
                }
            }
            response.sendRedirect(request.getContextPath() + "/order-history");
            return;
        }

        // Luôn làm mới thông tin người dùng từ Database để nhận địa chỉ chuẩn xác nhất khi vừa cập nhật Profile
        try {
            NguoiDung freshUser = userDAO.findById(user.getMaNguoiDung());
            if (freshUser != null) {
                com.javaweb.utils.AuthUtil.stripCredentials(freshUser);
                user = freshUser;
                session.setAttribute("user", freshUser);
            }
        } catch (Exception e) {
            LOGGER.log(Level.WARNING, "Lỗi nạp lại thông tin người dùng ở checkout: " + e.getMessage());
        }

        @SuppressWarnings("unchecked")
        List<CartItem> cart = (List<CartItem>) session.getAttribute("cart");
        if (cart == null || cart.isEmpty()) {
            response.sendRedirect(request.getContextPath() + "/cart");
            return;
        }

        // Tạo Idempotency checkoutToken cho mỗi phiên checkout hợp lệ
        com.javaweb.utils.CSRFUtils.getToken(session);
        String checkoutToken = java.util.UUID.randomUUID().toString();
        session.setAttribute("checkoutToken", checkoutToken);
        request.setAttribute("checkoutToken", checkoutToken);

        try {
            request.setAttribute("activeDiscounts", discountDAO.getAllDiscounts());
        } catch (Exception ignored) {}

        request.getRequestDispatcher(ViewResolver.resolve(request, "client", "checkout")).forward(request, response);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");
        HttpSession session = request.getSession(false);
        NguoiDung user = (session != null) ? (NguoiDung) session.getAttribute("user") : null;

        if (user == null) {
            response.sendRedirect(request.getContextPath() + "/login");
            return;
        }

        // Validate CSRF Token (strict fail-closed)
        if (!com.javaweb.utils.CSRFUtils.validateToken(request)) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return;
        }

        // Idempotency token check - Bắt buộc có checkoutToken khớp trong session (chống bypass POST trực tiếp)
        String formCheckoutToken = request.getParameter("checkoutToken");
        String sessionCheckoutToken = (String) session.getAttribute("checkoutToken");
        if (sessionCheckoutToken == null || formCheckoutToken == null || !sessionCheckoutToken.equals(formCheckoutToken)) {
            response.sendRedirect(request.getContextPath() + "/cart?error=invalid_checkout_token");
            return;
        }

        @SuppressWarnings("unchecked")
        List<CartItem> cart = (List<CartItem>) session.getAttribute("cart");
        if (cart == null || cart.isEmpty()) {
            response.sendRedirect(request.getContextPath() + "/cart");
            return;
        }

        // Idempotency lock - chống click đúp đặt trùng đơn hàng
        synchronized (session) {
            if (Boolean.TRUE.equals(session.getAttribute("isProcessingCheckout"))) {
                response.sendRedirect(request.getContextPath() + "/cart");
                return;
            }
            session.setAttribute("isProcessingCheckout", true);
        }

        try {
            String fullName = request.getParameter("fullName");
            String phone = request.getParameter("phone");
            String address = request.getParameter("address");
            String note = request.getParameter("note");
            String paymentMethod = request.getParameter("paymentMethod");
            String province = request.getParameter("province");
            String ward = request.getParameter("ward");
            String street = request.getParameter("street");
            String district = request.getParameter("district");
            String maSoThue = request.getParameter("maSoThue");
            if ((maSoThue == null || maSoThue.trim().isEmpty()) && user.getCccd() != null && !user.getCccd().trim().isEmpty()) {
                maSoThue = user.getCccd().trim();
            }

            if (maSoThue != null && !maSoThue.trim().isEmpty()) {
                String cleanMst = maSoThue.trim().toUpperCase();
                if (ValidationUtils.isValidTaxCode(cleanMst)) {
                    if (user.getMaSoThue() == null || !cleanMst.equalsIgnoreCase(user.getMaSoThue().trim())) {
                        user.setMaSoThue(cleanMst);
                        userDAO.updateProfile(user);
                        AuthUtil.stripCredentials(user);
                        session.setAttribute("user", user);
                    }
                }
            }

            if (province != null && !province.trim().isEmpty()) {
                address = ProvinceService.getInstance().formatAddressWithHistoricalSupport(street, ward, district, province);
            }
            
            if (!ValidationUtils.isValidFullName(fullName) || 
                phone == null || phone.trim().isEmpty() || 
                address == null || address.trim().isEmpty()) {
                request.setAttribute("errorMessage", "Vui lòng nhập đầy đủ thông tin giao hàng!");
                request.getRequestDispatcher(ViewResolver.resolve(request, "client", "checkout")).forward(request, response);
                return;
            }

            // Server-side validation cho số điện thoại (NFR-08)
            if (!ValidationUtils.isValidPhone(phone)) {
                request.setAttribute("errorMessage", "Số điện thoại không hợp lệ (Phải bắt đầu bằng 0 và có 10-11 chữ số)!");
                request.getRequestDispatcher(ViewResolver.resolve(request, "client", "checkout")).forward(request, response);
                return;
            }

        // Server-side recalculation directly from Database using BigDecimal
        BigDecimal totalAmount = BigDecimal.ZERO;
        List<ChiTietDonHang> orderDetails = new ArrayList<>();

        for (CartItem item : cart) {
            if (item == null || item.getProduct() == null || item.getQuantity() <= 0 || item.getQuantity() > ValidationUtils.MAX_ITEM_QUANTITY) {
                request.setAttribute("errorMessage", "Số lượng sản phẩm trong giỏ hàng không hợp lệ (1-" + ValidationUtils.MAX_ITEM_QUANTITY + ")!");
                request.getRequestDispatcher(ViewResolver.resolve(request, "client", "checkout")).forward(request, response);
                return;
            }

            SanPham dbProduct = productDAO.getProductById(item.getProduct().getMaSanPham());
            if (dbProduct == null || (!"Active".equalsIgnoreCase(dbProduct.getTrangThai()) && dbProduct.getTrangThai() != null)) {
                request.setAttribute("errorMessage", "Sản phẩm \"" + item.getProduct().getTenSanPham() + "\" hiện không còn kinh doanh!");
                request.getRequestDispatcher(ViewResolver.resolve(request, "client", "checkout")).forward(request, response);
                return;
            }

            if (item.getQuantity() > dbProduct.getSoLuongTon()) {
                request.setAttribute("errorMessage", "Sản phẩm \"" + dbProduct.getTenSanPham() + "\" chỉ còn lại " + dbProduct.getSoLuongTon() + " sản phẩm trong kho!");
                request.getRequestDispatcher(ViewResolver.resolve(request, "client", "checkout")).forward(request, response);
                return;
            }

            BigDecimal itemPrice = dbProduct.getGia();
            if (itemPrice == null || itemPrice.compareTo(BigDecimal.ZERO) <= 0) {
                request.setAttribute("errorMessage", "Giá sản phẩm \"" + dbProduct.getTenSanPham() + "\" không hợp lệ!");
                request.getRequestDispatcher(ViewResolver.resolve(request, "client", "checkout")).forward(request, response);
                return;
            }
            totalAmount = totalAmount.add(itemPrice.multiply(BigDecimal.valueOf(item.getQuantity())));

            ChiTietDonHang detail = new ChiTietDonHang();
            detail.setMaSanPham(dbProduct.getMaSanPham());
            detail.setSoLuong(item.getQuantity());
            detail.setGiaBan(itemPrice);
            orderDetails.add(detail);
        }

        if (orderDetails.isEmpty() || totalAmount.compareTo(BigDecimal.ZERO) <= 0) {
            request.setAttribute("errorMessage", "Tổng giá trị đơn hàng không hợp lệ!");
            request.getRequestDispatcher(ViewResolver.resolve(request, "client", "checkout")).forward(request, response);
            return;
        }

        // Voucher & Flash Sale Validation with BigDecimal
        String couponCode = request.getParameter("couponCode");
        Integer maGiamGia = null;
        if (couponCode != null && !couponCode.trim().isEmpty()) {
            com.javaweb.service.CouponService.ValidationResult couponResult =
                    new com.javaweb.service.CouponService(discountDAO).validateCoupon(couponCode, totalAmount);
            if (!couponResult.isValid()) {
                request.setAttribute("errorMessage", couponResult.getMessage());
                request.getRequestDispatcher(ViewResolver.resolve(request, "client", "checkout")).forward(request, response);
                return;
            }
            MaGiamGia discount = couponResult.getDiscount();
            if (discount != null && discount.getMaGiamGia() > 0) {
                maGiamGia = discount.getMaGiamGia();
            }
            totalAmount = couponResult.getFinalTotal();
            if (totalAmount == null || totalAmount.compareTo(BigDecimal.ZERO) < 0) {
                totalAmount = BigDecimal.ZERO;
            }
        }

        // Tạo đối tượng DonHang
        DonHang order = new DonHang();
        order.setMaNguoiDung(user.getMaNguoiDung());
        order.setTongTien(totalAmount);
        order.setDiaChiGiaoHang(address.trim());
        order.setSoDienThoaiNhan(phone.trim());
        order.setGhiChu(note != null ? note.trim() : "");
        // Whitelist phương thức thanh toán hợp lệ (NFR-08)
        String validatedPaymentMethod = "COD";
        if ("BANKING".equalsIgnoreCase(paymentMethod)) {
            validatedPaymentMethod = "BANKING";
        } else if ("DEBT".equalsIgnoreCase(paymentMethod) || "CONG_NO".equalsIgnoreCase(paymentMethod)) {
            validatedPaymentMethod = "DEBT";
        } else if ("COD".equalsIgnoreCase(paymentMethod) || paymentMethod == null || paymentMethod.trim().isEmpty()) {
            validatedPaymentMethod = "COD";
        } else {
            request.setAttribute("errorMessage", "Phương thức thanh toán không hợp lệ!");
            request.getRequestDispatcher(ViewResolver.resolve(request, "client", "checkout")).forward(request, response);
            return;
        }

        order.setPhuongThucThanhToan(validatedPaymentMethod);
        order.setTrangThaiThanhToan("DEBT".equals(validatedPaymentMethod) ? "Công nợ" : "Chưa thanh toán");

        // Chuẩn bị đối tượng ThanhToan để insert cùng transaction
        ThanhToan payment = new ThanhToan();
        payment.setPhuongThucThanhToan(order.getPhuongThucThanhToan());
        String maGD = order.getPhuongThucThanhToan() + "_" + System.currentTimeMillis();
        payment.setMaGiaoDich(maGD);
        payment.setTrangThai("COD".equals(order.getPhuongThucThanhToan()) ? "COD" : ("DEBT".equals(order.getPhuongThucThanhToan()) ? "Công nợ" : com.javaweb.constant.PaymentStatus.PENDING_CONFIRMATION.getValue()));

        // Thực hiện transaction atomic duy nhất (Trừ tồn kho + Trừ coupon + Tạo Đơn hàng + Tạo Thanh toán + Cấp bảo hành)
        boolean success = orderDAO.placeOrder(order, orderDetails, payment, maGiamGia);

        if (success) {
            // Tạo thông báo thật cho khách hàng và toàn bộ Admin
            try {
                ThongBao tb = new ThongBao();
                tb.setMaNguoiDung(user.getMaNguoiDung());
                tb.setTieuDe("Đặt hàng thành công #" + order.getMaDonHang());
                tb.setNoiDung("Đơn hàng #" + order.getMaDonHang() + " đã được tạo thành công với tổng thanh toán " + String.format("%,.0f đồng", order.getTongTien().doubleValue()) + ".");
                tb.setLoaiThongBao("ORDER");
                tb.setLienKet(request.getContextPath() + "/order/detail?id=" + order.getMaDonHang());
                thongBaoDAO.insertNotification(tb);

                thongBaoDAO.notifyAdmins(
                        userDAO.getAdminUsers(),
                        "ORDER",
                        "Đơn hàng mới #" + order.getMaDonHang() + " từ " + user.getHoTen(),
                        "Khách hàng " + user.getHoTen() + " vừa đặt đơn #" + order.getMaDonHang()
                                + " trị giá " + String.format("%,.0f đồng", order.getTongTien().doubleValue())
                                + " (" + order.getPhuongThucThanhToan() + ").",
                        request.getContextPath() + "/admin/orders?action=viewDetail&id=" + order.getMaDonHang());

                session.setAttribute("unreadNotificationCount", thongBaoDAO.getUnreadCount(user.getMaNguoiDung()));
            } catch (Exception e) {
                LOGGER.log(Level.WARNING, "Lỗi tạo thông báo: " + e.getMessage(), e);
            }

            // Ghi Audit Log
            try {
                logDAO.insertLog(user.getMaNguoiDung(), "Đặt đơn hàng mới #" + order.getMaDonHang() + " - Tổng tiền: " + String.format("%,.0f đồng", order.getTongTien().doubleValue()), "DON_HANG");
            } catch (Exception ignored) {}

            // Xóa giỏ hàng sau khi đặt thành công
            session.removeAttribute("cart");
            session.removeAttribute("totalCartPrice");
            session.removeAttribute("totalCartPriceFormatted");
            session.removeAttribute("checkoutToken");

            session.setAttribute("lastOrderId", order.getMaDonHang());
            session.setAttribute("lastPaymentMethod", order.getPhuongThucThanhToan());

            // Yêu cầu: Với thanh toán Bank, đơn hàng chuyển vào Công nợ khách hàng để quét QR và xác nhận thanh toán
            if ("BANKING".equalsIgnoreCase(order.getPhuongThucThanhToan())) {
                response.sendRedirect(request.getContextPath() + "/customer/debt?orderId=" + order.getMaDonHang() + "&autoOpen=true");
                return;
            }

            response.sendRedirect(request.getContextPath() + "/checkout?success=true");
        } else {
            request.setAttribute("errorMessage", "Đặt hàng không thành công do sản phẩm trong kho không đủ. Vui lòng kiểm tra lại giỏ hàng!");
            request.getRequestDispatcher(ViewResolver.resolve(request, "client", "checkout")).forward(request, response);
        }
    } finally {
        session.removeAttribute("isProcessingCheckout");
    }
}

    /**
     * API kiểm tra mã ưu đãi / voucher / flash sale thời gian thực (hỗ trợ AJAX).
     */
    private void handleValidateCoupon(HttpServletRequest request, HttpServletResponse response) throws IOException {
        response.setContentType("application/json;charset=UTF-8");
        com.javaweb.service.CouponService.ValidationResult result =
                new com.javaweb.service.CouponService(discountDAO).validateCoupon(request.getParameter("code"));
        response.getWriter().write(result.toValidationJson());
    }
}
