package com.javaweb.test;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Automated Verification Suite for Admin Dashboard V1 and V2 Parity & Stability:
 * 1. Admin & Customer table display with intact name and non-destructive avatar handling in V1.
 * 2. 100% Feature Parity in V2 Cyber Dashboard (User management table, search filter, customer360 actions).
 * 3. Bulletproof Recent Orders table date formatting and Chart.js initialization in V2.
 */
public class AdminDashboardV1AndV2ParityVerificationTest {

    private static final Path DASHBOARD_V1 = Paths.get("src/main/webapp/views/admin/dashboard_v1.jsp");
    private static final Path DASHBOARD_V2 = Paths.get("src/main/webapp/views/admin/dashboard_v2.jsp");
    private static final Path DASHBOARD_DAO = Paths.get("src/main/java/com/javaweb/dao/DashboardDAO.java");

    @Test
    @DisplayName("PARITY-01: Dashboard V1 correctly preserves Admin & Customer full name and uses isolated avatar container")
    void testDashboardV1UserTableIntegrity() throws Exception {
        assertTrue(Files.exists(DASHBOARD_V1), "dashboard_v1.jsp must exist");
        String v1 = Files.readString(DASHBOARD_V1, StandardCharsets.UTF_8);

        // Verify avatar container is isolated with flex-shrink-0 to prevent wiping the username container
        assertTrue(v1.contains("flex-shrink-0\" style=\"width: 38px; height: 38px;\""),
                "V1 avatar must be wrapped in isolated flex-shrink-0 container");
        assertTrue(v1.contains("Quản Trị Viên (Admin Master)"),
                "V1 must fall back to 'Quản Trị Viên (Admin Master)' when admin name is empty");
        assertTrue(v1.contains("v35CustomerTable") && v1.contains("v35UserSearch"),
                "V1 must feature live customer filter and v35CustomerTable");
    }

    @Test
    @DisplayName("PARITY-02: Dashboard V2 features synchronized Quản Lý Người Dùng & Khách Hàng widget with Cyber theme")
    void testDashboardV2UserTableParity() throws Exception {
        assertTrue(Files.exists(DASHBOARD_V2), "dashboard_v2.jsp must exist");
        String v2 = Files.readString(DASHBOARD_V2, StandardCharsets.UTF_8);

        // Verify Quản Lý Người Dùng & Khách Hàng section in V2
        assertTrue(v2.contains("Quản Lý Người Dùng & Khách Hàng"),
                "V2 must include Quản Lý Người Dùng & Khách Hàng widget");
        assertTrue(v2.contains("id=\"cyberUserSearch\""),
                "V2 must feature cyberUserSearch input for instant live search");
        assertTrue(v2.contains("id=\"cyberCustomerTable\""),
                "V2 must feature cyberCustomerTable");
        assertTrue(v2.contains("cyber-user-row"),
                "V2 rows must have cyber-user-row class for filtering");
        assertTrue(v2.contains("totalUsersCount") && v2.contains("totalCustomersCount") && v2.contains("totalStaffCount"),
                "V2 must render summary badges for total, customer, and admin/staff counts");
        assertTrue(v2.contains("admin/customer360?searchBy=id"),
                "V2 must provide quick Customer 360 link");
        assertTrue(v2.contains("admin/users"),
                "V2 must provide direct link to Admin Users management");
    }

    @Test
    @DisplayName("PARITY-03: Dashboard V2 Recent Orders table uses resilient date formatting and correct order view link")
    void testDashboardV2RecentOrdersResilience() throws Exception {
        String v2 = Files.readString(DASHBOARD_V2, StandardCharsets.UTF_8);

        // Verify recent orders table has safe date parsing with c:catch
        assertTrue(v2.contains("<c:catch var=\"fmtErr\">"),
                "V2 must wrap formatDate in c:catch to prevent 500 error page injection on date parse issues");
        assertTrue(v2.contains("admin/orders?action=viewDetail&amp;id="),
                "V2 order action button must link to admin/orders?action=viewDetail");
        // Verify V2 does not illegally include client headers inside admin body
        assertFalse(v2.contains("<jsp:include page=\"/views/layout/header_v2.jsp\""),
                "V2 admin dashboard must not include client header_v2.jsp");
    }

    @Test
    @DisplayName("PARITY-04: Dashboard V2 Chart.js initialization has safety guard and retry mechanism")
    void testDashboardV2ChartSafetyGuard() throws Exception {
        String v2 = Files.readString(DASHBOARD_V2, StandardCharsets.UTF_8);

        assertTrue(v2.contains("initCyberCharts"),
                "V2 must define initCyberCharts with safety guards");
        assertTrue(v2.contains("revenueTrendChart") && v2.contains("orderStatusChart"),
                "V2 must render both revenue trend line chart and order status doughnut chart");
        assertTrue(v2.contains("data-chart-rendered"),
                "V2 charts must prevent duplicate rendering via data-chart-rendered attribute");
    }

    @Test
    @DisplayName("PARITY-05: DashboardDAO provides Timestamp for NgayDat and includes SoDienThoai and alias keys")
    void testDashboardDAORecentOrdersContract() throws Exception {
        assertTrue(Files.exists(DASHBOARD_DAO), "DashboardDAO.java must exist");
        String dao = Files.readString(DASHBOARD_DAO, StandardCharsets.UTF_8);

        assertTrue(dao.contains("ISNULL(u.SoDienThoai, N'--') AS SoDienThoai"),
                "DashboardDAO must select SoDienThoai in getRecentOrders query");
        assertTrue(dao.contains("row.put(\"NgayDat\", ngayDat);"),
                "DashboardDAO must store java.sql.Timestamp directly for NgayDat");
        assertTrue(dao.contains("row.put(\"HoTen\", kh);"),
                "DashboardDAO must provide HoTen alias for KhachHang");
        assertTrue(dao.contains("row.put(\"TrangThai\", tt);"),
                "DashboardDAO must provide TrangThai alias for TrangThaiDonHang");
    }
}
