package com.javaweb.test.selenium;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.MethodOrderer;
import org.junit.jupiter.api.Order;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.TestMethodOrder;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import org.openqa.selenium.support.ui.ExpectedConditions;

import java.time.LocalDate;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Bộ kiểm thử tự động giao diện Web (UI Automation) cho website BadmintonShop.
 * Áp dụng chuẩn Page Object Model (BaseTest, TestData, LoginPage, RegisterPage, AdminProductPage),
 * kết hợp JUnit 5 (@Test, @ParameterizedTest, @Order, assertAll) và Selenium WebDriver 4.
 */
@TestMethodOrder(MethodOrderer.OrderAnnotation.class)
@DisplayName("Y4 Selenium POM Automation - Đăng ký, Đăng nhập & CRUD Sản phẩm BadmintonShop")
public class BadmintonShopSeleniumTest extends BaseTest {

    private void loginAsAdmin() {
        LoginPage loginPage = new LoginPage(driver, wait, this::safeClick);
        loginPage.open().login(TestData.ADMIN_EMAIL, TestData.ADMIN_PASS);
        wait.until(ExpectedConditions.urlContains("/admin"));
    }

    // =========================================================================
    // NHÓM 1: KIỂM THỬ GIAO DIỆN ĐĂNG KÝ (/register) - 4 TEST CASES
    // =========================================================================

    @Test
    @Order(1)
    @DisplayName("TC_SEL_REG_01: Đăng ký với mật khẩu < 8 ký tự - Hiển thị cảnh báo lỗi")
    void testRegisterInvalidShortPassword_ShouldShowError() {
        RegisterPage registerPage = new RegisterPage(driver, wait, this::safeClick).open();
        registerPage.fillBasicInfo("Nguyễn Văn Kiểm Thử", "0905123456", "selenium.shortpwd@badminton.vn", "2000-05-15");
        registerPage.fillPasswords("Pass123", "Pass123");
        registerPage.submit();

        assertTrue(registerPage.isDangerAlertDisplayed(),
                "Phải hiển thị thông báo lỗi khi mật khẩu ngắn hơn 8 ký tự");
    }

    @Test
    @Order(2)
    @DisplayName("TC_SEL_REG_02: Đăng ký tài khoản hợp lệ với Dropdown địa chỉ 3 cấp tại Đà Nẵng")
    void testRegisterValidCustomer_ShouldSucceed() {
        RegisterPage registerPage = new RegisterPage(driver, wait, this::safeClick).open();
        String uniqueEmail = "selenium_" + System.currentTimeMillis() + "@badminton.vn";
        String uniquePhone = "098" + String.valueOf(System.currentTimeMillis()).substring(6);

        registerPage.fillBasicInfo("Nguyễn Tiến Đạt Test", uniquePhone, uniqueEmail, "2002-08-20");
        registerPage.fillPasswords("DatNguyen@2026", "DatNguyen@2026");
        registerPage.selectDefaultDaNangAddress();
        registerPage.submit();

        wait.until(ExpectedConditions.urlContains("register=success"));
        assertTrue(driver.getCurrentUrl().contains("register=success"),
                "Đăng ký thành công phải điều hướng kèm trạng thái register=success");
    }

    @Test
    @Order(3)
    @DisplayName("TC_SEL_REG_03: Đăng ký trùng Email đã tồn tại (admin@badminton.com) - Bị từ chối")
    void testRegisterDuplicateEmail_ShouldShowErrorAlert() {
        RegisterPage registerPage = new RegisterPage(driver, wait, this::safeClick).open();
        String uniquePhone = "097" + String.valueOf(System.currentTimeMillis()).substring(6);

        registerPage.fillBasicInfo("Người Dùng Trùng Email", uniquePhone, TestData.ADMIN_EMAIL, "2000-01-10");
        registerPage.fillPasswords("DatNguyen@2026", "DatNguyen@2026");
        registerPage.selectDefaultDaNangAddress();
        registerPage.submit();

        assertAll(
                () -> assertTrue(registerPage.isDangerAlertDisplayed(),
                        "Phải hiển thị hộp thông báo lỗi khi email đã tồn tại"),
                () -> assertTrue(driver.getCurrentUrl().contains("/register"),
                        "Phải giữ nguyên tại trang /register")
        );
    }

    @Test
    @Order(4)
    @DisplayName("TC_SEL_REG_04: Đăng ký chưa đủ 18 tuổi & xác nhận mật khẩu lệch - Bị chặn")
    void testRegisterUnder18AndPasswordMismatch_ShouldBeRejected() {
        RegisterPage registerPage = new RegisterPage(driver, wait, this::safeClick).open();
        String uniqueEmail = "under18_" + System.currentTimeMillis() + "@badminton.vn";
        String uniquePhone = "096" + String.valueOf(System.currentTimeMillis()).substring(6);

        registerPage.fillBasicInfo("Học Sinh Chưa Đủ Tuổi", uniquePhone, uniqueEmail, "2012-05-15");
        registerPage.fillPasswords("DatNguyen@2026", "Mismatch@999");
        registerPage.selectDefaultDaNangAddress();
        registerPage.submit();

        String ageText = registerPage.getAgeBadgeText();
        String pwFeedback = registerPage.getConfirmPasswordFeedbackText();
        assertAll(
                () -> assertTrue(ageText.contains("Chưa đủ 18 tuổi") || ageText.contains("18 tuổi"),
                        "Phải hiển thị cảnh báo chặn đăng ký dưới 18 tuổi, thực tế: " + ageText),
                () -> assertTrue(registerPage.isConfirmPasswordFeedbackDisplayed() && pwFeedback.contains("không trùng khớp"),
                        "Phải hiển thị cảnh báo mật khẩu xác nhận không khớp, thực tế: " + pwFeedback),
                () -> assertTrue(driver.getCurrentUrl().contains("/register"),
                        "URL phải giữ nguyên tại /register")
        );
    }

    @Test
    @Order(5)
    @DisplayName("TC_SEL_REG_05: Tải trang Đăng ký & kiểm tra hiển thị đầy đủ các trường form")
    void testRegisterPageControlsVisibility_ShouldDisplayAllInputs() {
        RegisterPage registerPage = new RegisterPage(driver, wait, this::safeClick).open();
        assertAll(
                () -> assertTrue(driver.getCurrentUrl().contains("/register"), "URL phải trỏ đúng tới /register"),
                () -> assertTrue(registerPage.areMainControlsDisplayed(), "Tất cả trường nhập liệu và nút Đăng ký phải hiển thị")
        );
    }

    @Test
    @Order(6)
    @DisplayName("TC_SEL_REG_06: Đăng ký khi đúng tròn 18 tuổi (Biên BVA hợp lệ) - Thành công")
    void testRegisterExact18YearsOld_ShouldSucceed() {
        RegisterPage registerPage = new RegisterPage(driver, wait, this::safeClick).open();
        String exact18Dob = LocalDate.now().minusYears(18).toString();
        String uniqueEmail = "exact18_" + System.currentTimeMillis() + "@badminton.vn";
        String uniquePhone = "095" + String.valueOf(System.currentTimeMillis()).substring(6);

        registerPage.fillBasicInfo("Nguyễn Đủ 18 Tuổi", uniquePhone, uniqueEmail, exact18Dob);
        registerPage.fillPasswords("DatNguyen@2026", "DatNguyen@2026");
        String ageText = registerPage.getAgeBadgeText();
        registerPage.selectDefaultDaNangAddress();
        registerPage.submit();

        wait.until(ExpectedConditions.urlContains("register=success"));
        assertAll(
                () -> assertTrue(ageText.contains("18+") || ageText.contains("hợp lệ"),
                        "Nhãn tuổi phải hiển thị hợp lệ khi vừa tròn 18 tuổi, thực tế: " + ageText),
                () -> assertTrue(driver.getCurrentUrl().contains("register=success"),
                        "Người dùng tròn 18 tuổi phải đăng ký thành công")
        );
    }

    // =========================================================================
    // NHÓM 2: KIỂM THỬ GIAO DIỆN ĐĂNG NHẬP (/login) - MỞ RỘNG THEO POM
    // =========================================================================

    @Test
    @Order(5)
    @DisplayName("TC_SEL_LOG_01: Đăng nhập sai mật khẩu - Hiển thị thông báo lỗi")
    void testLoginWrongPassword_ShouldDisplayAlertDanger() {
        LoginPage loginPage = new LoginPage(driver, wait, this::safeClick).open();
        loginPage.login(TestData.ADMIN_EMAIL, "WrongPass@999");

        assertAll(
                () -> assertTrue(loginPage.isErrorAlertDisplayed(), "Hộp thông báo lỗi phải hiển thị"),
                () -> assertTrue(driver.getCurrentUrl().contains("/login"), "URL phải giữ nguyên tại /login")
        );
    }

    @Test
    @Order(6)
    @DisplayName("TC_SEL_LOG_02: Đăng nhập Admin hợp lệ kèm checkbox Ghi nhớ")
    void testLoginAdminSuccess_ShouldRedirectToAdminDashboard() {
        LoginPage loginPage = new LoginPage(driver, wait, this::safeClick).open();
        loginPage.loginWithRememberMe(TestData.ADMIN_EMAIL, TestData.ADMIN_PASS);

        wait.until(ExpectedConditions.urlContains("/admin"));
        assertTrue(driver.getCurrentUrl().contains("/admin"),
                "Admin đăng nhập thành công phải vào trang /admin");
    }

    @Test
    @Order(7)
    @DisplayName("TC_SEL_LOG_03: Đăng nhập Customer hợp lệ - Điều hướng về trang chủ, không vào /admin")
    void testLoginCustomerSuccess_ShouldRedirectToClientHome() {
        LoginPage loginPage = new LoginPage(driver, wait, this::safeClick).open();
        loginPage.login(TestData.CUSTOMER_EMAIL, TestData.CUSTOMER_PASS);

        wait.until(ExpectedConditions.not(ExpectedConditions.urlContains("/login")));
        assertAll(
                () -> assertFalse(driver.getCurrentUrl().contains("/login"),
                        "Customer đăng nhập thành công phải rời khỏi /login"),
                () -> assertFalse(driver.getCurrentUrl().contains("/admin"),
                        "Customer không được điều hướng vào trang /admin")
        );
    }

    @Test
    @Order(8)
    @DisplayName("TC_SEL_LOG_04: Bỏ trống Email & Mật khẩu - Kích hoạt HTML5 Validation")
    void testLoginEmptyCredentials_ShouldTriggerHtml5Validation() {
        LoginPage loginPage = new LoginPage(driver, wait, this::safeClick).open();
        loginPage.submitEmptyForm();

        String validationMsg = loginPage.getEmailValidationMessage();
        assertAll(
                () -> assertFalse(loginPage.isEmailHtml5Valid(), "Trường email rỗng không được hợp lệ"),
                () -> assertNotNull(validationMsg, "Trường email required phải sinh thông báo validationMessage"),
                () -> assertFalse(validationMsg.isBlank(), "Thông báo kiểm tra rỗng HTML5 không được để trống"),
                () -> assertTrue(driver.getCurrentUrl().contains("/login"), "URL phải giữ nguyên tại /login")
        );
    }

    @Test
    @Order(9)
    @DisplayName("TC_SEL_LOG_05: Kiểm tra tải trang Login, tiêu đề và hiển thị Email/Password/Submit")
    void testLoginPageLoadAndElementsVisibility_ShouldDisplayAllControls() {
        LoginPage loginPage = new LoginPage(driver, wait, this::safeClick).open();

        assertAll(
                () -> assertTrue(driver.getCurrentUrl().contains("/login"), "URL phải trỏ đúng tới /login"),
                () -> assertFalse(loginPage.getPageTitle().isBlank(), "Tiêu đề trang đăng nhập không được rỗng"),
                () -> assertTrue(loginPage.isEmailFieldDisplayed(), "Ô nhập Email phải hiển thị"),
                () -> assertTrue(loginPage.isPasswordFieldDisplayed(), "Ô nhập Mật khẩu phải hiển thị"),
                () -> assertTrue(loginPage.isSubmitButtonDisplayed(), "Nút Submit đăng nhập phải hiển thị")
        );
    }

    @ParameterizedTest(name = "TC_SEL_LOG_06: Kiểm tra đăng nhập thất bại với dữ liệu [{0}]")
    @CsvSource({
            "khongtontai@badminton.com, admin123",
            "admin@badminton.com, ADMIN123",
            "'  admin@badminton.com  ', wrongpass"
    })
    @Order(10)
    @DisplayName("TC_SEL_LOG_06: Đăng nhập tham số hóa (Email không tồn tại / Hoa thường / Khoảng trắng)")
    void testLoginInvalidVariants_ShouldFailGracefully(String email, String password) {
        LoginPage loginPage = new LoginPage(driver, wait, this::safeClick).open();
        loginPage.login(email, password);

        assertAll(
                () -> assertTrue(loginPage.isErrorAlertDisplayed(),
                        "Phải hiển thị thông báo lỗi đăng nhập với dữ liệu: " + email),
                () -> assertTrue(driver.getCurrentUrl().contains("/login"),
                        "Phải giữ nguyên tại trang /login")
        );
    }

    @Test
    @Order(11)
    @DisplayName("TC_SEL_LOG_07: Nhấn Submit nhiều lần khi sai mật khẩu - Hệ thống ổn định tại /login")
    void testLoginMultipleSubmits_ShouldRemainStable() {
        LoginPage loginPage = new LoginPage(driver, wait, this::safeClick).open();
        loginPage.login(TestData.ADMIN_EMAIL, "WrongPass@1");
        assertTrue(loginPage.isErrorAlertDisplayed(), "Lần 1 sai mật khẩu phải hiện thông báo lỗi");

        loginPage.login(TestData.ADMIN_EMAIL, "WrongPass@2");
        assertAll(
                () -> assertTrue(loginPage.isErrorAlertDisplayed(), "Lần 2 sai mật khẩu vẫn phải hiện thông báo lỗi"),
                () -> assertTrue(driver.getCurrentUrl().contains("/login"), "Không bị crash hoặc chuyển trang sai")
        );
    }

    @Test
    @Order(12)
    @DisplayName("TC_SEL_LOG_08: Đăng xuất & kiểm tra truy cập lại /admin/products bị chặn về /login")
    void testLogoutAndAccessProtectedAdminPage_ShouldRedirectToLogin() {
        LoginPage loginPage = new LoginPage(driver, wait, this::safeClick).open();
        loginPage.login(TestData.ADMIN_EMAIL, TestData.ADMIN_PASS);
        wait.until(ExpectedConditions.urlContains("/admin"));

        loginPage.logout();
        driver.get(TestData.ADMIN_PRODUCTS_URL);
        wait.until(ExpectedConditions.urlContains("/login"));

        assertTrue(driver.getCurrentUrl().contains("/login"),
                "Sau khi đăng xuất, truy cập lại trang quản trị /admin/products phải bị điều hướng về /login");
    }

    @Test
    @Order(19)
    @DisplayName("TC_SEL_LOG_09: Bỏ trống riêng ô Email dù đã nhập Password - Bị HTML5 Validation chặn")
    void testLoginMissingEmailOnly_ShouldBeBlocked() {
        LoginPage loginPage = new LoginPage(driver, wait, this::safeClick).open();
        loginPage.login("", TestData.ADMIN_PASS);

        assertAll(
                () -> assertFalse(loginPage.isEmailHtml5Valid(), "Trường Email bỏ trống phải không hợp lệ"),
                () -> assertTrue(driver.getCurrentUrl().contains("/login"), "URL phải giữ nguyên tại /login")
        );
    }

    @Test
    @Order(20)
    @DisplayName("TC_SEL_LOG_10: Bỏ trống riêng ô Password dù đã nhập Email - Bị HTML5 Validation chặn")
    void testLoginMissingPasswordOnly_ShouldBeBlocked() {
        LoginPage loginPage = new LoginPage(driver, wait, this::safeClick).open();
        loginPage.login(TestData.ADMIN_EMAIL, "");

        assertAll(
                () -> assertFalse(loginPage.isPasswordHtml5Valid(), "Trường Password bỏ trống phải không hợp lệ"),
                () -> assertTrue(driver.getCurrentUrl().contains("/login"), "URL phải giữ nguyên tại /login")
        );
    }

    // =========================================================================
    // NHÓM 3: KIỂM THỬ CRUD SẢN PHẨM ADMIN (/admin/products) - 6 TEST CASES
    // =========================================================================

    @Test
    @Order(13)
    @DisplayName("TC_SEL_CRUD_01: Create - Thêm mới sản phẩm vợt cầu lông trên trang Admin")
    void testAdminCreateProduct_ShouldPersistAndAppearInList() {
        loginAsAdmin();
        AdminProductPage productPage = new AdminProductPage(driver, wait, this::safeClick);
        productPage.createProduct(TestData.CREATED_PRODUCT_NAME, TestData.INITIAL_PRICE, TestData.INITIAL_STOCK);

        productPage.openSearchResults(TestData.SEARCH_KEYWORD);
        assertTrue(driver.getPageSource().contains(TestData.CREATED_PRODUCT_NAME),
                "Sản phẩm mới tạo phải hiển thị trong danh sách");
    }

    @Test
    @Order(14)
    @DisplayName("TC_SEL_CRUD_02: Read - Tìm kiếm và xác nhận hiển thị sản phẩm vừa tạo")
    void testAdminReadAndSearchProduct_ShouldFindCreatedItem() {
        loginAsAdmin();
        AdminProductPage productPage = new AdminProductPage(driver, wait, this::safeClick);
        productPage.openSearchResults(TestData.SEARCH_KEYWORD);

        assertTrue(productPage.isProductVisibleInTable(TestData.CREATED_PRODUCT_NAME),
                "Sản phẩm tìm kiếm phải hiển thị rõ ràng trên bảng quản trị");
    }

    @Test
    @Order(15)
    @DisplayName("TC_SEL_CRUD_03: Update - Cập nhật giá bán và số lượng tồn kho sản phẩm")
    void testAdminUpdateProduct_ShouldReflectNewPriceAndStock() {
        loginAsAdmin();
        AdminProductPage productPage = new AdminProductPage(driver, wait, this::safeClick);
        productPage.openSearchResults(TestData.SEARCH_KEYWORD);
        productPage.updatePriceAndStock(TestData.CREATED_PRODUCT_NAME, TestData.UPDATED_PRICE, TestData.UPDATED_STOCK);

        productPage.openSearchResults(TestData.SEARCH_KEYWORD);
        assertTrue(driver.getPageSource().contains("4,590,000") || driver.getPageSource().contains("4.590.000"),
                "Giá cập nhật mới phải hiển thị sau khi lưu");
    }

    @Test
    @Order(16)
    @DisplayName("TC_SEL_CRUD_04: Delete - Ngừng bán (Soft Delete) sản phẩm theo BR-PROD-04")
    void testAdminSoftDeleteProduct_ShouldSwitchToInactive() {
        loginAsAdmin();
        AdminProductPage productPage = new AdminProductPage(driver, wait, this::safeClick);
        productPage.openSearchResults(TestData.SEARCH_KEYWORD);
        productPage.softDeleteProduct(TestData.CREATED_PRODUCT_NAME);

        productPage.openSearchResults(TestData.SEARCH_KEYWORD);
        assertTrue(productPage.isStatusBadgeDisplayed(TestData.CREATED_PRODUCT_NAME, "Ngừng Bán"),
                "Trạng thái sản phẩm phải chuyển sang 'Ngừng Bán' sau khi xóa mềm");
    }

    @Test
    @Order(17)
    @DisplayName("TC_SEL_CRUD_05: Restore - Mở bán lại sản phẩm (State Transition Inactive -> Active)")
    void testAdminRestoreProduct_ShouldSwitchBackToActive() {
        loginAsAdmin();
        AdminProductPage productPage = new AdminProductPage(driver, wait, this::safeClick);
        productPage.openSearchResults(TestData.SEARCH_KEYWORD);
        productPage.restoreProduct(TestData.CREATED_PRODUCT_NAME);

        productPage.openSearchResults(TestData.SEARCH_KEYWORD);
        assertTrue(productPage.isStatusBadgeDisplayed(TestData.CREATED_PRODUCT_NAME, "Đang Bán"),
                "Trạng thái sản phẩm phải chuyển lại sang 'Đang Bán' sau khi khôi phục");
    }

    @Test
    @Order(18)
    @DisplayName("TC_SEL_CRUD_06: Negative Create - Bỏ trống tên sản phẩm & nhập giá âm bị form chặn lưu")
    void testAdminCreateInvalidProduct_ShouldFailClientValidation() {
        loginAsAdmin();
        AdminProductPage productPage = new AdminProductPage(driver, wait, this::safeClick);
        boolean isFormValid = productPage.submitInvalidEmptyNameAndNegativePrice(TestData.INVALID_NEGATIVE_PRICE);

        assertAll(
                () -> assertFalse(isFormValid, "Form sản phẩm thiếu tên và giá âm phải không hợp lệ"),
                () -> assertTrue(driver.getCurrentUrl().contains("action=add"),
                        "Phải giữ nguyên tại form thêm mới sản phẩm")
        );
    }
}
