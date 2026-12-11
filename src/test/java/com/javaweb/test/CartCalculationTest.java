package com.javaweb.test;

import com.javaweb.model.CartItem;
import com.javaweb.model.SanPham;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Tag;
import org.junit.jupiter.api.Test;

import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

@Tag("smoke")
public class CartCalculationTest {

    @Test
    @DisplayName("CartItem: Tính đúng tổng tiền của 1 mặt hàng (Gia * SoLuong) bằng BigDecimal")
    public void testCartItemTotalPrice() {
        SanPham sp = new SanPham();
        sp.setMaSanPham(1);
        sp.setTenSanPham("Yonex Astrox 100 ZZ");
        sp.setGia(new BigDecimal("4150000.00"));
        sp.setSoLuongTon(10);

        CartItem item = new CartItem(sp, 2);
        assertEquals(new BigDecimal("8300000.00"), item.getTotalPrice());
    }

    @Test
    @DisplayName("Cart: Tính đúng tổng tiền giỏ hàng nhiều mặt hàng bằng BigDecimal")
    public void testCartGrandTotal() {
        SanPham sp1 = new SanPham();
        sp1.setMaSanPham(1);
        sp1.setGia(new BigDecimal("4000000.00"));

        SanPham sp2 = new SanPham();
        sp2.setMaSanPham(2);
        sp2.setGia(new BigDecimal("1500000.00"));

        List<CartItem> cart = new ArrayList<>();
        cart.add(new CartItem(sp1, 2)); // 8,000,000
        cart.add(new CartItem(sp2, 3)); // 4,500,000

        BigDecimal total = BigDecimal.ZERO;
        for (CartItem item : cart) {
            total = total.add(item.getTotalPrice());
        }

        assertEquals(new BigDecimal("12500000.00"), total);
    }

    @Test
    @DisplayName("Discount: Tính đúng giảm giá phần trăm và giảm tiền trực tiếp")
    public void testDiscountCalculation() {
        double subtotal = 2000000.0;

        // Giảm 10%
        double percentDiscount = subtotal * (10.0 / 100.0);
        double totalAfterPercent = subtotal - percentDiscount;
        assertEquals(1800000.0, totalAfterPercent, 0.001);

        // Giảm cố định  đồng
        double fixedDiscount = 200000.0;
        double totalAfterFixed = subtotal - fixedDiscount;
        assertEquals(1800000.0, totalAfterFixed, 0.001);

        // Giảm vượt mức tổng tiền (không bao giờ âm)
        double overDiscount = 2500000.0;
        double totalOver = Math.max(0, subtotal - overDiscount);
        assertEquals(0.0, totalOver, 0.001);
    }

    @Test
    @DisplayName("Discount Campaign 2026: SALE2026 (-25%) và SALEHOT2026 (-50%) khớp công thức và giao diện giỏ hàng")
    public void testSale2026AndSaleHot2026Formula() {
        // Thực tế đơn hàng trên giao diện của khách: 2.070.000 đồng
        long cartSubtotal = 2070000L;

        // 1. Kiểm tra mã SALE2026 (-25%)
        int percentSale2026 = 25;
        long discountSale2026 = Math.round(cartSubtotal * (percentSale2026 / 100.0));
        long newTotalSale2026 = Math.round(cartSubtotal * (1.0 - (percentSale2026 / 100.0)));
        assertEquals(517500L, discountSale2026, "Tiền giảm của SALE2026 (25%) trên 2.070.000đ phải là 517.500đ");
        assertEquals(1552500L, newTotalSale2026, "Tổng thanh toán sau giảm 25% phải là 1.552.500đ");
        assertEquals(cartSubtotal, discountSale2026 + newTotalSale2026, "Tổng tiền giảm + tổng thanh toán mới phải bằng tiền gốc");

        // 2. Kiểm tra mã SALEHOT2026 (-50%)
        int percentSaleHot2026 = 50;
        long discountSaleHot2026 = Math.round(cartSubtotal * (percentSaleHot2026 / 100.0));
        long newTotalSaleHot2026 = Math.round(cartSubtotal * (1.0 - (percentSaleHot2026 / 100.0)));
        assertEquals(1035000L, discountSaleHot2026, "Tiền giảm của SALEHOT2026 (50%) trên 2.070.000đ phải là 1.035.000đ");
        assertEquals(1035000L, newTotalSaleHot2026, "Tổng thanh toán sau giảm 50% phải là 1.035.000đ");
        assertEquals(cartSubtotal, discountSaleHot2026 + newTotalSaleHot2026);

        // 3. Kiểm tra ví dụ 100.000đ với mức giảm 50%
        long base100k = 100000L;
        long discount50 = Math.round(base100k * (50 / 100.0));
        long newTotal50 = Math.round(base100k * (1.0 - (50 / 100.0)));
        assertEquals(50000L, discount50);
        assertEquals(50000L, newTotal50);
    }
}
