package com.javaweb.test;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Automated Verification Suite for Dashboard V35 (White & Emerald Green Glassmorphism)
 * and Synchronized V1 White-Emerald Sidebar with Independent Scroll Isolation.
 */
public class DashboardV35EmeraldThemeVerificationTest {

    private static final Path V35_CSS = Paths.get("src/main/webapp/assets/css/dashboard-v35-emerald.css");
    private static final Path DASHBOARD_V1 = Paths.get("src/main/webapp/views/admin/dashboard_v1.jsp");
    private static final Path SIDEBAR_V1 = Paths.get("src/main/webapp/views/layout/sidebar_admin_v1.jsp");
    private static final Path HEADER_V1 = Paths.get("src/main/webapp/views/layout/admin_header_v1.jsp");
    private static final Path SERVLET = Paths.get("src/main/java/com/javaweb/servlet/AdminDashboardServlet.java");

    @Test
    @DisplayName("V35-01: Dedicated White & Emerald Glassmorphism CSS design system exists and defines glass + hover tokens")
    void testDashboardV35EmeraldCssIntegrity() throws Exception {
        assertTrue(Files.exists(V35_CSS), "dashboard-v35-emerald.css must exist");
        String css = Files.readString(V35_CSS, StandardCharsets.UTF_8);

        assertTrue(css.contains("backdrop-filter: blur("), "Must implement glassmorphism backdrop blur");
        assertTrue(css.contains(".v35-glass-card"), "Must define .v35-glass-card");
        assertTrue(css.contains(".v35-kpi-card"), "Must define .v35-kpi-card");
        assertTrue(css.contains(".v35-hero-banner"), "Must define .v35-hero-banner");
        assertTrue(css.contains(".v35-chart-switcher"), "Must define interactive chart switcher styling");
        assertTrue(css.contains(".v35-date-input"), "Must define fixed-width date input styling");
        assertTrue(css.contains("@media (max-width: 991.98px)"), "Must include responsive tablet/mobile rules");
    }

    @Test
    @DisplayName("V35-02: Dashboard V1 loads V35 theme, preserves all required layout/test hooks and adds interactive V35 panels")
    void testDashboardV1UpgradedToV35WithoutRegressions() throws Exception {
        assertTrue(Files.exists(DASHBOARD_V1), "dashboard_v1.jsp must exist");
        String jsp = Files.readString(DASHBOARD_V1, StandardCharsets.UTF_8);

        // V35 features
        assertTrue(jsp.contains("dashboard-v35-emerald.css"), "Must link dashboard-v35-emerald.css");
        assertTrue(jsp.contains("DASHBOARD V35"), "Must render Dashboard V35 version badge");
        assertTrue(jsp.contains("data-chart-mode=\"area\"") && jsp.contains("data-chart-mode=\"bar\""),
                "Must support interactive Area/Bar sales chart toggle");
        assertTrue(jsp.contains("v35CustomerTable") && jsp.contains("v35UserSearch"),
                "Must include interactive User & Customer management panel with live search");
        assertTrue(jsp.contains("v35-date-input"), "Must apply fixed-width date input to prevent dd/mm/yyyy clipping");

        // Preserved zero-regression hooks
        assertTrue(jsp.contains("class=\"admin-shell\""), "Must preserve admin-shell");
        assertTrue(jsp.contains("class=\"admin-main-wrap\""), "Must preserve admin-main-wrap");
        assertTrue(jsp.contains("class=\"admin-main-content\""), "Must preserve admin-main-content");
        assertTrue(jsp.contains("sidebar_admin_v1.jsp"), "Must include sidebar_admin_v1.jsp");
        assertTrue(jsp.contains("admin_header_v1.jsp"), "Must include admin_header_v1.jsp");
        assertTrue(jsp.contains("footer_v1.jsp"), "Must include footer_v1.jsp");
        assertTrue(jsp.contains("rank-badge-1st"), "Must preserve rank-badge-1st");
        assertTrue(jsp.contains("order-status-metric-tile"), "Must preserve order-status-metric-tile");
    }

    @Test
    @DisplayName("V35-03: V1 Sidebar & Header harmonized to White & Emerald Glassmorphism while preserving 2-column scroll isolation")
    void testSidebarAndHeaderV1WhiteEmeraldAndScrollIsolation() throws Exception {
        String sidebar = Files.readString(SIDEBAR_V1, StandardCharsets.UTF_8);
        String header = Files.readString(HEADER_V1, StandardCharsets.UTF_8);

        // White & Emerald Glassmorphism sidebar
        assertTrue(sidebar.contains("rgba(255, 255, 255, 0.96)"), "V1 sidebar must use luminous white-emerald glass background");
        assertTrue(sidebar.contains("sidebar-nav-link.active::before"), "V1 sidebar must preserve active beacon");
        assertTrue(sidebar.contains("overscroll-behavior: contain !important;"), "V1 sidebar must preserve scroll isolation");
        assertTrue(sidebar.contains("margin-bottom: 0 !important;"), "V1 logout button must stop cleanly at bottom");

        // Header preserved markers + glass sync
        assertTrue(header.contains("navbar-admin-vip"), "V1 header must preserve navbar-admin-vip");
        assertTrue(header.contains("system-status-beacon"), "V1 header must preserve system-status-beacon");
        assertTrue(header.contains("version-switcher-capsule"), "V1 header must preserve version-switcher-capsule");
        assertTrue(header.contains("overscroll-behavior: contain !important;"), "V1 header must preserve main-wrap scroll isolation");
    }

    @Test
    @DisplayName("V35-04: AdminDashboardServlet provides real user/customer statistics safely for both V1 and V2")
    void testAdminDashboardServletFeedsRealUserStats() throws Exception {
        String servlet = Files.readString(SERVLET, StandardCharsets.UTF_8);

        assertTrue(servlet.contains("request.setAttribute(\"allUsers\""), "Servlet must expose allUsers for V1 & V2");
        assertTrue(servlet.contains("request.setAttribute(\"totalUsersCount\""), "Servlet must expose totalUsersCount");
        assertTrue(servlet.contains("request.setAttribute(\"totalCustomersCount\""), "Servlet must expose totalCustomersCount");
        assertTrue(servlet.contains("dashboard_v1.jsp") && servlet.contains("dashboard_v2.jsp"),
                "Servlet must preserve dual V1/V2 routing");
    }

    @Test
    @DisplayName("V35-05: Zero CSS contrast regressions across all Admin V1 pages (no [class*='sidebar'] dark hijack, no white-on-white KPI card)")
    void testZeroAdminCssContrastConflicts() throws Exception {
        String adminModern = Files.readString(Paths.get("src/main/webapp/assets/css/admin-modern.css"), StandardCharsets.UTF_8);
        String luxuryVip = Files.readString(Paths.get("src/main/webapp/assets/css/luxury-vip-2026.css"), StandardCharsets.UTF_8);
        String sidebarV1 = Files.readString(SIDEBAR_V1, StandardCharsets.UTF_8);

        assertFalse(adminModern.contains("[class*=\"sidebar\"]"),
                "admin-modern.css must NOT use global [class*='sidebar'] dark background override");
        assertTrue(adminModern.contains(".admin-sidebar:not(.sidebar-v1-emerald)"),
                "admin-modern.css must scope dark sidebar rules away from V1 emerald glass sidebar");
        assertTrue(luxuryVip.contains(":not(.v35-kpi-card):not(.v35-kpi-featured)"),
                "luxury-vip-2026.css must exclude V35 KPI featured cards from universal white card override");
        assertTrue(luxuryVip.contains(".table:not(.v35-table) thead th"),
                "luxury-vip-2026.css must exclude .v35-table from dark table header override");
        assertTrue(sidebarV1.contains("class=\"admin-sidebar sidebar-v1-emerald\""),
                "sidebar_admin_v1.jsp must apply sidebar-v1-emerald shield class");
        assertFalse(sidebarV1.contains("sidebar-brand-text vip-shimmer-text-gold"),
                "sidebar_admin_v1.jsp must not apply gold gradient shimmer over dark-emerald brand text");
    }
}
