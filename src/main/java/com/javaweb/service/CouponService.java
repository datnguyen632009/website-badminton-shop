package com.javaweb.service;

import com.javaweb.dao.DiscountDAO;
import com.javaweb.model.MaGiamGia;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.text.DecimalFormat;
import java.text.SimpleDateFormat;
import java.util.Locale;

/**
 * Centralized coupon / promotional campaign validation and discount calculation engine.
 * Ensures /cart?action=validate-coupon, /checkout?action=validate-coupon, and POST /checkout
 * enforce identical validation rules backed strictly by SQL MA_GIAM_GIA records.
 */
public class CouponService {

    private static final CouponService INSTANCE = new CouponService();

    private final DiscountDAO discountDAO;

    public CouponService() {
        this(new DiscountDAO());
    }

    public CouponService(DiscountDAO discountDAO) {
        this.discountDAO = discountDAO;
    }

    public static CouponService getInstance() {
        return INSTANCE;
    }

    public static final class ValidationResult {
        private final boolean valid;
        private final String message;
        private final MaGiamGia discount;
        private final BigDecimal discountAmount;
        private final BigDecimal finalTotal;

        private ValidationResult(boolean valid, String message, MaGiamGia discount,
                                 BigDecimal discountAmount, BigDecimal finalTotal) {
            this.valid = valid;
            this.message = message;
            this.discount = discount;
            this.discountAmount = discountAmount != null ? discountAmount : BigDecimal.ZERO;
            this.finalTotal = finalTotal != null ? finalTotal : BigDecimal.ZERO;
        }

        public static ValidationResult invalid(String message) {
            return new ValidationResult(false, message, null, BigDecimal.ZERO, BigDecimal.ZERO);
        }

        public static ValidationResult valid(MaGiamGia discount, BigDecimal discountAmount, BigDecimal finalTotal) {
            return new ValidationResult(true, "OK", discount, discountAmount, finalTotal);
        }

        public boolean isValid() {
            return valid;
        }

        public String getMessage() {
            return message;
        }

        public MaGiamGia getDiscount() {
            return discount;
        }

        public BigDecimal getDiscountAmount() {
            return discountAmount;
        }

        public BigDecimal getFinalTotal() {
            return finalTotal;
        }

        public String toValidationJson() {
            if (!valid || discount == null) {
                return "{\"success\":false,\"message\":\"" + escapeJson(message) + "\"}";
            }
            int type = discount.getLoaiGiamGia();
            double val = discount.getGiaTriGiamAsDouble();
            double minOrder = discount.getDonToiThieuAsDouble();
            double percent = (type == 1) ? val : 0.0;
            return String.format(Locale.US,
                    "{\"success\":true,\"code\":\"%s\",\"type\":%d,\"percent\":%.2f,\"value\":%.2f,\"minOrder\":%.2f,\"isFlashSale\":%b}",
                    escapeJson(discount.getMaCode()), type, percent, val, minOrder, discount.isFlashSale());
        }
    }

    /**
     * Validates a promo code without requiring an order subtotal (used by live UI coupon checks).
     */
    public ValidationResult validateCoupon(String rawCode) {
        return validateCoupon(rawCode, null);
    }

    /**
     * Validates a promo code strictly against SQL database coupons (MA_GIAM_GIA),
     * optionally verifying minimum order amount and computing final discounted total.
     */
    public ValidationResult validateCoupon(String rawCode, BigDecimal orderSubtotal) {
        if (rawCode == null || rawCode.trim().isEmpty()) {
            return ValidationResult.invalid("Vui lòng nhập mã ưu đãi!");
        }

        String normalizedCode = rawCode.trim().toUpperCase(Locale.ROOT);
        MaGiamGia discount = discountDAO != null ? discountDAO.getDiscountByCode(normalizedCode) : null;
        if (discount == null) {
            return ValidationResult.invalid("Mã ưu đãi không tồn tại!");
        }

        if (discount.getSoLuongDung() <= 0) {
            return ValidationResult.invalid("Mã giảm giá đã hết lượt sử dụng!");
        }

        if (discount.isFlashSale()) {
            if (!discount.isStarted()) {
                String startInfo = discount.getNgayBatDau() != null
                        ? " (Bắt đầu lúc: " + new SimpleDateFormat("HH:mm dd/MM/yyyy").format(discount.getNgayBatDau()) + ")"
                        : "";
                return ValidationResult.invalid("Chương trình khuyến mãi Flash Sale chưa bắt đầu" + startInfo + "!");
            }
            if (discount.isExpired()) {
                return ValidationResult.invalid("Chương trình khuyến mãi Flash Sale đã kết thúc!");
            }
        } else if (discount.isExpired()) {
            return ValidationResult.invalid("Mã giảm giá này đã hết hạn sử dụng!");
        }

        if (orderSubtotal != null) {
            BigDecimal minOrder = discount.getDonToiThieu();
            if (minOrder != null && minOrder.compareTo(BigDecimal.ZERO) > 0 && orderSubtotal.compareTo(minOrder) < 0) {
                DecimalFormat df = new DecimalFormat("#,###");
                String minFormatted = df.format(minOrder).replace(',', '.') + " đồng";
                return ValidationResult.invalid("Đơn hàng chưa đạt giá trị tối thiểu " + minFormatted + " để áp dụng mã giảm giá này!");
            }
        }

        BigDecimal safeSubtotal = (orderSubtotal != null && orderSubtotal.compareTo(BigDecimal.ZERO) > 0)
                ? orderSubtotal
                : BigDecimal.ZERO;
        BigDecimal discountAmount = calculateDiscountAmount(safeSubtotal, discount);
        BigDecimal finalTotal = safeSubtotal.subtract(discountAmount);
        if (finalTotal.compareTo(BigDecimal.ZERO) < 0) {
            finalTotal = BigDecimal.ZERO;
        }

        return ValidationResult.valid(discount, discountAmount, finalTotal);
    }

    /**
     * Calculates discount amount safely using BigDecimal arithmetic and clamping to subtotal.
     */
    public BigDecimal calculateDiscountAmount(BigDecimal subtotal, MaGiamGia discount) {
        if (subtotal == null || subtotal.compareTo(BigDecimal.ZERO) <= 0 || discount == null) {
            return BigDecimal.ZERO;
        }
        BigDecimal discountValue = discount.getGiaTriGiam();
        if (discountValue == null || discountValue.compareTo(BigDecimal.ZERO) <= 0) {
            return BigDecimal.ZERO;
        }

        BigDecimal rawDiscount;
        if (discount.getLoaiGiamGia() == 1) {
            BigDecimal cappedPercent = discountValue.min(new BigDecimal("100"));
            BigDecimal ratio = cappedPercent.divide(BigDecimal.valueOf(100), 4, RoundingMode.HALF_UP);
            rawDiscount = subtotal.multiply(ratio).setScale(2, RoundingMode.HALF_UP);
        } else {
            rawDiscount = discountValue.setScale(2, RoundingMode.HALF_UP);
        }

        if (rawDiscount.compareTo(subtotal) > 0) {
            return subtotal;
        }
        return rawDiscount.max(BigDecimal.ZERO);
    }

    private static String escapeJson(String input) {
        if (input == null) {
            return "";
        }
        return input.replace("\\", "\\\\")
                .replace("\"", "\\\"")
                .replace("\r", "")
                .replace("\n", " ");
    }
}
