package com.javaweb.test.controller;

import org.junit.jupiter.api.extension.ExtensionContext;
import org.junit.jupiter.api.extension.RegisterExtension;
import org.junit.jupiter.api.extension.TestWatcher;

import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Lớp nền dùng chung cho 3 bộ Unit Test Controller (Y3):
 * AuthControllerUnitTest, ProductControllerUnitTest và OrderControllerUnitTest.
 * Tự động hiển thị đầy đủ Mã TC - Kịch bản - Loại - Kỹ thuật trên Console khi thực thi.
 */
public abstract class ControllerUnitTest {

    private static final Pattern TC_ID_PATTERN = Pattern.compile("(TC_[A-Z0-9_]+)");

    private static final Map<String, String[]> TEST_METADATA = Map.ofEntries(
            Map.entry("TC_AUTH_REG_01", new String[]{"Positive", "EP"}),
            Map.entry("TC_AUTH_REG_02", new String[]{"Negative", "EP"}),
            Map.entry("TC_AUTH_REG_03", new String[]{"Negative", "EP (Format Regex)"}),
            Map.entry("TC_AUTH_REG_04", new String[]{"Negative", "BVA (Biên dưới)"}),
            Map.entry("TC_AUTH_REG_05", new String[]{"Positive", "BVA (Biên hợp lệ)"}),
            Map.entry("TC_AUTH_REG_06", new String[]{"Negative", "BVA"}),
            Map.entry("TC_AUTH_REG_07", new String[]{"Negative", "EP"}),
            Map.entry("TC_AUTH_REG_08", new String[]{"Security", "Error Guessing"}),
            Map.entry("TC_AUTH_LOG_01", new String[]{"Positive", "EP"}),
            Map.entry("TC_AUTH_LOG_02", new String[]{"Positive", "EP"}),
            Map.entry("TC_AUTH_LOG_03", new String[]{"Negative", "EP"}),
            Map.entry("TC_AUTH_LOG_04", new String[]{"Negative", "EP"}),
            Map.entry("TC_AUTH_LOG_05", new String[]{"Negative", "State Transition"}),
            Map.entry("TC_AUTH_LOG_06", new String[]{"Security", "Error Guessing"}),
            Map.entry("TC_AUTH_LOG_07", new String[]{"Security", "Authorization"}),
            Map.entry("TC_PROD_01", new String[]{"Positive", "EP"}),
            Map.entry("TC_PROD_02", new String[]{"Positive", "EP"}),
            Map.entry("TC_PROD_03", new String[]{"Positive", "EP"}),
            Map.entry("TC_PROD_04", new String[]{"Negative", "BVA (Biên dưới)"}),
            Map.entry("TC_PROD_05", new String[]{"Negative", "BVA (Giá trị âm)"}),
            Map.entry("TC_PROD_06", new String[]{"Negative", "BVA"}),
            Map.entry("TC_PROD_07", new String[]{"Positive", "EP"}),
            Map.entry("TC_PROD_08", new String[]{"Integrity", "State Transition"}),
            Map.entry("TC_ORDER_01", new String[]{"Positive", "EP"}),
            Map.entry("TC_ORDER_02", new String[]{"Negative", "BVA (Vượt biên)"}),
            Map.entry("TC_ORDER_03", new String[]{"Positive", "BVA"}),
            Map.entry("TC_ORDER_04", new String[]{"Positive", "Decision Table"}),
            Map.entry("TC_ORDER_05", new String[]{"Negative", "Decision Table"}),
            Map.entry("TC_ORDER_06", new String[]{"Negative", "BVA (Đa bộ CSV)"}),
            Map.entry("TC_ORDER_07", new String[]{"Positive", "EP / Atomic"}),
            Map.entry("TC_ORDER_08", new String[]{"Negative", "EP"}),
            Map.entry("TC_ORDER_09", new String[]{"Negative", "EP"})
    );

    @RegisterExtension
    static final TestWatcher CONTROLLER_RESULT_LOGGER = new TestWatcher() {
        @Override
        public void testSuccessful(ExtensionContext context) {
            System.out.println(formatLine("PASS", context, null));
        }

        @Override
        public void testFailed(ExtensionContext context, Throwable cause) {
            System.out.println(formatLine("FAIL", context, cause));
        }
    };

    private static String formatLine(String status, ExtensionContext context, Throwable cause) {
        String displayName = context.getDisplayName();
        String methodName = context.getTestMethod().map(m -> m.getName()).orElse("");
        String tcId = extractTestCaseId(displayName, methodName);
        String scenario = extractScenario(displayName, tcId);
        String[] meta = TEST_METADATA.getOrDefault(tcId, new String[]{"Functional", "JUnit 5"});
        String line = String.format("[%s] Mã TC: %s | Kịch bản: %s | Loại: %s | Kỹ thuật: %s",
                status, tcId, scenario, meta[0], meta[1]);
        return cause == null ? line : line + " -> Lỗi: " + cause.getMessage();
    }

    private static String extractTestCaseId(String displayName, String methodName) {
        Matcher m1 = TC_ID_PATTERN.matcher(displayName);
        if (m1.find()) {
            return m1.group(1);
        }
        Matcher m2 = TC_ID_PATTERN.matcher(methodName);
        return m2.find() ? m2.group(1) : methodName;
    }

    private static String extractScenario(String displayName, String tcId) {
        int colonIdx = displayName.indexOf(':');
        if (colonIdx >= 0 && colonIdx + 1 < displayName.length()) {
            return displayName.substring(colonIdx + 1).trim();
        }
        return displayName.replace(tcId, "").trim();
    }
}
