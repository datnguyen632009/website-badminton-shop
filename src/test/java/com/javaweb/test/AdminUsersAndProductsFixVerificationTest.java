package com.javaweb.test;

import com.javaweb.dao.CategoryDAO;
import com.javaweb.dao.ProductDAO;
import com.javaweb.dao.ThongBaoDAO;
import com.javaweb.dao.UserDAO;
import com.javaweb.model.DanhMuc;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.SanPham;
import com.javaweb.model.ThongBao;
import com.javaweb.service.EmailService;
import com.javaweb.utils.PasswordUtil;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

@DisplayName("Kiểm định Sửa lỗi Admin Users (Avatar Modal, Địa chỉ V2, Thông báo Reset MK) & Lọc Danh mục Products")
public class AdminUsersAndProductsFixVerificationTest {

    @Test
    @DisplayName("1. admin/users: Modal Hồ Sơ Thành Viên tính lại avatar độc lập (V1 & V2) và cột Địa chỉ V2 giãn rộng >= 320px")
    void testManageUserModalAvatarAndAddressColumnWidth() throws Exception {
        // Arrange
        String v1 = Files.readString(Paths.get("src/main/webapp/views/admin/manage_user_v1.jsp"), StandardCharsets.UTF_8);
        String v2 = Files.readString(Paths.get("src/main/webapp/views/admin/manage_user_v2.jsp"), StandardCharsets.UTF_8);

        // Assert V1 modal recomputes modalUAvatar cleanly inside modal loop
        assertTrue(v1.contains("modalUAvatar"), "manage_user_v1.jsp phải tính lại modalUAvatar trong vòng lặp modal");
        assertTrue(v1.contains("name=\"action\" value=\"randomResetPassword\""),
                "manage_user_v1.jsp phải đồng bộ nút cấp lại mật khẩu ngẫu nhiên & gửi thông báo");

        // Assert V2 modal recomputes modalUAvatar AND widens address column
        assertTrue(v2.contains("modalUAvatar"), "manage_user_v2.jsp phải tính lại modalUAvatar trong vòng lặp modal");
        assertTrue(v2.contains(".user-address-col") && v2.contains("min-width: 320px"),
                "manage_user_v2.jsp phải giãn cột địa chỉ tối thiểu 320px");
        assertTrue(v2.contains("min-width: 1320px"),
                "Bảng userTable V2 phải có min-width >= 1320px để cột Địa Chỉ và Thao Tác không bị ép hẹp");
        assertTrue(v2.contains("bi-envelope-at-fill") && v2.contains("Gửi thông báo"),
                "Nút randomResetPassword V2 phải giữ nguyên icon và thông báo gửi thông báo tới tài khoản");
    }

    @Test
    @DisplayName("2. EmailService & ThongBaoDAO: Gửi thông báo bảo mật gắn trực tiếp vào MaNguoiDung và dọn sạch sau test")
    void testPasswordResetNotificationAttachedToAccount() {
        // Arrange
        UserDAO userDAO = new UserDAO();
        ThongBaoDAO tbDAO = new ThongBaoDAO();
        NguoiDung customer = userDAO.findByEmail("datnguyen632009@gmail.com");
        assertNotNull(customer, "Tài khoản mẫu #2 phải tồn tại trong CSDL");

        String generatedPw = PasswordUtil.generateRandomPassword(10);
        int createdNotificationId = -1;

        try {
            // Act
            boolean notified = EmailService.sendPasswordResetNotification(customer, generatedPw, "/badmintonshop.vn");

            // Assert
            assertTrue(notified, "Phải gửi thông báo bảo mật gắn với tài khoản thành công");
            List<ThongBao> recent = tbDAO.getRecentNotifications(customer.getMaNguoiDung(), 5);
            assertFalse(recent.isEmpty(), "Phải có bản ghi thông báo mới cho tài khoản");

            ThongBao latest = recent.get(0);
            createdNotificationId = latest.getMaThongBao();
            assertEquals("SECURITY", latest.getLoaiThongBao(), "Loại thông báo phải là SECURITY");
            assertEquals("/badmintonshop.vn/change-password", latest.getLienKet(),
                    "Liên kết thông báo phải trỏ đúng tới contextPath + /change-password");
            assertTrue(latest.getNoiDung().contains(generatedPw),
                    "Nội dung thông báo phải chứa mật khẩu mới vừa cấp");
        } finally {
            if (createdNotificationId > 0) {
                tbDAO.deleteNotification(createdNotificationId, customer.getMaNguoiDung());
            }
        }
    }

    @Test
    @DisplayName("3. admin/products: AdminProductServlet & ProductDAO lọc chính xác 100% theo Danh mục (V1 & V2)")
    void testAdminProductCategoryFilterAccuracy() throws Exception {
        // Arrange
        ProductDAO productDAO = new ProductDAO();
        CategoryDAO categoryDAO = new CategoryDAO();
        List<DanhMuc> categories = categoryDAO.getAllCategories();
        assertFalse(categories.isEmpty(), "Phải có danh sách danh mục sản phẩm");

        int sumByCategory = 0;
        for (DanhMuc cat : categories) {
            // Act
            int countCat = productDAO.countSearchProductsAdmin(null, cat.getMaDanhMuc(), null);
            List<SanPham> pageItems = productDAO.searchProductsAdmin(null, cat.getMaDanhMuc(), null, 1, 50);

            // Assert
            assertEquals(countCat, pageItems.size(),
                    "Số sản phẩm lấy được phải khớp hoàn toàn với countSearchProductsAdmin cho danh mục #" + cat.getMaDanhMuc());
            for (SanPham sp : pageItems) {
                assertEquals(cat.getMaDanhMuc(), sp.getMaDanhMuc(),
                        "Mọi sản phẩm sau khi lọc phải thuộc đúng MaDanhMuc = " + cat.getMaDanhMuc());
            }
            sumByCategory += countCat;
        }

        int totalAll = productDAO.countSearchProductsAdmin(null, 0, null);
        assertEquals(totalAll, sumByCategory, "Tổng sản phẩm lọc theo từng danh mục phải bằng 100% tổng kho");

        // Verify Servlet + JSP V1 & V2 wiring
        String servlet = Files.readString(Paths.get("src/main/java/com/javaweb/servlet/AdminProductServlet.java"), StandardCharsets.UTF_8);
        String prodV1 = Files.readString(Paths.get("src/main/webapp/views/admin/manage_product_v1.jsp"), StandardCharsets.UTF_8);
        String prodV2 = Files.readString(Paths.get("src/main/webapp/views/admin/manage_product_v2.jsp"), StandardCharsets.UTF_8);

        assertTrue(servlet.contains("request.getParameter(\"categoryId\")"),
                "AdminProductServlet phải đọc tham số categoryId từ form lọc");
        assertTrue(prodV1.contains("name=\"categoryId\"") && prodV1.contains("Loại sản phẩm (Danh mục):"),
                "manage_product_v1.jsp phải có bộ lọc Loại sản phẩm (Danh mục)");
        assertTrue(prodV2.contains("name=\"categoryId\"") && prodV2.contains("searchCatId == c.maDanhMuc"),
                "manage_product_v2.jsp phải giữ đúng trạng thái selected theo searchCatId");
    }
}
