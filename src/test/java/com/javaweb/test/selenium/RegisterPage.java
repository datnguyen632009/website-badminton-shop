package com.javaweb.test.selenium;

import org.openqa.selenium.By;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.Select;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.util.function.Consumer;

/**
 * Page Object Model cho trang Đăng ký (/register) của BadmintonShop.
 * Đóng gói Locator các trường thông tin cá nhân, mật khẩu, ngày sinh và địa chỉ 3 cấp.
 */
public class RegisterPage {

    private static final By FULL_NAME_INPUT = By.name("fullName");
    private static final By PHONE_INPUT = By.name("phone");
    private static final By EMAIL_INPUT = By.name("email");
    private static final By DOB_INPUT = By.id("dobInput");
    private static final By PASSWORD_INPUT = By.id("password");
    private static final By CONFIRM_PASSWORD_INPUT = By.id("confirmPassword");
    private static final By PROVINCE_SELECT = By.id("provinceSelect");
    private static final By DISTRICT_SELECT = By.id("districtSelect");
    private static final By WARD_SELECT = By.id("wardSelect");
    private static final By STREET_INPUT = By.id("streetInput");
    private static final By SUBMIT_BTN = By.id("submitBtn");
    private static final By ERROR_ALERT = By.cssSelector(".alert.alert-danger");
    private static final By AGE_BADGE_TEXT = By.id("calculatedAgeText");
    private static final By PASSWORD_FEEDBACK = By.id("confirmPasswordFeedback");

    private final WebDriver driver;
    private final WebDriverWait wait;
    private final Consumer<WebElement> safeClicker;

    public RegisterPage(WebDriver driver, WebDriverWait wait, Consumer<WebElement> safeClicker) {
        this.driver = driver;
        this.wait = wait;
        this.safeClicker = safeClicker;
    }

    /** Mở trang đăng ký /register */
    public RegisterPage open() {
        driver.get(TestData.REGISTER_URL);
        wait.until(ExpectedConditions.visibilityOfElementLocated(FULL_NAME_INPUT));
        return this;
    }

    /** Điền thông tin cơ bản: Họ tên, SĐT, Email, Ngày sinh */
    public void fillBasicInfo(String fullName, String phone, String email, String dobIso) {
        wait.until(ExpectedConditions.visibilityOfElementLocated(FULL_NAME_INPUT)).sendKeys(fullName);
        driver.findElement(PHONE_INPUT).sendKeys(phone);
        driver.findElement(EMAIL_INPUT).sendKeys(email);

        WebElement dobEl = driver.findElement(DOB_INPUT);
        ((JavascriptExecutor) driver).executeScript(
                "arguments[0].value=arguments[1]; arguments[0].dispatchEvent(new Event('input')); arguments[0].dispatchEvent(new Event('change'));",
                dobEl, dobIso);
    }

    /** Điền mật khẩu và xác nhận mật khẩu */
    public void fillPasswords(String password, String confirmPassword) {
        driver.findElement(PASSWORD_INPUT).sendKeys(password);
        driver.findElement(CONFIRM_PASSWORD_INPUT).sendKeys(confirmPassword);
    }

    /** Chọn địa chỉ 3 cấp chuẩn tại TP. Đà Nẵng và nhập số nhà */
    public void selectDefaultDaNangAddress() {
        Select provinceSelect = new Select(wait.until(ExpectedConditions.elementToBeClickable(PROVINCE_SELECT)));
        wait.until(d -> provinceSelect.getOptions().size() > 1);
        selectOptionByKeywordOrFirst(provinceSelect, TestData.REG_PROVINCE);

        WebElement districtEl = driver.findElement(DISTRICT_SELECT);
        Select districtSelect = new Select(districtEl);
        wait.until(d -> districtEl.isEnabled() && districtSelect.getOptions().size() > 1);
        selectOptionByKeywordOrFirst(districtSelect, TestData.REG_DISTRICT);

        WebElement wardEl = driver.findElement(WARD_SELECT);
        Select wardSelect = new Select(wardEl);
        wait.until(d -> wardEl.isEnabled() && wardSelect.getOptions().size() > 1);
        selectOptionByKeywordOrFirst(wardSelect, TestData.REG_WARD, TestData.REG_DISTRICT);

        driver.findElement(STREET_INPUT).sendKeys(TestData.REG_STREET);
    }

    public void submit() {
        WebElement submitBtn = wait.until(ExpectedConditions.elementToBeClickable(SUBMIT_BTN));
        safeClicker.accept(submitBtn);
    }

    public boolean isDangerAlertDisplayed() {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(ERROR_ALERT)).isDisplayed();
    }

    public String getAgeBadgeText() {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(AGE_BADGE_TEXT)).getText();
    }

    public String getConfirmPasswordFeedbackText() {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(PASSWORD_FEEDBACK)).getText();
    }

    public boolean isConfirmPasswordFeedbackDisplayed() {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(PASSWORD_FEEDBACK)).isDisplayed();
    }

    /** Kiểm tra hiển thị đầy đủ các trường nhập liệu chính trên form Đăng ký */
    public boolean areMainControlsDisplayed() {
        return driver.findElement(FULL_NAME_INPUT).isDisplayed()
                && driver.findElement(PHONE_INPUT).isDisplayed()
                && driver.findElement(EMAIL_INPUT).isDisplayed()
                && driver.findElement(DOB_INPUT).isDisplayed()
                && driver.findElement(PASSWORD_INPUT).isDisplayed()
                && driver.findElement(SUBMIT_BTN).isDisplayed();
    }

    private void selectOptionByKeywordOrFirst(Select select, String... keywords) {
        for (String kw : keywords) {
            for (WebElement opt : select.getOptions()) {
                if (opt.getText() != null && opt.getText().toLowerCase().contains(kw.toLowerCase())) {
                    select.selectByVisibleText(opt.getText());
                    return;
                }
            }
        }
        select.selectByIndex(1);
    }
}

