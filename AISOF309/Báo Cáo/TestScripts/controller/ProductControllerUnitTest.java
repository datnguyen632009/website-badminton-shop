package com.javaweb.test.controller;

import com.javaweb.model.SanPham;
import com.javaweb.service.CartCalculationEngine;
import com.javaweb.utils.ValidationUtils;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;

import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

@DisplayName("Y3 Unit Test - ProductController & Quản Lý Sản Phẩm Vợt Cầu Lông (8 Test Cases)")
public class ProductControllerUnitTest extends ControllerUnitTest {

    @Test
    @DisplayName("TC_PROD_01: Xem danh sách & Phân trang sản phẩm vợt cầu lông")
    public void testTC_PROD_01_ProductPagination_ShouldCalculateCorrectTotalPages() {
        // Arrange: Giả lập 100 sản phẩm trong hệ thống
        List<SanPham> allProducts = new ArrayList<>();
        for (int i = 1; i <= 100; i++) {
            SanPham p = new SanPham();
            p.setMaSanPham(i);
            p.setTenSanPham("Vợt Cầu Lông Pro Model #" + i);
            p.setThuongHieu("Yonex");
            p.setGia(new BigDecimal("2500000.00"));
            allProducts.add(p);
        }
        int pageSize = 12;
        int currentPage = 1;

        // Act: Gọi trực tiếp CartCalculationEngine để phân trang sản phẩm
        int totalPages = CartCalculationEngine.calculateTotalPages(allProducts.size(), pageSize);
        List<SanPham> page1Products = CartCalculationEngine.paginate(allProducts, currentPage, pageSize);

        // Assert
        assertEquals(9, totalPages, "Tổng số trang với 100 sản phẩm (12 sp/trang) phải là 9 trang");
        assertEquals(12, page1Products.size(), "Trang 1 phải hiển thị chính xác 12 sản phẩm");
        assertEquals(1, page1Products.get(0).getMaSanPham(), "Phần tử đầu tiên của trang 1 có ID = 1");
        assertEquals(12, page1Products.get(11).getMaSanPham(), "Phần tử cuối cùng của trang 1 có ID = 12");
    }

    @Test
    @DisplayName("TC_PROD_02: Tìm kiếm vợt cầu lông theo từ khóa thông minh")
    public void testTC_PROD_02_ProductSearchByKeyword_ShouldFilterMatchingRackets() {
        // Arrange
        List<SanPham> products = new ArrayList<>();
        SanPham p1 = new SanPham();
        p1.setMaSanPham(1);
        p1.setTenSanPham("Yonex Astrox 100 ZZ Kurenai");
        p1.setThuongHieu("Yonex");
        products.add(p1);

        SanPham p2 = new SanPham();
        p2.setMaSanPham(2);
        p2.setTenSanPham("Yonex Astrox 88D Pro");
        p2.setThuongHieu("Yonex");
        products.add(p2);

        SanPham p3 = new SanPham();
        p3.setMaSanPham(3);
        p3.setTenSanPham("Victor Thruster Ryuga II");
        p3.setThuongHieu("Victor");
        products.add(p3);

        String keyword = "Astrox";

        // Act: Gọi trực tiếp engine lọc sản phẩm theo từ khóa
        List<SanPham> searchResults = CartCalculationEngine.filterByKeyword(products, keyword);

        // Assert
        assertEquals(2, searchResults.size(), "Chỉ có 2 cây vợt thuộc dòng Astrox");
        assertTrue(searchResults.stream().anyMatch(p -> p.getMaSanPham() == 1), "Kết quả phải chứa Astrox 100 ZZ");
        assertTrue(searchResults.stream().anyMatch(p -> p.getMaSanPham() == 2), "Kết quả phải chứa Astrox 88D Pro");
        assertFalse(searchResults.stream().anyMatch(p -> p.getMaSanPham() == 3), "Kết quả không được chứa Victor Thruster");
    }

    @Test
    @DisplayName("TC_PROD_03: Khởi tạo sản phẩm vợt cầu lông hợp lệ với đầy đủ thông số kỹ thuật")
    public void testTC_PROD_03_CreateValidProduct_ShouldSetAllSpecifications() {
        // Arrange & Act
        SanPham racket = new SanPham();
        racket.setMaSanPham(101);
        racket.setTenSanPham("Yonex Nanoflare 1000Z Pro");
        racket.setMaDanhMuc(1); // Yonex
        racket.setGia(new BigDecimal("4350000.00"));
        racket.setSoLuongTon(20);
        racket.setLoaiVot("Công thủ toàn diện");
        racket.setDoCung("Cứng");
        racket.setTrongLuong("4U (83g)");

        // Assert: Dùng assertAll (Error Collector Pattern) kiểm tra đồng thời mọi thông số kỹ thuật
        assertAll("Kiểm tra đầy đủ thông số kỹ thuật sản phẩm vợt",
                () -> assertEquals("Yonex Nanoflare 1000Z Pro", racket.getTenSanPham(), "Tên vợt phải khớp"),
                () -> assertEquals(1, racket.getMaDanhMuc(), "Mã danh mục phải là 1 (Yonex)"),
                () -> assertEquals(new BigDecimal("4350000.00"), racket.getGia(), "Đơn giá phải là 4.350.000 VNĐ"),
                () -> assertEquals(20, racket.getSoLuongTon(), "Tồn kho phải là 20 cây"),
                () -> assertEquals("Công thủ toàn diện", racket.getLoaiVot(), "Lối chơi phải là Công thủ toàn diện"),
                () -> assertEquals("Cứng", racket.getDoCung(), "Độ cứng thân vợt phải là Cứng"),
                () -> assertEquals("4U (83g)", racket.getTrongLuong(), "Trọng lượng vợt phải là 4U (83g)")
        );
    }

    @Test
    @DisplayName("TC_PROD_04: Thêm sản phẩm giá bằng 0 (Biên BVA dưới) - Bị từ chối")
    public void testTC_PROD_04_ProductPriceZero_BoundaryLower_ShouldFailValidation() {
        // Arrange
        BigDecimal priceZero = BigDecimal.ZERO;

        // Act: Gọi trực tiếp bộ xác thực tập trung ValidationUtils
        boolean isValidPrice = ValidationUtils.isValidProductPrice(priceZero);

        // Assert
        assertFalse(isValidPrice, "Giá sản phẩm bằng 0 phải bị từ chối theo BR-PROD-01");
    }

    @ParameterizedTest(name = "TC_PROD_05: Thêm sản phẩm giá âm (Biên BVA âm) - Giá trị: {0}")
    @ValueSource(strings = {"-50000.00"})
    @DisplayName("TC_PROD_05: Thêm sản phẩm giá âm (Biên BVA âm) - Bị từ chối (@ParameterizedTest & @ValueSource)")
    public void testTC_PROD_05_ProductPriceNegative_BoundaryNegative_ShouldFailValidation(String priceStr) {
        // Arrange: Giá trị kiểm thử biên BVA âm truyền từ @ValueSource
        BigDecimal priceNegative = new BigDecimal(priceStr);

        // Act: Gọi trực tiếp ValidationUtils.isValidProductPrice
        boolean isValidPrice = ValidationUtils.isValidProductPrice(priceNegative);

        // Assert
        assertFalse(isValidPrice, "Giá sản phẩm âm (" + priceStr + ") bắt buộc phải bị từ chối theo BR-PROD-01");
    }

    @Test
    @DisplayName("TC_PROD_06: Kiểm tra ràng buộc tồn kho sản phẩm (BR-PROD-02) tại biên BVA")
    public void testTC_PROD_06_ProductStockNegative_BoundaryNegative_ShouldFailValidation() {
        // Arrange & Act: Kiểm tra các giá trị biên của tồn kho
        boolean isNegativeValid = ValidationUtils.isValidStock(-1);
        boolean isZeroValid = ValidationUtils.isValidStock(0);
        boolean isPositiveValid = ValidationUtils.isValidStock(10);

        // Assert
        assertFalse(isNegativeValid, "Số lượng tồn kho âm (-1) phải bị từ chối theo BR-PROD-02");
        assertTrue(isZeroValid, "Tồn kho = 0 là hợp lệ (sản phẩm tạm hết hàng)");
        assertTrue(isPositiveValid, "Tồn kho dương (10) là hợp lệ");
    }

    @Test
    @DisplayName("TC_PROD_07: Cập nhật giá và tồn kho sản phẩm vợt thành công")
    public void testTC_PROD_07_UpdateProductPriceAndStock_ShouldReflectNewValues() {
        // Arrange
        SanPham product = new SanPham();
        product.setMaSanPham(1);
        product.setGia(new BigDecimal("4150000.00"));
        product.setSoLuongTon(10);

        // Act: Admin điều chỉnh tăng giá và bổ sung kho
        BigDecimal newPrice = new BigDecimal("4300000.00");
        int newStock = 20;

        product.setGia(newPrice);
        product.setSoLuongTon(newStock);

        // Assert
        assertEquals(new BigDecimal("4300000.00"), product.getGia(), "Giá bán mới phải được cập nhật");
        assertEquals(20, product.getSoLuongTon(), "Số lượng tồn kho mới phải được đồng bộ");
    }

    @Test
    @DisplayName("TC_PROD_08: Toàn vẹn CSDL khi xóa vợt đã có đơn hàng - Chuyển sang ẩn (Soft Delete)")
    public void testTC_PROD_08_DeleteProductWithExistingOrders_ShouldSoftDeleteOrDeactivate() {
        // Arrange: Sản phẩm đã có đơn hàng liên kết
        SanPham product = new SanPham();
        product.setMaSanPham(1);
        product.setTenSanPham("Yonex Astrox 100 ZZ");
        product.setTrangThai("Active");
        boolean hasExistingOrders = true;

        // Act: Gọi engine xử lý toàn vẹn dữ liệu
        boolean allowHardDelete = CartCalculationEngine.processProductDeletion(product, hasExistingOrders);

        // Assert
        assertFalse(allowHardDelete, "Không được xóa cứng (Hard Delete) sản phẩm đã có quan hệ khóa ngoại đơn hàng");
        assertEquals("Inactive", product.getTrangThai(), "Trạng thái sản phẩm phải tự động chuyển sang Inactive (Soft Delete)");
    }
}
