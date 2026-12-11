package com.javaweb.test.selenium;

import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Assumptions;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.extension.AfterTestExecutionCallback;
import org.junit.jupiter.api.extension.ExtensionContext;
import org.junit.jupiter.api.extension.RegisterExtension;
import org.openqa.selenium.*;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.io.File;
import java.io.IOException;
import java.net.HttpURLConnection;
import java.net.URI;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardCopyOption;
import java.time.Duration;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

/**
 * Lớp nền dùng chung cho toàn bộ bài kiểm thử Selenium (BaseTest).
 * Nhiệm vụ:
 * 1. Kiểm tra server Tomcat trước khi chạy (@BeforeAll).
 * 2. Khởi tạo ChromeDriver & WebDriverWait trước mỗi test (@BeforeEach).
 * 3. Tự động chụp ảnh màn hình nếu Test Case bị lỗi (TestWatcher) và đóng trình duyệt (@AfterEach).
 */
public abstract class BaseTest {

    protected static final Duration WAIT_TIMEOUT = Duration.ofSeconds(15);
    private static final Path SCREENSHOT_DIR = Paths.get("target", "selenium-screenshots");

    protected WebDriver driver;
    protected WebDriverWait wait;

    /**
     * Theo dõi kết quả ngay sau khi test kết thúc (trước @AfterEach) để kịp chụp ảnh nếu thất bại.
     */
    @RegisterExtension
    final AfterTestExecutionCallback resultLogger = context -> {
        if (context.getExecutionException().isPresent()) {
            Throwable cause = context.getExecutionException().get();
            String shotPath = captureFailureScreenshot(context.getDisplayName());
            System.out.println("[FAIL] " + context.getDisplayName()
                    + " -> " + cause.getMessage()
                    + (shotPath != null ? " | Ảnh lỗi: " + shotPath : ""));
        } else {
            System.out.println("[PASS] " + context.getDisplayName());
        }
    };

    @BeforeAll
    static void checkServerAvailability() {
        Assumptions.assumeTrue(isServerReachable(TestData.LOGIN_URL),
                "Bỏ qua Selenium UI Test khi Tomcat chưa khởi chạy tại " + TestData.BASE_URL);
    }

    @BeforeEach
    void setUp() {
        // Khởi tạo trình duyệt Google Chrome qua Selenium Manager (Selenium 4)
        ChromeOptions options = new ChromeOptions();
        if (Boolean.parseBoolean(System.getProperty("selenium.headless", "false"))) {
            options.addArguments("--headless=new");
        }
        options.addArguments("--start-maximized", "--disable-notifications");
        driver = new ChromeDriver(options);
        wait = new WebDriverWait(driver, WAIT_TIMEOUT);
    }

    @AfterEach
    void tearDown() {
        // Đảm bảo luôn đóng trình duyệt sau khi chạy xong mỗi Test Case
        if (driver != null) {
            driver.quit();
        }
    }

    /**
     * Click phần tử an toàn: cuộn phần tử vào giữa màn hình trước khi click;
     * nếu bị che khuất bởi header/modal thì tự chuyển sang click bằng JavaScript.
     */
    protected void safeClick(WebElement element) {
        ((JavascriptExecutor) driver).executeScript("arguments[0].scrollIntoView({block: 'center'});", element);
        try {
            element.click();
        } catch (ElementClickInterceptedException ex) {
            ((JavascriptExecutor) driver).executeScript("arguments[0].click();", element);
        }
    }

    private String captureFailureScreenshot(String testName) {
        if (!(driver instanceof TakesScreenshot screenshotDriver)) {
            return null;
        }
        try {
            Files.createDirectories(SCREENSHOT_DIR);
            String safeName = testName.replaceAll("[^a-zA-Z0-9_-]", "_");
            if (safeName.length() > 60) {
                safeName = safeName.substring(0, 60);
            }
            String timestamp = LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyyyMMdd_HHmmss"));
            Path target = SCREENSHOT_DIR.resolve(safeName + "_" + timestamp + ".png");
            File srcFile = screenshotDriver.getScreenshotAs(OutputType.FILE);
            Files.copy(srcFile.toPath(), target, StandardCopyOption.REPLACE_EXISTING);
            return target.toAbsolutePath().toString();
        } catch (IOException | WebDriverException ex) {
            return null;
        }
    }

    private static boolean isServerReachable(String targetUrl) {
        try {
            HttpURLConnection conn = (HttpURLConnection) URI.create(targetUrl).toURL().openConnection();
            conn.setRequestMethod("GET");
            conn.setConnectTimeout(3000);
            conn.setReadTimeout(3000);
            int code = conn.getResponseCode();
            return code >= 200 && code < 500;
        } catch (Exception ex) {
            return false;
        }
    }
}

