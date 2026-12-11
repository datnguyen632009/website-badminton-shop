package com.javaweb.test.selenium;

import org.openqa.selenium.*;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.Select;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.time.Duration;
import java.util.function.Consumer;

/**
 * Page Object Model cho trang Quản lý Sản phẩm Admin (/admin/products).
 * Đóng gói các thao tác Create, Read/Search, Update, Soft Delete, Restore và Validation.
 */
public class AdminProductPage {

    private static final By PRODUCT_FORM = By.id("productForm");
    private static final By CATEGORY_SELECT = By.id("maDanhMuc");
    private static final By NAME_INPUT = By.id("tenSanPham");
    private static final By PRICE_INPUT = By.id("gia");
    private static final By STOCK_INPUT = By.id("soLuongTon");
    private static final By BRAND_INPUT = By.id("thuongHieu");
    private static final By TYPE_INPUT = By.id("loaiVot");
    private static final By STIFFNESS_INPUT = By.id("doCung");
    private static final By STATUS_SELECT = By.id("trangThai");
    private static final By DESC_INPUT = By.id("moTa");
    private static final By SAVE_BTN = By.cssSelector("button[type='submit'].btn-success");
    private static final By CONFIRM_MODAL_BTN = By.cssSelector("#globalConfirmSubmitBtn, .swal2-confirm");

    private final WebDriver driver;
    private final WebDriverWait wait;
    private final Consumer<WebElement> safeClicker;

    public AdminProductPage(WebDriver driver, WebDriverWait wait, Consumer<WebElement> safeClicker) {
        this.driver = driver;
        this.wait = wait;
        this.safeClicker = safeClicker;
    }

    public void openAddForm() {
        driver.get(TestData.ADMIN_PRODUCTS_URL + "?action=add");
        if (driver.getCurrentUrl().contains("/login")) {
            new LoginPage(driver, wait, safeClicker).login(TestData.ADMIN_EMAIL, TestData.ADMIN_PASS);
            wait.until(ExpectedConditions.urlContains("/admin"));
            driver.get(TestData.ADMIN_PRODUCTS_URL + "?action=add");
        }
        wait.until(ExpectedConditions.visibilityOfElementLocated(NAME_INPUT));
    }

    public void openSearchResults(String keyword) {
        driver.get(TestData.ADMIN_PRODUCTS_URL + "?name=" + keyword);
    }

    /** Tạo mới một sản phẩm vợt cầu lông trên giao diện Admin */
    public void createProduct(String name, String price, String stock) {
        openAddForm();
        Select categorySelect = new Select(wait.until(ExpectedConditions.elementToBeClickable(CATEGORY_SELECT)));
        wait.until(d -> categorySelect.getOptions().size() > 1);
        categorySelect.selectByIndex(1);

        driver.findElement(NAME_INPUT).sendKeys(name);
        driver.findElement(PRICE_INPUT).sendKeys(price);
        driver.findElement(STOCK_INPUT).sendKeys(stock);
        driver.findElement(BRAND_INPUT).sendKeys("Yonex");
        driver.findElement(TYPE_INPUT).sendKeys("Tấn công");
        driver.findElement(STIFFNESS_INPUT).sendKeys("Siêu cứng");

        Select statusSelect = new Select(driver.findElement(STATUS_SELECT));
        statusSelect.selectByValue("Active");
        driver.findElement(DESC_INPUT).sendKeys("Sản phẩm kiểm thử tự động Selenium WebDriver 4 (POM).");

        safeClicker.accept(wait.until(ExpectedConditions.elementToBeClickable(SAVE_BTN)));
        wait.until(ExpectedConditions.urlContains("/admin/products"));
    }

    public boolean isProductVisibleInTable(String productName) {
        WebElement title = wait.until(ExpectedConditions.visibilityOfElementLocated(
                By.xpath("//div[contains(@title, '" + productName + "') or contains(text(), '" + productName + "')]")
        ));
        return title.isDisplayed();
    }

    /** Mở trang sửa sản phẩm theo tên và cập nhật giá + tồn kho */
    public void updatePriceAndStock(String productName, String newPrice, String newStock) {
        WebElement editLink = wait.until(ExpectedConditions.elementToBeClickable(
                By.xpath("//tr[contains(., '" + productName + "')]//a[contains(@href, 'action=edit')]")
        ));
        safeClicker.accept(editLink);

        WebElement priceEl = wait.until(ExpectedConditions.visibilityOfElementLocated(PRICE_INPUT));
        priceEl.clear();
        priceEl.sendKeys(newPrice);

        WebElement stockEl = driver.findElement(STOCK_INPUT);
        stockEl.clear();
        stockEl.sendKeys(newStock);

        safeClicker.accept(wait.until(ExpectedConditions.elementToBeClickable(SAVE_BTN)));
        wait.until(ExpectedConditions.urlContains("/admin/products"));
    }

    /** Thực hiện xóa mềm (Ngừng bán) sản phẩm */
    public void softDeleteProduct(String productName) {
        WebElement deleteBtn = wait.until(ExpectedConditions.elementToBeClickable(
                By.xpath("//tr[contains(., '" + productName + "')]//button[@title='Ngừng bán']")
        ));
        safeClicker.accept(deleteBtn);
        confirmActionDialog();
        wait.until(ExpectedConditions.stalenessOf(deleteBtn));
    }

    /** Khôi phục mở bán lại sản phẩm */
    public void restoreProduct(String productName) {
        WebElement restoreBtn = wait.until(ExpectedConditions.elementToBeClickable(
                By.xpath("//tr[contains(., '" + productName + "')]//button[@title='Mở bán lại']")
        ));
        safeClicker.accept(restoreBtn);
        confirmActionDialog();
        wait.until(ExpectedConditions.stalenessOf(restoreBtn));
    }

    public boolean isStatusBadgeDisplayed(String productName, String badgeText) {
        WebElement badge = wait.until(ExpectedConditions.visibilityOfElementLocated(
                By.xpath("//tr[contains(., '" + productName + "')]//span[contains(text(), '" + badgeText + "')]")
        ));
        return badge.isDisplayed();
    }

    /** Thử lưu form với tên rỗng và giá âm để kiểm chứng HTML5 validation */
    public boolean submitInvalidEmptyNameAndNegativePrice(String negativePrice) {
        openAddForm();
        WebElement form = wait.until(ExpectedConditions.visibilityOfElementLocated(PRODUCT_FORM));
        driver.findElement(NAME_INPUT).clear();

        WebElement priceEl = driver.findElement(PRICE_INPUT);
        priceEl.clear();
        priceEl.sendKeys(negativePrice);

        safeClicker.accept(wait.until(ExpectedConditions.elementToBeClickable(SAVE_BTN)));
        Boolean valid = (Boolean) ((JavascriptExecutor) driver).executeScript("return arguments[0].checkValidity();", form);
        return Boolean.TRUE.equals(valid);
    }

    private void confirmActionDialog() {
        try {
            WebElement confirmBtn = new WebDriverWait(driver, Duration.ofSeconds(5))
                    .until(ExpectedConditions.elementToBeClickable(CONFIRM_MODAL_BTN));
            safeClicker.accept(confirmBtn);
        } catch (TimeoutException ignored) {
        }
        try {
            driver.switchTo().alert().accept();
        } catch (NoAlertPresentException ignored) {
        }
    }
}

