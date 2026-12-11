package com.javaweb.test;

import com.javaweb.dao.ProductDAO;
import com.javaweb.model.SanPham;
import com.javaweb.service.ProductImageSyncService;
import org.junit.jupiter.api.Test;
import java.util.List;
import static org.junit.jupiter.api.Assertions.*;

public class CheckProduct1Test {
    @Test
    public void testCheckProduct1() {
        // Đồng bộ vật lý và CSDL
        ProductImageSyncService.syncPhysicalImagesWithDatabase("d:\\website badminton\\src\\main\\webapp");

        ProductDAO dao = new ProductDAO();
        List<SanPham> list = dao.getAllProducts();
        System.out.println("=== PRODUCTS 1 to 20 AFTER CLEANUP ===");
        int count = 0;
        int noImgCount = 0;
        for (SanPham p : list) {
            if (p.getMaSanPham() <= 20) {
                System.out.println("SP #" + p.getMaSanPham() + " | " + p.getTenSanPham() + " | AnhChinh: ["
                        + p.getAnhChinh() + "]");
                count++;
                if (p.getAnhChinh() == null || p.getAnhChinh().trim().isEmpty()) {
                    noImgCount++;
                }
            }
        }
        System.out.println("Total checked: " + count + ", No-image products: " + noImgCount);

        // SP1 phải có ảnh thật riêng
        SanPham sp1 = dao.getProductById(1);
        assertNotNull(sp1);
        assertNotNull(sp1.getAnhChinh());
        assertFalse(sp1.getAnhChinh().trim().isEmpty(), "SP #1 phải có ảnh thật riêng của chính nó");
        assertTrue(sp1.getAnhChinh().contains("SP1_"), "SP #1 phải liên kết với file ảnh SP1_*.png");

        // SP2 đến SP20 chưa add ảnh nên không có hình ảnh ("" / rỗng)
        for (int id = 2; id <= 20; id++) {
            SanPham sp = dao.getProductById(id);
            if (sp != null) {
                assertEquals("", sp.getAnhChinh(), "SP #" + id + " chưa add ảnh thì không có hình ảnh");
            }
        }
    }

    @Test
    public void testProductAscendingOrderPagination() {
        ProductDAO dao = new ProductDAO();
        List<SanPham> page1 = dao.searchProductsAdmin(null, 0, null, 1, 10);
        assertNotNull(page1);
        assertEquals(10, page1.size(), "Trang 1 phải có 10 sản phẩm");
        assertEquals(1, page1.get(0).getMaSanPham(), "Trang 1: Sản phẩm đầu tiên phải là ID 1");
        assertEquals(10, page1.get(9).getMaSanPham(), "Trang 1: Sản phẩm cuối cùng phải là ID 10");

        List<SanPham> page2 = dao.searchProductsAdmin(null, 0, null, 2, 10);
        assertNotNull(page2);
        assertEquals(10, page2.size(), "Trang 2 phải có 10 sản phẩm");
        assertEquals(11, page2.get(0).getMaSanPham(), "Trang 2: Sản phẩm đầu tiên phải là ID 11");
        assertEquals(20, page2.get(9).getMaSanPham(), "Trang 2: Sản phẩm cuối cùng phải là ID 20");

        List<SanPham> page10 = dao.searchProductsAdmin(null, 0, null, 10, 10);
        assertNotNull(page10);
        assertEquals(10, page10.size(), "Trang 10 phải có 10 sản phẩm");
        assertEquals(91, page10.get(0).getMaSanPham(), "Trang 10: Sản phẩm đầu tiên phải là ID 91");
        assertEquals(100, page10.get(9).getMaSanPham(), "Trang 10: Sản phẩm cuối cùng phải là ID 100");
    }
}
