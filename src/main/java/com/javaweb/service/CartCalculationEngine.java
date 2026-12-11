package com.javaweb.service;

import com.javaweb.model.CartItem;
import com.javaweb.model.SanPham;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;

/**
 * Service xử lý tính toán giỏ hàng, đặt hàng, phân trang và kiểm tra nghiệp vụ đơn hàng.
 * Nguồn chân lý duy nhất cho logic tính tiền giỏ hàng, chiết khấu voucher và phân trang sản phẩm.
 */
public final class CartCalculationEngine {

    private CartCalculationEngine() {
        // Utility / Service engine
    }

    /**
     * Tính thành tiền của một dòng sản phẩm: Đơn giá * Số lượng.
     * @throws IllegalArgumentException khi đơn giá null hoặc <= 0, hoặc số lượng <= 0
     */
    public static BigDecimal calculateItemSubtotal(BigDecimal unitPrice, int quantity) {
        if (unitPrice == null || unitPrice.compareTo(BigDecimal.ZERO) <= 0) {
            throw new IllegalArgumentException("Đơn giá sản phẩm phải lớn hơn 0");
        }
        if (quantity <= 0) {
            throw new IllegalArgumentException("Số lượng đặt hàng phải lớn hơn 0");
        }
        return unitPrice.multiply(BigDecimal.valueOf(quantity));
    }

    /**
     * Xác thực giỏ hàng trước khi checkout. Ném ngoại lệ nếu giỏ hàng rỗng.
     * @throws IllegalStateException khi giỏ hàng null hoặc rỗng
     */
    public static void validateCartForCheckout(List<CartItem> cart) {
        if (cart == null || cart.isEmpty()) {
            throw new IllegalStateException("Giỏ hàng rỗng, không thể tiến hành đặt hàng");
        }
    }

    /**
     * Tính tổng tiền thanh toán sau khi trừ voucher và cộng phí vận chuyển.
     */
    public static BigDecimal calculateGrandTotal(BigDecimal subtotal, BigDecimal voucherDiscount, BigDecimal shippingFee) {
        BigDecimal sub = (subtotal != null) ? subtotal : BigDecimal.ZERO;
        BigDecimal disc = (voucherDiscount != null) ? voucherDiscount : BigDecimal.ZERO;
        BigDecimal ship = (shippingFee != null) ? shippingFee : BigDecimal.ZERO;

        BigDecimal afterDiscount = sub.subtract(disc);
        if (afterDiscount.compareTo(BigDecimal.ZERO) < 0) {
            afterDiscount = BigDecimal.ZERO;
        }
        return afterDiscount.add(ship);
    }

    /**
     * Kiểm tra điều kiện khả dụng của số lượng yêu cầu so với tồn kho thực tế.
     */
    public static boolean checkStockAvailability(int requestedQuantity, int availableStock) {
        return requestedQuantity > 0 && requestedQuantity <= availableStock;
    }

    /**
     * Kiểm tra tính hợp lệ của mã giảm giá voucher theo hạn dùng và giá trị đơn hàng tối thiểu.
     */
    public static boolean isValidVoucher(LocalDate expiryDate, BigDecimal minOrderValue, BigDecimal currentSubtotal) {
        if (expiryDate == null || minOrderValue == null || currentSubtotal == null) {
            return false;
        }
        LocalDate today = LocalDate.now();
        if (today.isAfter(expiryDate)) {
            return false;
        }
        return currentSubtotal.compareTo(minOrderValue) >= 0;
    }

    /**
     * Tính tổng số trang phân trang dựa vào tổng số lượng mặt hàng và kích thước trang.
     */
    public static int calculateTotalPages(int totalItems, int pageSize) {
        if (pageSize <= 0) {
            return 1;
        }
        return (int) Math.ceil((double) totalItems / pageSize);
    }

    /**
     * Trích xuất danh sách mặt hàng của một trang cụ thể (phân trang an toàn).
     */
    public static <T> List<T> paginate(List<T> allItems, int page, int pageSize) {
        if (allItems == null || allItems.isEmpty()) {
            return new ArrayList<>();
        }
        int validPage = Math.max(1, page);
        int validPageSize = Math.max(1, pageSize);
        int totalPages = calculateTotalPages(allItems.size(), validPageSize);
        if (validPage > totalPages) {
            return new ArrayList<>();
        }
        int startIndex = (validPage - 1) * validPageSize;
        int endIndex = Math.min(startIndex + validPageSize, allItems.size());
        return allItems.subList(startIndex, endIndex);
    }

    /**
     * Lọc danh sách sản phẩm theo từ khóa tìm kiếm (so sánh tên hoặc thương hiệu, không phân biệt hoa thường).
     */
    public static List<SanPham> filterByKeyword(List<SanPham> products, String keyword) {
        List<SanPham> result = new ArrayList<>();
        if (products == null || keyword == null || keyword.trim().isEmpty()) {
            return result;
        }
        String cleanKw = keyword.trim().toLowerCase();
        for (SanPham p : products) {
            if (p != null) {
                boolean matchName = p.getTenSanPham() != null && p.getTenSanPham().toLowerCase().contains(cleanKw);
                boolean matchBrand = p.getThuongHieu() != null && p.getThuongHieu().toLowerCase().contains(cleanKw);
                if (matchName || matchBrand) {
                    result.add(p);
                }
            }
        }
        return result;
    }

    /**
     * Xử lý cơ chế toàn vẹn dữ liệu khi xóa sản phẩm:
     * Nếu sản phẩm đã có đơn hàng, chuyển trạng thái sang "Inactive" (Soft Delete).
     * @return true nếu cho phép xóa cứng (Hard Delete), false nếu chuyển sang xóa mềm (Soft Delete)
     */
    public static boolean processProductDeletion(SanPham product, boolean hasExistingOrders) {
        if (product == null) {
            return false;
        }
        if (hasExistingOrders) {
            product.setTrangThai("Inactive");
            return false; // Chuyển Soft Delete, không xóa cứng
        }
        return true; // Được phép xóa cứng khi chưa có đơn hàng
    }
}
