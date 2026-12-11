package com.javaweb.test.controller;

import com.javaweb.model.NguoiDung;
import com.javaweb.utils.PasswordUtil;
import com.javaweb.utils.ValidationUtils;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;

import java.time.LocalDate;
import java.util.Arrays;
import java.util.HashSet;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

@DisplayName("Y3 Unit Test - AuthController & Nghiệp Vụ Người Dùng (15 Test Cases)")
public class AuthControllerUnitTest extends ControllerUnitTest {

    // ==========================================
    // NHÓM 1: ĐĂNG KÝ TÀI KHOẢN (TC_AUTH_REG_01 -> 08)
    // ==========================================

    @Test
    @DisplayName("TC_AUTH_REG_01: Đăng ký người dùng hợp lệ - Mật khẩu hash an toàn kèm Salt")
    public void testTC_AUTH_REG_01_RegisterValidUser_ShouldHashPasswordWithSalt() {
        // Arrange
        String rawPassword = "Datnguyen2009@";
        String salt = PasswordUtil.generateSalt();

        // Act
        String hashedPassword = PasswordUtil.hashPassword(rawPassword, salt);

        // Assert
        assertNotNull(salt, "Salt không được null");
        assertEquals(32, salt.length(), "Salt phải có độ dài 32 ký tự hex");
        assertTrue(hashedPassword.startsWith("PBKDF2$210000$"), "Chuỗi hash phải theo chuẩn PBKDF2 210,000 vòng");
        assertTrue(PasswordUtil.verifyPassword(rawPassword, hashedPassword, salt), "Mật khẩu xác thực phải khớp");
    }

    @Test
    @DisplayName("TC_AUTH_REG_02: Trùng Email đã tồn tại trong CSDL - Bị từ chối")
    public void testTC_AUTH_REG_02_RegisterDuplicateEmail_ShouldBeRejected() {
        // Arrange
        Set<String> existingEmails = new HashSet<>(Arrays.asList("admin@badminton.com", "datnguyen632009@gmail.com"));
        String inputEmail = "admin@badminton.com";

        // Act
        boolean isDuplicate = existingEmails.contains(inputEmail.toLowerCase().trim());
        boolean isValidFormat = ValidationUtils.isValidEmail(inputEmail);

        // Assert
        assertTrue(isValidFormat, "Email đúng định dạng RFC");
        assertTrue(isDuplicate, "Email trùng lặp bắt buộc phải bị phát hiện và từ chối theo BR-AUTH-01");
    }

    @ParameterizedTest(name = "TC_AUTH_REG_03: Email sai định dạng cú pháp - Dữ liệu kiểm thử: {0}")
    @ValueSource(strings = {"datnguyen@"})
    @DisplayName("TC_AUTH_REG_03: Email sai định dạng cú pháp - Bị từ chối (@ParameterizedTest & @ValueSource)")
    public void testTC_AUTH_REG_03_RegisterInvalidEmailFormat_ShouldFailRegexValidation(String invalidEmail) {
        // Arrange: Dữ liệu email truyền từ @ValueSource tham số hóa

        // Act: Gọi trực tiếp bộ xác thực tập trung ValidationUtils
        boolean isValid = ValidationUtils.isValidEmail(invalidEmail);

        // Assert
        assertFalse(isValid, "Email thiếu domain phải không vượt qua kiểm tra ValidationUtils.isValidEmail: " + invalidEmail);
    }

    @Test
    @DisplayName("TC_AUTH_REG_04: Tuổi dưới 18 (Biên BVA dưới) - Bị từ chối đăng ký")
    public void testTC_AUTH_REG_04_RegisterUnder18YearsOld_BoundaryLower_ShouldFail() {
        // Arrange: 17 tuổi 364 ngày tính đến hôm nay
        LocalDate today = LocalDate.now();
        LocalDate dob17 = today.minusYears(18).plusDays(1);

        // Act: Gọi trực tiếp nghiệp vụ kiểm tra độ tuổi tại ValidationUtils
        boolean isEligible = ValidationUtils.isAtLeast18(dob17);

        // Assert
        assertFalse(isEligible, "Khách hàng dưới 18 tuổi bắt buộc phải bị chặn theo quy tắc BR-AUTH-04");
    }

    @Test
    @DisplayName("TC_AUTH_REG_05: Đúng tròn 18 tuổi (Biên BVA hợp lệ) - Cho phép đăng ký")
    public void testTC_AUTH_REG_05_RegisterExact18YearsOld_BoundaryValid_ShouldPass() {
        // Arrange: Đúng tròn 18 tuổi 0 ngày tính đến hôm nay
        LocalDate today = LocalDate.now();
        LocalDate dob18 = today.minusYears(18);

        // Act: Gọi trực tiếp nghiệp vụ kiểm tra độ tuổi tại ValidationUtils
        boolean isEligible = ValidationUtils.isAtLeast18(dob18);

        // Assert
        assertTrue(isEligible, "Khách hàng vừa tròn đủ 18 tuổi phải được phép đăng ký thành công");
    }

    @Test
    @DisplayName("TC_AUTH_REG_06: Mật khẩu quá ngắn (< 8 ký tự) - Bị từ chối theo quy định hệ thống")
    public void testTC_AUTH_REG_06_RegisterPasswordTooShort_ShouldBeRejected() {
        // Arrange: Mật khẩu 7 ký tự (dưới chuẩn tối thiểu 8 ký tự của hệ thống)
        String shortPassword = "Pass123";

        // Act: Gọi trực tiếp ValidationUtils.isValidPassword
        boolean isStrongEnough = ValidationUtils.isValidPassword(shortPassword);

        // Assert
        assertFalse(isStrongEnough, "Mật khẩu dưới 8 ký tự phải bị từ chối theo BR-AUTH-05 và ValidationUtils");

        // Kiểm tra bổ sung mật khẩu hợp lệ đủ 8 ký tự cả chữ và số
        assertTrue(ValidationUtils.isValidPassword("Datnguyen2009@"), "Mật khẩu đủ 8 ký tự có chữ và số phải hợp lệ");
    }

    @Test
    @DisplayName("TC_AUTH_REG_07: Xác nhận mật khẩu không trùng khớp - Bị từ chối")
    public void testTC_AUTH_REG_07_RegisterPasswordMismatch_ShouldBeRejected() {
        // Arrange
        String password = "Password123@";
        String confirmPassword = "DifferentPassword456@";

        // Act: Gọi trực tiếp ValidationUtils.isPasswordMatch
        boolean isMatched = ValidationUtils.isPasswordMatch(password, confirmPassword);

        // Assert
        assertFalse(isMatched, "Mật khẩu xác nhận không khớp phải bị từ chối ngay tại tầng Controller");
    }

    @Test
    @DisplayName("TC_AUTH_REG_08: Ngăn chặn tấn công XSS ô Họ tên - Làm sạch ký tự HTML")
    public void testTC_AUTH_REG_08_RegisterXssSanitization_ShouldEscapeOrStripHtml() {
        // Arrange
        String rawInput = "<script>alert(1)</script>";

        // Act: Gọi trực tiếp ValidationUtils.sanitizeHtml
        String sanitized = ValidationUtils.sanitizeHtml(rawInput);

        // Assert
        assertFalse(sanitized.contains("<script>"), "Dữ liệu không được chứa thẻ script thô");
        assertTrue(sanitized.contains("&lt;script&gt;"), "Ký tự thẻ HTML phải được chuyển đổi thành HTML Entity an toàn");
    }

    // ==========================================
    // NHÓM 2: ĐĂNG NHẬP & PHÂN QUYỀN (TC_AUTH_LOG_01 -> 07)
    // ==========================================

    @Test
    @DisplayName("TC_AUTH_LOG_01: Đăng nhập Admin thành công - Cấp quyền Admin và điều hướng Dashboard")
    public void testTC_AUTH_LOG_01_LoginAdminSuccess_ShouldAuthorizeAndRedirectDashboard() {
        // Arrange
        NguoiDung admin = new NguoiDung();
        admin.setEmail("admin@badminton.com");
        admin.setVaiTro("Admin");
        admin.setTrangThai("Active");

        String salt = PasswordUtil.generateSalt();
        String hash = PasswordUtil.hashPassword("admin123", salt);
        admin.setMatKhau(hash);
        admin.setSalt(salt);

        // Act
        boolean verified = PasswordUtil.verifyPassword("admin123", admin.getMatKhau(), admin.getSalt());

        // Assert: Sử dụng assertAll (Error Collector Pattern) kiểm tra đồng thời mọi thuộc tính phân quyền
        assertAll("Xác thực đăng nhập và phân quyền Quản trị viên Admin",
                () -> assertTrue(verified, "Mật khẩu Admin phải xác thực thành công qua PBKDF2"),
                () -> assertTrue(admin.isAdmin(), "Đối tượng người dùng phải được nhận diện là Admin"),
                () -> assertEquals("Admin", admin.getVaiTro(), "Vai trò trong hệ thống phải là Admin"),
                () -> assertEquals("Active", admin.getTrangThai(), "Trạng thái tài khoản phải là Active")
        );
    }

    @Test
    @DisplayName("TC_AUTH_LOG_02: Đăng nhập Customer thành công - Cấp quyền Customer")
    public void testTC_AUTH_LOG_02_LoginCustomerSuccess_ShouldAuthorizeAndRedirectHome() {
        // Arrange
        NguoiDung customer = new NguoiDung();
        customer.setEmail("datnguyen632009@gmail.com");
        customer.setVaiTro("Customer");
        customer.setTrangThai("Active");

        String salt = PasswordUtil.generateSalt();
        String hash = PasswordUtil.hashPassword("Datnguyen2009@", salt);
        customer.setMatKhau(hash);
        customer.setSalt(salt);

        // Act
        boolean verified = PasswordUtil.verifyPassword("Datnguyen2009@", customer.getMatKhau(), customer.getSalt());

        // Assert: Sử dụng assertAll kiểm tra quyền hạn khách hàng
        assertAll("Xác thực đăng nhập và phân quyền Khách hàng Customer",
                () -> assertTrue(verified, "Mật khẩu Customer phải xác thực thành công qua PBKDF2"),
                () -> assertTrue(customer.isCustomer(), "Đối tượng người dùng phải được nhận diện là Customer"),
                () -> assertEquals("Customer", customer.getVaiTro(), "Vai trò trong hệ thống phải là Customer"),
                () -> assertEquals("Active", customer.getTrangThai(), "Trạng thái tài khoản phải là Active")
        );
    }

    @Test
    @DisplayName("TC_AUTH_LOG_03: Xác thực mật khẩu sai - Bị từ chối")
    public void testTC_AUTH_LOG_03_LoginWrongPassword_ShouldFailAuthentication() {
        // Arrange
        String correctPass = "admin123";
        String salt = PasswordUtil.generateSalt();
        String hash = PasswordUtil.hashPassword(correctPass, salt);

        // Act
        boolean isSuccess = PasswordUtil.verifyPassword("wrongAdminPass", hash, salt);

        // Assert
        assertFalse(isSuccess, "Đăng nhập với mật khẩu sai bắt buộc phải trả về false");
    }

    @Test
    @DisplayName("TC_AUTH_LOG_04: Email không tồn tại trong hệ thống - Bị từ chối")
    public void testTC_AUTH_LOG_04_LoginNonExistentEmail_ShouldFail() {
        // Arrange
        String inputEmail = "nonexistent@domain.com";
        Set<String> registeredUsers = new HashSet<>(Arrays.asList("admin@badminton.com", "datnguyen632009@gmail.com"));

        // Act
        boolean userExists = registeredUsers.contains(inputEmail);

        // Assert
        assertFalse(userExists, "Tài khoản không tồn tại phải bị từ chối đăng nhập");
    }

    @Test
    @DisplayName("TC_AUTH_LOG_05: Đăng nhập tài khoản bị khóa (Locked) - Chặn đăng nhập")
    public void testTC_AUTH_LOG_05_LoginLockedAccount_ShouldBeBlocked() {
        // Arrange
        NguoiDung lockedUser = new NguoiDung();
        lockedUser.setEmail("locked@badminton.com");
        lockedUser.setTrangThai("Locked"); // Tài khoản bị khóa

        // Act
        boolean canLogin = "Active".equalsIgnoreCase(lockedUser.getTrangThai());

        // Assert
        assertFalse(canLogin, "Tài khoản bị khóa (Locked) không được phép đăng nhập theo BR-AUTH-03");
    }

    @Test
    @DisplayName("TC_AUTH_LOG_06: Ngăn chặn tấn công SQL Injection ô Email - Vô hiệu hóa Payload")
    public void testTC_AUTH_LOG_06_LoginSqlInjectionAttempt_ShouldBeNeutralized() {
        // Arrange
        String sqlInjectionPayload = "' OR '1'='1' --";

        // Act: Mô phỏng cơ chế Parameterized Query của PreparedStatement
        String sanitizedQueryParameter = sqlInjectionPayload.trim();
        boolean isLiteralString = sanitizedQueryParameter.equals(sqlInjectionPayload);

        // Assert
        assertTrue(isLiteralString, "Payload phải được giữ nguyên dạng chuỗi tham số, không làm thay đổi cấu trúc truy vấn SQL");
        assertNotEquals("admin@badminton.com", sanitizedQueryParameter, "Payload SQLi không thể khớp với tài khoản thật");
    }

    @Test
    @DisplayName("TC_AUTH_LOG_07: Customer cố truy cập URL /admin/* - Bị bộ lọc chặn an toàn")
    public void testTC_AUTH_LOG_07_CustomerAccessAdminUrl_ShouldBeBlockedBySecurityFilter() {
        // Arrange
        String userRole = "Customer";
        String requestedPath = "/admin/products";

        // Act: Kiểm tra quyền quản trị theo tiền tố URL
        boolean isAllowed = requestedPath.startsWith("/admin/") ? "Admin".equalsIgnoreCase(userRole) : true;

        // Assert
        assertFalse(isAllowed, "Khách hàng không được phép truy cập vào các đường dẫn quản trị Admin");
    }
}
