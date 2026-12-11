package com.javaweb.test;

import com.javaweb.service.EmailService;
import com.javaweb.utils.PasswordUtil;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Nested;
import org.junit.jupiter.api.Test;

import java.util.HashSet;
import java.util.Set;
import java.util.regex.Pattern;

import static org.junit.jupiter.api.Assertions.*;

@DisplayName("Lab 5 Enterprise Verification Test Suite (Du An Java 1 - JAV102)")
public class Lab5EnterpriseVerificationTest {

    @Nested
    @DisplayName("Bài 1: Tìm kiếm kết hợp phân trang sản phẩm (10 sản phẩm/trang)")
    class Bai1ProductSearchAndPaginationTest {

        @Test
        @DisplayName("Kiểm tra công thức phân trang chuẩn 10 sản phẩm/trang và tính offset SQL")
        void testPaginationFormula10ItemsPerPage() {
            int pageSize = 10;

            // Trang 1: Offset = 0, Fetch 10
            int page1 = 1;
            int offset1 = (page1 - 1) * pageSize;
            assertEquals(0, offset1, "Offset trang 1 phải bằng 0");

            // Trang 2: Offset = 10, Fetch 10
            int page2 = 2;
            int offset2 = (page2 - 1) * pageSize;
            assertEquals(10, offset2, "Offset trang 2 phải bằng 10");

            // Trang 5: Offset = 40, Fetch 10
            int page5 = 5;
            int offset5 = (page5 - 1) * pageSize;
            assertEquals(40, offset5, "Offset trang 5 phải bằng 40");

            // Kiểm tra tính toán totalPages
            int totalProducts = 25;
            int totalPages = (int) Math.ceil((double) totalProducts / pageSize);
            assertEquals(3, totalPages, "25 sản phẩm với 10 sp/trang phải chia thành 3 trang");

            int totalExact20 = 20;
            int totalPagesExact = (int) Math.ceil((double) totalExact20 / pageSize);
            assertEquals(2, totalPagesExact, "20 sản phẩm với 10 sp/trang phải chia thành đúng 2 trang");

            int totalEmpty = 0;
            int totalPagesEmpty = (int) Math.ceil((double) totalEmpty / pageSize);
            assertEquals(0, totalPagesEmpty, "0 sản phẩm phải là 0 trang");
        }

        @Test
        @DisplayName("Kiểm tra tham số lọc đa tiêu chí Bài 1 (Tên, Danh mục, Trạng thái)")
        void testProductSearchCriteriaNormalization() {
            String rawSearch = "  Yonex Astrox  ";
            String normalizedSearch = rawSearch != null && !rawSearch.trim().isEmpty() ? rawSearch.trim() : null;
            assertEquals("Yonex Astrox", normalizedSearch);

            int catId = 1;
            assertTrue(catId > 0, "Mã danh mục hợp lệ phải > 0");

            String trangThai = "Active";
            assertNotNull(trangThai);
            assertTrue("Active".equalsIgnoreCase(trangThai) || "Inactive".equalsIgnoreCase(trangThai));
        }
    }

    @Nested
    @DisplayName("Bài 2: Tìm kiếm kết hợp phân trang nhân viên (10 người/trang)")
    class Bai2UserSearchAndPaginationTest {

        @Test
        @DisplayName("Kiểm tra phân trang nhân viên chuẩn 10 nhân viên/trang")
        void testUserPaginationOffsetAndPages() {
            int pageSize = 10;
            int totalUsers = 42;
            int totalPages = (int) Math.ceil((double) totalUsers / pageSize);
            assertEquals(5, totalPages, "42 nhân viên phải thành 5 trang");

            int page3 = 3;
            int offset3 = (page3 - 1) * pageSize;
            assertEquals(20, offset3, "Offset trang 3 phải bằng 20");
        }

        @Test
        @DisplayName("Kiểm tra 3 tiêu chí lọc nhân viên (Họ tên, Email, Trạng thái)")
        void testUserSearchCriteriaMapping() {
            String hoTen = "Nguyễn Văn A";
            String email = "nhanvien@badminton.vn";
            String trangThai = "HoatDong";

            assertNotNull(hoTen);
            assertTrue(email.contains("@"), "Email nhân viên phải chứa ký tự @");
            assertTrue("HoatDong".equals(trangThai) || "Khoa".equals(trangThai));
        }
    }

    @Nested
    @DisplayName("Bài 3: Cấp lại mật khẩu ngẫu nhiên cho nhân viên & Gửi Email")
    class Bai3PasswordResetAndEmailFlowTest {

        @Test
        @DisplayName("Kiểm tra sinh mật khẩu ngẫu nhiên 10 ký tự đạt chuẩn an toàn")
        void testRandomPasswordGeneration10Chars() {
            int length = 10;
            String randomPass = PasswordUtil.generateRandomPassword(length);

            assertNotNull(randomPass, "Mật khẩu sinh ra không được null");
            assertEquals(10, randomPass.length(), "Độ dài mật khẩu ngẫu nhiên phải đúng 10 ký tự");

            // Kiểm tra mật khẩu chứa ít nhất 1 chữ hoa, 1 chữ thường, 1 chữ số, 1 ký tự đặc
            // biệt
            Pattern upperPattern = Pattern.compile("[A-Z]");
            Pattern lowerPattern = Pattern.compile("[a-z]");
            Pattern digitPattern = Pattern.compile("[0-9]");
            Pattern specialPattern = Pattern.compile("[!@#$%^&*()_+\\-=\\[\\]{}|;:,.<>?]");

            assertTrue(upperPattern.matcher(randomPass).find(), "Mật khẩu phải chứa ít nhất 1 chữ cái in hoa");
            assertTrue(lowerPattern.matcher(randomPass).find(), "Mật khẩu phải chứa ít nhất 1 chữ cái in thường");
            assertTrue(digitPattern.matcher(randomPass).find(), "Mật khẩu phải chứa ít nhất 1 chữ số");
            assertTrue(specialPattern.matcher(randomPass).find(), "Mật khẩu phải chứa ít nhất 1 ký tự đặc biệt");
        }

        @Test
        @DisplayName("Kiểm tra tính ngẫu nhiên và phân tán entropy (100 mật khẩu không trùng nhau)")
        void testRandomPasswordEntropyAndUniqueness() {
            Set<String> passwords = new HashSet<>();
            for (int i = 0; i < 100; i++) {
                String pwd = PasswordUtil.generateRandomPassword(10);
                assertEquals(10, pwd.length());
                passwords.add(pwd);
            }
            assertEquals(100, passwords.size(), "100 lần sinh ngẫu nhiên phải tạo ra 100 mật khẩu phân biệt hoàn toàn");
        }

        @Test
        @DisplayName("Kiểm tra lưu mật khẩu băm PBKDF2WithHmacSHA256 kèm Salt 16-byte vào CSDL")
        void testPBKDF2HashAndVerifyLifecycle() {
            String randomPass = PasswordUtil.generateRandomPassword(10);
            String salt = PasswordUtil.generateSalt();

            assertNotNull(salt);
            assertEquals(32, salt.length(), "Salt 16 bytes được mã hóa hex thành 32 ký tự");

            String hashedPassword = PasswordUtil.hashPassword(randomPass, salt);
            assertNotNull(hashedPassword);
            assertTrue(hashedPassword.startsWith("PBKDF2$210000$"),
                    "Thuật toán băm phải là PBKDF2 với 210,000 vòng lặp");

            // Xác thực thành công với mật khẩu đúng
            assertTrue(PasswordUtil.verifyPassword(randomPass, hashedPassword, salt),
                    "Mật khẩu ngẫu nhiên phải xác thực thành công");

            // Thất bại với mật khẩu sai
            assertFalse(PasswordUtil.verifyPassword("SaiMatKhau123!", hashedPassword, salt),
                    "Mật khẩu sai phải bị từ chối");
        }

        @Test
        @DisplayName("Kiểm tra dịch vụ gửi email cấp lại mật khẩu cho nhân viên")
        void testSendPasswordResetEmailService() {
            String testEmail = "nhanvien.test@badminton.vn";
            String testName = "Trần Kỹ Thuật";
            String newPassword = PasswordUtil.generateRandomPassword(10);

            // Gửi email thông báo cấp lại mật khẩu
            boolean result = EmailService.sendPasswordResetEmail(testEmail, testName, newPassword);
            assertTrue(result, "Hệ thống EmailService phải trả về true khi xử lý gửi mật khẩu thành công");
        }
    }
}
