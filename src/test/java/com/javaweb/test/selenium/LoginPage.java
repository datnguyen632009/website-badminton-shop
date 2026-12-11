package com.javaweb.test.selenium;

import org.openqa.selenium.By;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.util.function.Consumer;

/**
 * Page Object Model cho trang Đăng nhập (/login) của BadmintonShop.
 * Đóng gói toàn bộ Locator và thao tác giao diện trên màn hình Login.
 */
public class LoginPage {

    private static final By EMAIL_INPUT = By.id("email");
    private static final By PASSWORD_INPUT = By.id("password");
    private static final By REMEMBER_CHECKBOX = By.id("rememberMe");
    private static final By SUBMIT_BTN = By.cssSelector("#submitBtn, #submitLoginBtn");
    private static final By ERROR_ALERT = By.cssSelector(".alert.alert-danger");

    private final WebDriver driver;
    private final WebDriverWait wait;
    private final Consumer<WebElement> safeClicker;

    public LoginPage(WebDriver driver, WebDriverWait wait, Consumer<WebElement> safeClicker) {
        this.driver = driver;
        this.wait = wait;
        this.safeClicker = safeClicker;
    }

    /** Mở trang đăng nhập /login */
    public LoginPage open() {
        driver.get(TestData.LOGIN_URL);
        wait.until(ExpectedConditions.visibilityOfElementLocated(EMAIL_INPUT));
        return this;
    }

    public String getPageTitle() {
        return driver.getTitle();
    }

    public boolean isEmailFieldDisplayed() {
        return driver.findElement(EMAIL_INPUT).isDisplayed();
    }

    public boolean isPasswordFieldDisplayed() {
        return driver.findElement(PASSWORD_INPUT).isDisplayed();
    }

    public boolean isSubmitButtonDisplayed() {
        return driver.findElement(SUBMIT_BTN).isDisplayed();
    }

    /** Nhập email và mật khẩu rồi nhấn nút Đăng nhập */
    public void login(String email, String password) {
        WebElement emailEl = wait.until(ExpectedConditions.visibilityOfElementLocated(EMAIL_INPUT));
        emailEl.clear();
        if (email != null) {
            emailEl.sendKeys(email);
        }
        WebElement passEl = driver.findElement(PASSWORD_INPUT);
        passEl.clear();
        if (password != null) {
            passEl.sendKeys(password);
        }
        clickSubmit();
    }

    /** Đăng nhập kèm tick chọn checkbox Ghi nhớ đăng nhập */
    public void loginWithRememberMe(String email, String password) {
        WebElement emailEl = wait.until(ExpectedConditions.visibilityOfElementLocated(EMAIL_INPUT));
        emailEl.clear();
        emailEl.sendKeys(email);
        driver.findElement(PASSWORD_INPUT).sendKeys(password);

        WebElement rememberBox = driver.findElement(REMEMBER_CHECKBOX);
        if (!rememberBox.isSelected()) {
            safeClicker.accept(rememberBox);
        }
        clickSubmit();
    }

    public boolean isRememberMeSelected() {
        return driver.findElement(REMEMBER_CHECKBOX).isSelected();
    }

    public void clickSubmit() {
        WebElement submitBtn = wait.until(ExpectedConditions.elementToBeClickable(SUBMIT_BTN));
        safeClicker.accept(submitBtn);
    }

    /** Nhấn nút Đăng nhập khi cả hai ô đều rỗng để kích hoạt HTML5 validation */
    public void submitEmptyForm() {
        WebElement emailEl = wait.until(ExpectedConditions.visibilityOfElementLocated(EMAIL_INPUT));
        emailEl.clear();
        driver.findElement(PASSWORD_INPUT).clear();
        clickSubmit();
    }

    public boolean isEmailHtml5Valid() {
        WebElement emailEl = driver.findElement(EMAIL_INPUT);
        Boolean valid = (Boolean) ((JavascriptExecutor) driver).executeScript("return arguments[0].checkValidity();", emailEl);
        return Boolean.TRUE.equals(valid);
    }

    public boolean isPasswordHtml5Valid() {
        WebElement passEl = driver.findElement(PASSWORD_INPUT);
        Boolean valid = (Boolean) ((JavascriptExecutor) driver).executeScript("return arguments[0].checkValidity();", passEl);
        return Boolean.TRUE.equals(valid);
    }

    public String getEmailValidationMessage() {
        return driver.findElement(EMAIL_INPUT).getAttribute("validationMessage");
    }

    public boolean isErrorAlertDisplayed() {
        WebElement alert = wait.until(ExpectedConditions.visibilityOfElementLocated(ERROR_ALERT));
        return alert.isDisplayed();
    }

    public String getErrorAlertText() {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(ERROR_ALERT)).getText();
    }

    /** Thực hiện đăng xuất qua endpoint /logout */
    public void logout() {
        driver.get(TestData.LOGOUT_URL);
        wait.until(ExpectedConditions.or(
                ExpectedConditions.urlContains("/login"),
                ExpectedConditions.not(ExpectedConditions.urlContains("/admin"))
        ));
    }
}

