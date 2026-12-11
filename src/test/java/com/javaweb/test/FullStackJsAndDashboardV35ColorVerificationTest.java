package com.javaweb.test;

import com.javaweb.utils.AjaxResponseUtil;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.io.PrintWriter;
import java.io.StringWriter;
import java.lang.reflect.Proxy;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.atomic.AtomicReference;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Automated Verification Suite for:
 * 1. Full-Stack JavaScript Engine activation across all shared layouts, client-side validation,
 *    and Dual-Mode AJAX/JSON Servlet contracts.
 * 2. Admin V1 Dashboard V35 Multi-Color KPI Cards (4 distinct glass palettes) and
 *    5 semantic Order Status tiles without touching Admin V2 Cyber theme.
 */
public class FullStackJsAndDashboardV35ColorVerificationTest {

    @Test
    @DisplayName("FSJS-01: AjaxResponseUtil detects AJAX requests and emits valid standardized JSON envelopes")
    void testAjaxResponseUtilDetectionAndJsonEnvelopes() throws Exception {
        assertFalse(AjaxResponseUtil.isAjaxRequest(null));

        HttpServletRequest xhrReq = createHeaderRequest(Map.of("X-Requested-With", "XMLHttpRequest"));
        HttpServletRequest jsonAcceptReq = createHeaderRequest(Map.of("Accept", "application/json, text/plain, */*"));
        HttpServletRequest standardReq = createHeaderRequest(Map.of("Accept", "text/html"));

        assertTrue(AjaxResponseUtil.isAjaxRequest(xhrReq));
        assertTrue(AjaxResponseUtil.isAjaxRequest(jsonAcceptReq));
        assertFalse(AjaxResponseUtil.isAjaxRequest(standardReq));

        assertEquals("Hello \\\"Badminton\\\"\\nLine2\\\\End",
                AjaxResponseUtil.escapeJson("Hello \"Badminton\"\nLine2\\End"));
        assertEquals("", AjaxResponseUtil.escapeJson(null));

        StringWriter successOut = new StringWriter();
        AtomicInteger successStatus = new AtomicInteger();
        AtomicReference<String> successContentType = new AtomicReference<>();
        HttpServletResponse successResp = createCaptureResponse(successOut, successStatus, successContentType);

        Map<String, Object> data = new LinkedHashMap<>();
        data.put("productId", 42);
        data.put("quantity", 15);
        data.put("active", true);
        AjaxResponseUtil.writeSuccess(successResp, "Cập nhật \"tồn kho\" thành công", data);

        assertEquals(HttpServletResponse.SC_OK, successStatus.get());
        assertEquals("application/json;charset=UTF-8", successContentType.get());
        String successJson = successOut.toString();
        assertTrue(successJson.contains("\"success\":true"));
        assertTrue(successJson.contains("\"message\":\"Cập nhật \\\"tồn kho\\\" thành công\""));
        assertTrue(successJson.contains("\"productId\":42"));
        assertTrue(successJson.contains("\"quantity\":15"));
        assertTrue(successJson.contains("\"active\":true"));

        StringWriter errOut = new StringWriter();
        AtomicInteger errStatus = new AtomicInteger();
        AtomicReference<String> errContentType = new AtomicReference<>();
        HttpServletResponse errResp = createCaptureResponse(errOut, errStatus, errContentType);

        AjaxResponseUtil.writeError(errResp, HttpServletResponse.SC_BAD_REQUEST, "INVALID_INPUT", "Dữ liệu không hợp lệ");

        assertEquals(HttpServletResponse.SC_BAD_REQUEST, errStatus.get());
        assertEquals("application/json;charset=UTF-8", errContentType.get());
        assertEquals("{\"success\":false,\"error\":{\"code\":\"INVALID_INPUT\",\"message\":\"Dữ liệu không hợp lệ\"}}",
                errOut.toString());
    }

    @Test
    @DisplayName("FSJS-02: Shared Full-Stack JS Engine exists with CSRF-aware Fetch API, Validation, Live Filter & Toast")
    void testFullStackJsEngineContract() throws Exception {
        Path enginePath = Paths.get("src/main/webapp/Javascript/core/app-fullstack-engine.js");
        assertTrue(Files.exists(enginePath), "app-fullstack-engine.js must exist");
        String js = Files.readString(enginePath, StandardCharsets.UTF_8);

        assertTrue(js.contains("__BADMINTON_FULLSTACK_ENGINE_LOADED__"), "Must include idempotent double-load guard");
        assertTrue(js.contains("X-Requested-With"), "Must attach X-Requested-With header");
        assertTrue(js.contains("X-CSRF-Token"), "Must attach CSRF header");
        assertTrue(js.contains("AbortController"), "Must enforce fetch timeout via AbortController");
        assertTrue(js.contains("BadmintonValidator"), "Must expose client-side validator");
        assertTrue(js.contains("BadmintonAPI"), "Must expose async Fetch API wrapper");
        assertTrue(js.contains("BadmintonUI"), "Must expose centralized toast/badge UI manager");
        assertTrue(js.contains("global.BadmintonEngine"), "Must publish global BadmintonEngine namespace");
        assertTrue(js.contains("data-live-filter"), "Must support debounced live filtering");
        assertTrue(js.contains("badminton:ajax-success"), "Must emit DOM sync CustomEvent after AJAX success");
    }

    @Test
    @DisplayName("FSJS-03: All 6 shared layouts inject app-fullstack-engine.js with defer covering 100% of rendered views")
    void testAllSharedLayoutsInjectFullStackEngineWithDefer() throws Exception {
        List<String> layouts = List.of(
                "src/main/webapp/views/layout/header_v1.jsp",
                "src/main/webapp/views/layout/header_v2.jsp",
                "src/main/webapp/views/layout/footer_v1.jsp",
                "src/main/webapp/views/layout/footer_v2.jsp",
                "src/main/webapp/views/layout/admin_header_v1.jsp",
                "src/main/webapp/views/layout/admin_header_v2.jsp"
        );
        for (String layout : layouts) {
            Path p = Paths.get(layout);
            assertTrue(Files.exists(p), "Layout must exist: " + layout);
            String content = Files.readString(p, StandardCharsets.UTF_8);
            assertTrue(content.contains("app-fullstack-engine.js"),
                    "Layout must inject app-fullstack-engine.js: " + layout);
            assertTrue(content.contains("app-fullstack-engine.js?v=20261118\" defer"),
                    "Layout must load app-fullstack-engine.js with defer attribute: " + layout);
        }
    }

    @Test
    @DisplayName("FSJS-04: All 8 upgraded CRUD Servlets support Dual-Mode AjaxResponseUtil JSON responses")
    void testUpgradedServletsUseAjaxResponseUtil() throws Exception {
        List<String> servlets = List.of(
                "src/main/java/com/javaweb/servlet/AdminCategoryServlet.java",
                "src/main/java/com/javaweb/servlet/AdminInventoryServlet.java",
                "src/main/java/com/javaweb/servlet/AdminDiscountServlet.java",
                "src/main/java/com/javaweb/servlet/AdminOrderServlet.java",
                "src/main/java/com/javaweb/servlet/AdminUserServlet.java",
                "src/main/java/com/javaweb/servlet/ContactServlet.java",
                "src/main/java/com/javaweb/servlet/ReviewServlet.java",
                "src/main/java/com/javaweb/servlet/CompareServlet.java"
        );
        for (String servletPath : servlets) {
            String src = Files.readString(Paths.get(servletPath), StandardCharsets.UTF_8);
            assertTrue(src.contains("AjaxResponseUtil.isAjaxRequest"),
                    "Servlet must detect AJAX requests: " + servletPath);
            assertTrue(src.contains("AjaxResponseUtil.writeSuccess"),
                    "Servlet must emit JSON success envelope: " + servletPath);
        }
    }

    @Test
    @DisplayName("FSJS-05: Core Client & Admin JSP forms are wired with data-ajax and/or data-validate attributes")
    void testCoreJspFormsWiredWithFullStackAttributes() throws Exception {
        List<String> ajaxForms = List.of(
                "src/main/webapp/views/client/info/contact_v1.jsp",
                "src/main/webapp/views/client/info/contact_v2.jsp",
                "src/main/webapp/views/client/product_detail_v1.jsp",
                "src/main/webapp/views/admin/manage_inventory_v1.jsp",
                "src/main/webapp/views/admin/manage_category_v1.jsp",
                "src/main/webapp/views/admin/manage_discount_v1.jsp",
                "src/main/webapp/views/admin/manage_order_v1.jsp",
                "src/main/webapp/views/admin/manage_user_v1.jsp"
        );
        for (String jspPath : ajaxForms) {
            String jsp = Files.readString(Paths.get(jspPath), StandardCharsets.UTF_8);
            assertTrue(jsp.contains("data-ajax=\"true\""),
                    "JSP must wire data-ajax=\"true\": " + jspPath);
        }
    }

    @Test
    @DisplayName("V35-COLOR-01: Admin V1 Dashboard upgrades 4 KPI cards & 5 Order Status tiles with distinct luxury color themes while leaving Admin V2 untouched")
    void testDashboardV1MultiColorUpgradeAndAdminV2Isolation() throws Exception {
        String css = Files.readString(Paths.get("src/main/webapp/assets/css/dashboard-v35-emerald.css"), StandardCharsets.UTF_8);
        String dashV1 = Files.readString(Paths.get("src/main/webapp/views/admin/dashboard_v1.jsp"), StandardCharsets.UTF_8);
        String dashV2 = Files.readString(Paths.get("src/main/webapp/views/admin/dashboard_v2.jsp"), StandardCharsets.UTF_8);

        List<String> kpiColorClasses = List.of(
                "v35-kpi-featured",
                "v35-kpi-sapphire",
                "v35-kpi-amber",
                "v35-kpi-violet"
        );
        for (String cls : kpiColorClasses) {
            assertTrue(css.contains("." + cls), "V35 CSS must define ." + cls);
            assertTrue(dashV1.contains(cls), "dashboard_v1.jsp must apply " + cls);
        }

        List<String> statusColorClasses = List.of(
                "v35-status-pending",
                "v35-status-processing",
                "v35-status-shipping",
                "v35-status-completed",
                "v35-status-cancelled"
        );
        for (String cls : statusColorClasses) {
            assertTrue(css.contains("." + cls), "V35 CSS must define ." + cls);
            assertTrue(dashV1.contains(cls), "dashboard_v1.jsp must apply " + cls);
        }

        // Strict isolation: Admin V2 Cyber must NOT be touched by V35 Emerald CSS or color classes
        assertFalse(dashV2.contains("dashboard-v35-emerald.css"),
                "Admin V2 dashboard_v2.jsp must NOT load dashboard-v35-emerald.css");
        assertFalse(dashV2.contains("v35-kpi-sapphire"),
                "Admin V2 dashboard_v2.jsp must remain isolated from V1 color upgrades");
    }

    @Test
    @DisplayName("FSJS-06: Zero poisoned Eclipse JDT 'Unresolved compilation' bytecode across all compiled classes in target/classes")
    void testZeroPoisonedClassFilesInTargetClasses() throws Exception {
        Path classesDir = Paths.get("target/classes");
        assertTrue(Files.isDirectory(classesDir), "target/classes must exist");
        List<String> poisoned = new java.util.ArrayList<>();
        try (var stream = Files.walk(classesDir)) {
            stream.filter(p -> p.toString().endsWith(".class")).forEach(p -> {
                try {
                    String raw = new String(Files.readAllBytes(p), StandardCharsets.ISO_8859_1);
                    if (raw.contains("Unresolved compilation")) {
                        poisoned.add(p.toString());
                    }
                } catch (Exception e) {
                    throw new RuntimeException(e);
                }
            });
        }
        assertTrue(poisoned.isEmpty(),
                "Found poisoned .class files with Eclipse JDT 'Unresolved compilation' errors: " + poisoned);
    }

    @Test
    @DisplayName("V35-UNIFIED-01: All Admin V1 pages inherit unified V35 Luminous Glassmorphism CSS via admin_header_v1 while Admin V2 remains strictly isolated")
    void testAdminV1UnifiedV35GlassmorphismAndV2Isolation() throws Exception {
        Path unifiedCss = Paths.get("src/main/webapp/assets/css/admin-v1-v35-unified.css");
        assertTrue(Files.exists(unifiedCss), "admin-v1-v35-unified.css must exist");
        String css = Files.readString(unifiedCss, StandardCharsets.UTF_8);

        assertTrue(css.contains("body:not(.cyber-admin-mode)"), "Must scope strictly away from Admin V2 Cyber");
        assertTrue(css.contains(".admin-hero-banner:not(.v35-hero-banner)"), "Must transform sub-page hero banners to V35 Luminous Glass");
        assertTrue(css.contains(".mini-stat-card.mini-stat-emerald"), "Must style multi-color mini stat cards");
        assertTrue(css.contains("table.table:not(.v35-table) thead th"), "Must unify luminous emerald table headers across Admin V1");

        String headerV1 = Files.readString(Paths.get("src/main/webapp/views/layout/admin_header_v1.jsp"), StandardCharsets.UTF_8);
        String headerV2 = Files.readString(Paths.get("src/main/webapp/views/layout/admin_header_v2.jsp"), StandardCharsets.UTF_8);

        assertTrue(headerV1.contains("admin-v1-v35-unified.css"), "admin_header_v1.jsp must include admin-v1-v35-unified.css");
        assertFalse(headerV2.contains("admin-v1-v35-unified.css"), "admin_header_v2.jsp must NOT load admin-v1-v35-unified.css");

        // Zero white-on-white hero title or solid watermark overlap on manage_payment_v1 and all sub-pages
        String paymentV1 = Files.readString(Paths.get("src/main/webapp/views/admin/manage_payment_v1.jsp"), StandardCharsets.UTF_8);
        assertFalse(paymentV1.contains("color: #ffffff !important; font-size: 1.85rem"),
                "manage_payment_v1.jsp hero title must NOT force inline white color over V35 light hero");
        assertTrue(css.contains(".hero-ambient-icon") && css.contains("i.opacity-10"),
                "Unified CSS must tame giant .hero-ambient-icon / .opacity-10 watermarks behind hero buttons");
        assertTrue(css.contains(".btn-outline-danger.text-white"),
                "Unified CSS must ensure high contrast for danger outline buttons on light hero banners");

        // Customer 360 route parity between dashboard_v1.jsp and AdminCustomer360Servlet
        String dashV1 = Files.readString(Paths.get("src/main/webapp/views/admin/dashboard_v1.jsp"), StandardCharsets.UTF_8);
        String c360Servlet = Files.readString(Paths.get("src/main/java/com/javaweb/servlet/AdminCustomer360Servlet.java"), StandardCharsets.UTF_8);
        assertTrue(dashV1.contains("/admin/customer360?searchBy=id&amp;keyword="),
                "dashboard_v1.jsp must link directly to valid /admin/customer360 endpoint");
        assertTrue(c360Servlet.contains("\"/admin/customer360\"") && c360Servlet.contains("\"/admin/customer-360\""),
                "AdminCustomer360Servlet must map both /admin/customer360 and /admin/customer-360");
    }

    private HttpServletRequest createHeaderRequest(Map<String, String> headers) {
        return (HttpServletRequest) Proxy.newProxyInstance(
                HttpServletRequest.class.getClassLoader(),
                new Class<?>[]{HttpServletRequest.class},
                (proxy, method, args) -> {
                    if ("getHeader".equals(method.getName()) && args != null && args.length == 1) {
                        return headers.get(args[0]);
                    }
                    return null;
                }
        );
    }

    private HttpServletResponse createCaptureResponse(
            StringWriter writer,
            AtomicInteger statusHolder,
            AtomicReference<String> contentTypeHolder
    ) {
        PrintWriter printWriter = new PrintWriter(writer, true);
        return (HttpServletResponse) Proxy.newProxyInstance(
                HttpServletResponse.class.getClassLoader(),
                new Class<?>[]{HttpServletResponse.class},
                (proxy, method, args) -> {
                    switch (method.getName()) {
                        case "setStatus":
                            statusHolder.set((Integer) args[0]);
                            return null;
                        case "setContentType":
                            contentTypeHolder.set((String) args[0]);
                            return null;
                        case "setCharacterEncoding":
                            return null;
                        case "getWriter":
                            return printWriter;
                        default:
                            return null;
                    }
                }
        );
    }
}
