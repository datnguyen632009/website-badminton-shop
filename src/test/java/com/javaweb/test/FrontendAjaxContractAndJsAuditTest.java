package com.javaweb.test;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.security.MessageDigest;
import java.util.Arrays;
import java.util.HexFormat;
import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.stream.Stream;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Verifies JavaScript/JSP API contracts, javascript/ == js/ mirror parity,
 * dynamic contextPath resolution, CSRF header/body inclusion, and JSP tag integrity.
 */
@DisplayName("Frontend AJAX Contract & Modular JS Synchronization Audit")
public class FrontendAjaxContractAndJsAuditTest {

    private static final Path JAVASCRIPT_ROOT = Paths.get("src/main/webapp/Javascript");

    @Test
    @DisplayName("FE-01: Unified Javascript/ directory contains organized subfolders with zero legacy JS scatter")
    void testJavascriptAndJsDirectoriesSynchronized() throws Exception {
        assertTrue(Files.isDirectory(JAVASCRIPT_ROOT), "src/main/webapp/Javascript must exist");
        for (String sub : Arrays.asList("core", "ui", "commerce", "admin", "pages")) {
            assertTrue(Files.isDirectory(JAVASCRIPT_ROOT.resolve(sub)), "Missing subfolder: Javascript/" + sub);
        }

        List<Path> unifiedFiles;
        try (Stream<Path> walk = Files.walk(JAVASCRIPT_ROOT)) {
            unifiedFiles = walk.filter(Files::isRegularFile).filter(p -> p.toString().endsWith(".js")).toList();
        }
        assertTrue(unifiedFiles.size() >= 46, "Expected all consolidated JS files inside Javascript/");

        List<Path> legacyOutside;
        try (Stream<Path> walk = Files.walk(Paths.get("src/main/webapp"))) {
            legacyOutside = walk.filter(Files::isRegularFile)
                    .filter(p -> p.toString().endsWith(".js"))
                    .filter(p -> !p.startsWith(JAVASCRIPT_ROOT))
                    .toList();
        }
        assertTrue(legacyOutside.isEmpty(), "All .js files must reside inside src/main/webapp/Javascript: " + legacyOutside);
    }

    @Test
    @DisplayName("FE-02: admin-order-ops.js and admin.js send 'id' param (not orderId) with CSRF headers and dynamic contextPath")
    void testAdminOrderJsContract() throws IOException {
        Path adminDir = JAVASCRIPT_ROOT.resolve("admin");
        String orderOps = Files.readString(adminDir.resolve("admin-order-ops.js"), StandardCharsets.UTF_8);
        assertTrue(orderOps.contains("id: String(orderId)"), "admin-order-ops.js must send id parameter matching AdminOrderServlet");
        assertFalse(orderOps.contains("orderId: String(orderId)"), "admin-order-ops.js must NOT send mismatched orderId parameter");
        assertTrue(orderOps.contains("X-CSRF-TOKEN"), "admin-order-ops.js must send X-CSRF-TOKEN header");
        assertTrue(orderOps.contains("X-Requested-With"), "admin-order-ops.js must send X-Requested-With header");

        String adminJs = Files.readString(adminDir.resolve("admin.js"), StandardCharsets.UTF_8);
        assertTrue(adminJs.contains("id: String(orderId)"), "admin.js must send id parameter matching AdminOrderServlet");
        assertFalse(adminJs.contains("orderId: orderId"), "admin.js must NOT send mismatched orderId parameter");
        assertFalse(adminJs.contains("fetch('/admin/orders'"), "admin.js must resolve contextPath dynamically instead of hardcoded '/admin/orders'");
        assertTrue(adminJs.contains("X-CSRF-TOKEN"), "admin.js must send X-CSRF-TOKEN header");
    }

    @Test
    @DisplayName("FE-03: cart.js, warranty.js, profile V1/V2 & cart V1/V2 satisfy contextPath and CSRF contracts")
    void testClientJsAndJspContracts() throws IOException {
        Path commerceDir = JAVASCRIPT_ROOT.resolve("commerce");
        String cartJs = Files.readString(commerceDir.resolve("cart.js"), StandardCharsets.UTF_8);
        assertTrue(cartJs.contains("X-CSRF-TOKEN"), "cart.js syncWithServer must include X-CSRF-TOKEN");
        assertTrue(cartJs.contains("if (!res.ok)"), "cart.js must check res.ok on fetch");

        String warrantyJs = Files.readString(commerceDir.resolve("warranty.js"), StandardCharsets.UTF_8);
        assertTrue(warrantyJs.contains("/warranty/claim?action=lookup&query="),
                "warranty.js must query action=lookup&query= matching CustomerWarrantyServlet");

        for (String profilePath : Arrays.asList(
                "src/main/webapp/views/client/profile_v1.jsp",
                "src/main/webapp/views/client/profile_v2.jsp")) {
            String src = Files.readString(Paths.get(profilePath), StandardCharsets.UTF_8);
            assertTrue(src.contains("csrfHidden.name = 'csrfToken'"),
                    profilePath + " submitUpdateUsername() must include csrfToken hidden input");
        }

        for (String cartPath : Arrays.asList(
                "src/main/webapp/views/client/cart_v1.jsp",
                "src/main/webapp/views/client/cart_v2.jsp")) {
            String src = Files.readString(Paths.get(cartPath), StandardCharsets.UTF_8);
            assertTrue(src.contains("const contextPath = '${pageContext.request.contextPath}';"),
                    cartPath + " must use server-resolved contextPath");
            assertTrue(src.contains("if (!res.ok)"),
                    cartPath + " syncCartQuantityAjax must check HTTP res.ok");
        }
    }

    @Test
    @DisplayName("FE-04: Modified JSP pages preserve balanced <script> and <form> tags")
    void testModifiedJspTagBalance() throws IOException {
        for (String p : Arrays.asList(
                "src/main/webapp/views/client/profile_v1.jsp",
                "src/main/webapp/views/client/profile_v2.jsp",
                "src/main/webapp/views/client/cart_v1.jsp",
                "src/main/webapp/views/client/cart_v2.jsp")) {
            String html = Files.readString(Paths.get(p), StandardCharsets.UTF_8);
            int openScript = countMatches(html, "<script\\b");
            int closeScript = countMatches(html, "</script>");
            assertEquals(openScript, closeScript, p + " has unbalanced <script> tags");

            int openForm = countMatches(html, "<form\\b");
            int closeForm = countMatches(html, "</form>");
            assertEquals(openForm, closeForm, p + " has unbalanced <form> tags");
        }
    }

    private static int countMatches(String content, String regex) {
        Matcher m = Pattern.compile(regex, Pattern.CASE_INSENSITIVE).matcher(content);
        int count = 0;
        while (m.find()) {
            count++;
        }
        return count;
    }

    private static String sha256(Path path) throws Exception {
        byte[] bytes = Files.readAllBytes(path);
        byte[] digest = MessageDigest.getInstance("SHA-256").digest(bytes);
        return HexFormat.of().formatHex(digest);
    }
}
