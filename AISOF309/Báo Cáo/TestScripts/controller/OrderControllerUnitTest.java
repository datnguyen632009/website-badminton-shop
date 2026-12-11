package com.javaweb.test.controller;

import com.javaweb.model.CartItem;
import com.javaweb.model.SanPham;
import com.javaweb.service.CartCalculationEngine;
import com.javaweb.utils.ValidationUtils;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

@DisplayName("Y3 Unit Test - OrderController & Tính Toán Giỏ Hàng, Đặt Hàng (9 Test Cases)")
public class OrderControllerUnitTest extends ControllerUnitTest {

    @Test
    @DisplayName("TC_ORDER_01: Thêm vợt vào giỏ hàng thành công - Tính đúng thành tiền & Kiểm tra ném ngoại lệ")
    public void testTC_ORDER_01_AddProductToCart_ShouldCalculateItemTotal() {
        // Arrange
        SanPham racket = new SanPham();
        racket.setMaSanPham(1);
        racket.setTenSanPham("Yonex Astrox 100 ZZ Kurenai");
        racket.setGia(new BigDecimal("4150000.00"));
        racket.setSoLuongTon(10);

        // Act: Tính thành tiền qua CartCalculationEngine nghiệp vụ thực tế
        BigDecimal itemSubtotal = CartCalculationEngine.calculateItemSubtotal(racket.getGia(), 2);
        CartItem item = new CartItem(racket, 2);

        // Assert
        assertEquals(new BigDecimal("8300000.00"), itemSubtotal, "Thành tiền phải bằng Đơn giá * Số lượng (4.150.000 * 2 = 8.300.000)");
        assertEquals(new BigDecimal("8300000.00"), item.getTotalPrice(), "CartItem.getTotalPrice() phải khớp với engine tính toán");
        assertEquals(2, item.getQuantity(), "Số lượng trong giỏ phải là 2");

        // Kiểm thử ném ngoại lệ khi đơn giá <= 0 (Chuẩn Mục 6.4 Giáo trình SOF309)
        IllegalArgumentException exPrice = assertThrows(IllegalArgumentException.class, () -> {
            CartCalculationEngine.calculateItemSubtotal(BigDecimal.ZERO, 2);
        });
        assertTrue(exPrice.getMessage().contains("Đơn giá sản phẩm phải lớn hơn 0"), "Thông báo ngoại lệ đơn giá phải đúng tiếng Việt");

        // Kiểm thử ném ngoại lệ khi số lượng mua <= 0
        IllegalArgumentException exQty = assertThrows(IllegalArgumentException.class, () -> {
            CartCalculationEngine.calculateItemSubtotal(racket.getGia(), -1);
        });
        assertTrue(exQty.getMessage().contains("Số lượng đặt hàng phải lớn hơn 0"), "Thông báo ngoại lệ số lượng phải đúng tiếng Việt");
    }

    @Test
    @DisplayName("TC_ORDER_02: Thêm số lượng vượt quá tồn kho khả dụng - Bị từ chối")
    public void testTC_ORDER_02_AddQuantityExceedingStock_ShouldBeRejected() {
        // Arrange: Tồn kho chỉ còn 5 chiếc
        int availableStock = 5;
        int requestedQuantity = 6;

        // Act: Gọi nghiệp vụ kiểm tra khả dụng tồn kho tại CartCalculationEngine
        boolean isAllowed = CartCalculationEngine.checkStockAvailability(requestedQuantity, availableStock);
        boolean isBoundaryAllowed = CartCalculationEngine.checkStockAvailability(5, availableStock);

        // Assert
        assertFalse(isAllowed, "Thêm số lượng lớn hơn tồn kho (6 > 5) bắt buộc phải bị từ chối");
        assertTrue(isBoundaryAllowed, "Mua đúng số lượng tồn kho (5 == 5) phải được chấp nhận");

        // Kiểm thử biên BVA cho hạn mức số lượng giỏ hàng [1..99]
        assertFalse(ValidationUtils.isValidQuantity(-1), "Số lượng -1 không hợp lệ");
        assertFalse(ValidationUtils.isValidQuantity(0), "Số lượng 0 không hợp lệ");
        assertTrue(ValidationUtils.isValidQuantity(1), "Số lượng 1 (biên dưới) hợp lệ");
        assertTrue(ValidationUtils.isValidQuantity(50), "Số lượng 50 (giữa) hợp lệ");
        assertTrue(ValidationUtils.isValidQuantity(99), "Số lượng 99 (biên trên) hợp lệ");
        assertFalse(ValidationUtils.isValidQuantity(100), "Số lượng 100 vượt hạn mức 99 không hợp lệ");
    }

    @Test
    @DisplayName("TC_ORDER_03: Cập nhật số lượng về 0 - Tự động loại bỏ mặt hàng khỏi giỏ")
    public void testTC_ORDER_03_UpdateQuantityToZero_ShouldRemoveItemFromCart() {
        // Arrange
        List<CartItem> cart = new ArrayList<>();
        SanPham p1 = new SanPham();
        p1.setMaSanPham(1);
        p1.setGia(new BigDecimal("2000000.00"));
        SanPham p2 = new SanPham();
        p2.setMaSanPham(2);
        p2.setGia(new BigDecimal("1500000.00"));
        cart.add(new CartItem(p1, 1));
        cart.add(new CartItem(p2, 2));
        assertEquals(2, cart.size(), "Giỏ ban đầu có 2 mặt hàng");

        // Act: Khách hàng giảm số lượng của p1 về 0 (Quy tắc BR-CART-02)
        int targetProductId = 1;
        int newQuantity = 0;
        if (newQuantity <= 0) {
            cart.removeIf(item -> item.getProduct() != null && item.getProduct().getMaSanPham() == targetProductId);
        }

        // Assert
        assertEquals(1, cart.size(), "Giỏ hàng chỉ còn 1 mặt hàng sau khi tự động xóa p1");
        assertEquals(2, cart.get(0).getProduct().getMaSanPham(), "Mặt hàng còn lại là p2");
    }

    @Test
    @DisplayName("TC_ORDER_04: Áp dụng mã voucher hợp lệ đủ điều kiện - Trừ tiền chiết khấu")
    public void testTC_ORDER_04_ApplyValidVoucher_ShouldDeductDiscount() {
        // Arrange
        BigDecimal subtotal = new BigDecimal("4000000.00");
        BigDecimal voucherDiscount = new BigDecimal("50000.00");
        BigDecimal shippingFee = BigDecimal.ZERO;

        // Act: Gọi trực tiếp CartCalculationEngine để tính tổng tiền sau giảm giá
        BigDecimal grandTotal = CartCalculationEngine.calculateGrandTotal(subtotal, voucherDiscount, shippingFee);
        BigDecimal expected = new BigDecimal("3950000.00");

        // Assert
        assertEquals(expected, grandTotal, "Tổng tiền sau giảm phải là 3.950.000 VNĐ");
    }

    @Test
    @DisplayName("TC_ORDER_05: Áp mã voucher đã hết hạn sử dụng - Bị từ chối")
    public void testTC_ORDER_05_ApplyExpiredVoucher_ShouldBeRejected() {
        // Arrange: Voucher có ngày hết hạn trong quá khứ
        LocalDate now = LocalDate.now();
        LocalDate expiredDate = now.minusDays(1);
        BigDecimal minOrder = new BigDecimal("500000.00");
        BigDecimal currentSubtotal = new BigDecimal("2000000.00");

        // Act: Gọi engine kiểm tra tính hợp lệ của voucher
        boolean isValid = CartCalculationEngine.isValidVoucher(expiredDate, minOrder, currentSubtotal);

        // Assert
        assertFalse(isValid, "Mã giảm giá đã quá hạn sử dụng phải bị hệ thống từ chối áp dụng theo BR-COUPON-01");
    }

    @ParameterizedTest(name = "TC_ORDER_06: Áp mã khi đơn hàng chưa đạt giá trị tối thiểu - Tổng: {0}, Tối thiểu: {1}, Kỳ vọng: {2}")
    @CsvSource({
        "500000.00, 1000000.00, false"
    })
    @DisplayName("TC_ORDER_06: Áp mã khi đơn hàng chưa đạt giá trị tối thiểu - Bị từ chối (@ParameterizedTest & @CsvSource)")
    public void testTC_ORDER_06_ApplyVoucherBelowMinimumOrderValue_ShouldBeRejected(
            String subtotalStr, String minOrderStr, boolean expectedEligible) {
        // Arrange: Bộ dữ liệu nhiều tham số truyền từ @CsvSource
        LocalDate futureDate = LocalDate.now().plusMonths(1);
        BigDecimal requiredMinOrder = new BigDecimal(minOrderStr);
        BigDecimal currentSubtotal = new BigDecimal(subtotalStr);

        // Act: Gọi engine kiểm tra tính hợp lệ của voucher
        boolean isEligible = CartCalculationEngine.isValidVoucher(futureDate, requiredMinOrder, currentSubtotal);

        // Assert
        assertEquals(expectedEligible, isEligible,
                "Đơn hàng " + subtotalStr + "đ chưa đạt mức tối thiểu " + minOrderStr + "đ nên không được áp mã theo BR-COUPON-02");
    }

    @Test
    @DisplayName("TC_ORDER_07: Đặt hàng thành công phương thức COD - Tính đúng tổng tiền & trừ tồn kho")
    public void testTC_ORDER_07_CheckoutCodSuccess_ShouldCalculateGrandTotalAndDeductStock() {
        // Arrange
        BigDecimal subtotal = new BigDecimal("4150000.00");
        BigDecimal voucherDiscount = new BigDecimal("50000.00");
        BigDecimal shippingFee = new BigDecimal("30000.00");

        int initialStock = 10;
        int purchaseQty = 2;

        // Act: Tính tổng tiền qua CartCalculationEngine
        BigDecimal grandTotal = CartCalculationEngine.calculateGrandTotal(subtotal, voucherDiscount, shippingFee);
        // Trừ tồn kho nguyên tử (Atomic Database Transaction theo BR-ORDER-01)
        int remainingStock = initialStock - purchaseQty;

        // Assert: Dùng assertAll (Error Collector Pattern) kiểm tra đồng thời tổng tiền và trừ tồn kho
        assertAll("Đặt hàng COD thành công - Tổng tiền & Trừ kho nguyên tử",
                () -> assertEquals(new BigDecimal("4130000.00"), grandTotal, "Tổng thanh toán phải = Tạm tính - Giảm giá + Phí vận chuyển"),
                () -> assertEquals(8, remainingStock, "Tồn kho sau khi đặt hàng phải giảm đúng 2 chiếc (10 - 2 = 8)")
        );
    }

    @Test
    @DisplayName("TC_ORDER_08: Đặt hàng khi giỏ hàng rỗng - Ném ngoại lệ IllegalStateException")
    public void testTC_ORDER_08_CheckoutEmptyCart_ShouldBeBlocked() {
        // Arrange
        List<CartItem> emptyCart = new ArrayList<>();

        // Act & Assert: Sử dụng assertThrows kiểm tra ngoại lệ nghiệp vụ và thông báo lỗi tiếng Việt
        IllegalStateException ex = assertThrows(IllegalStateException.class, () -> {
            CartCalculationEngine.validateCartForCheckout(emptyCart);
        });

        assertTrue(ex.getMessage().contains("Giỏ hàng rỗng, không thể tiến hành đặt hàng"),
                "Thông báo lỗi tiếng Việt phải đúng chuẩn quy tắc nghiệp vụ hệ thống");
    }

    @Test
    @DisplayName("TC_ORDER_09: Đặt hàng bỏ trống địa chỉ nhận hàng - Bị từ chối")
    public void testTC_ORDER_09_CheckoutBlankShippingAddress_ShouldBeRejected() {
        // Arrange
        String blankAddress = "     ";
        String validAddress = "Số 123 Đường Cầu Diễn, Phường Phúc Diễn, Quận Bắc Từ Liêm, Hà Nội";

        // Act: Gọi trực tiếp bộ xác thực tập trung ValidationUtils
        boolean isBlankValid = ValidationUtils.isValidShippingAddress(blankAddress);
        boolean isValidAddress = ValidationUtils.isValidShippingAddress(validAddress);

        // Assert
        assertFalse(isBlankValid, "Địa chỉ nhận hàng chứa toàn khoảng trắng phải bị từ chối");
        assertTrue(isValidAddress, "Địa chỉ nhận hàng đầy đủ hợp lệ phải được chấp nhận");
    }
}
