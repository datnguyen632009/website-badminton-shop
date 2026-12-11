package com.javaweb.test;

import com.aventstack.extentreports.ExtentReports;
import com.aventstack.extentreports.ExtentTest;
import com.aventstack.extentreports.Status;
import com.aventstack.extentreports.reporter.ExtentSparkReporter;
import com.aventstack.extentreports.reporter.configuration.Theme;
import org.junit.platform.engine.TestExecutionResult;
import org.junit.platform.launcher.TestExecutionListener;
import org.junit.platform.launcher.TestIdentifier;
import org.junit.platform.launcher.TestPlan;

import java.io.File;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

/**
 * JUnit Platform TestExecutionListener tự động xuất Extent Report HTML
 * vào target/extent-report/ExtentReport.html cho mọi lần chạy Maven Surefire (Local & GitHub Actions CI).
 */
public class ExtentReportListener implements TestExecutionListener {

    private ExtentReports extent;
    private final Map<String, ExtentTest> activeTests = new ConcurrentHashMap<>();

    @Override
    public synchronized void testPlanExecutionStarted(TestPlan testPlan) {
        File reportDir = new File("target/extent-report");
        if (!reportDir.exists()) {
            reportDir.mkdirs();
        }

        ExtentSparkReporter spark = new ExtentSparkReporter(new File(reportDir, "ExtentReport.html"));
        spark.config().setTheme(Theme.DARK);
        spark.config().setDocumentTitle("BadmintonShop - SOF309 Automated Test Report");
        spark.config().setReportName("BadmintonShop CI/CD Test Execution Report (JUnit 5 + ExtentReports)");
        spark.config().setEncoding("UTF-8");

        extent = new ExtentReports();
        extent.attachReporter(spark);
        extent.setSystemInfo("Project", "BadmintonShop (SOF309)");
        extent.setSystemInfo("Java Version", System.getProperty("java.version"));
        extent.setSystemInfo("OS", System.getProperty("os.name"));
    }

    @Override
    public void executionStarted(TestIdentifier testIdentifier) {
        if (extent != null && testIdentifier.isTest()) {
            String safeName = escapeHtml(testIdentifier.getDisplayName());
            ExtentTest test = extent.createTest(safeName);
            testIdentifier.getTags().forEach(tag -> test.assignCategory(tag.getName()));
            activeTests.put(testIdentifier.getUniqueId(), test);
        }
    }

    @Override
    public void executionFinished(TestIdentifier testIdentifier, TestExecutionResult result) {
        if (extent == null || !testIdentifier.isTest()) {
            return;
        }
        ExtentTest test = activeTests.remove(testIdentifier.getUniqueId());
        if (test == null) {
            return;
        }
        switch (result.getStatus()) {
            case SUCCESSFUL -> test.log(Status.PASS, "Test passed successfully");
            case ABORTED -> test.log(Status.SKIP, result.getThrowable().map(Throwable::getMessage).orElse("Test aborted"));
            case FAILED -> {
                if (result.getThrowable().isPresent()) {
                    test.fail(result.getThrowable().get());
                } else {
                    test.fail("Test failed without exception details");
                }
            }
        }
    }

    @Override
    public void executionSkipped(TestIdentifier testIdentifier, String reason) {
        if (extent != null && testIdentifier.isTest()) {
            ExtentTest test = extent.createTest(escapeHtml(testIdentifier.getDisplayName()));
            test.skip(reason != null && !reason.isEmpty() ? escapeHtml(reason) : "Skipped");
        }
    }

    private static String escapeHtml(String text) {
        if (text == null) {
            return "";
        }
        return text.replace("&", "&amp;")
                   .replace("<", "&lt;")
                   .replace(">", "&gt;");
    }

    @Override
    public synchronized void testPlanExecutionFinished(TestPlan testPlan) {
        if (extent != null) {
            extent.flush();
        }
        activeTests.clear();
    }
}
