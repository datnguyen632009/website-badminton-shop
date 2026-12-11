package com.javaweb.test;

import com.javaweb.dao.AdminReactWorkspaceDAO;
import com.javaweb.dao.ContactDAO;
import com.javaweb.dao.TinNhanAdminDAO;
import com.javaweb.model.AdminReactAuditLog;
import com.javaweb.model.AdminReactDashboardWidget;
import com.javaweb.model.AdminReactPreference;
import com.javaweb.model.AdminReactQuickAction;
import com.javaweb.model.LienHe;
import com.javaweb.model.TinNhanAdmin;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Kiểm thử tích hợp 5 bảng TIN_NHAN_ADMIN & ADMIN_REACT_* cùng đồng bộ 2 giao diện V1/V2.
 */
public class AdminWorkspaceAndMessagesIntegrationTest {

    @Test
    @DisplayName("MSG-01: TinNhanAdminDAO CRUD, batch load (anti-N+1), and input boundary guards")
    void testTinNhanAdminCrudAndGuards() {
        ContactDAO contactDAO = new ContactDAO();
        TinNhanAdminDAO msgDAO = new TinNhanAdminDAO();

        LienHe contact = new LienHe();
        contact.setHoTen("Test Contact 5Tables");
        contact.setSoDienThoai("0914340309");
        contact.setEmail("test5tables@badmintonshop.vn");
        contact.setChuDeCanHoTro("Tư vấn cước");
        contact.setNoiDungChiTiet("Kiểm thử hội thoại TIN_NHAN_ADMIN");

        int contactId = contactDAO.insertContactAndReturnId(contact);
        assertTrue(contactId > 0, "ContactDAO.insertContactAndReturnId must return generated ID");

        TinNhanAdmin customerMsg = new TinNhanAdmin();
        customerMsg.setMaLienHe(contactId);
        customerMsg.setGuiTu("Test Contact 5Tables");
        customerMsg.setEmailGuiTu("test5tables@badmintonshop.vn");
        customerMsg.setNoiDung("Tin nhắn khách hàng ban đầu");
        customerMsg.setTuAdmin(false);
        customerMsg.setDaDoc(false);

        TinNhanAdmin adminReply = new TinNhanAdmin();
        adminReply.setMaLienHe(contactId);
        adminReply.setGuiTu("Admin Master");
        adminReply.setEmailGuiTu("admin@badmintonshop.vn");
        adminReply.setNoiDung("Admin phản hồi xác nhận");
        adminReply.setTuAdmin(true);
        adminReply.setDaDoc(true);

        try {
            assertTrue(msgDAO.insertMessage(customerMsg), "Insert customer message must succeed");
            assertTrue(msgDAO.insertMessage(adminReply), "Insert admin reply must succeed");
            assertFalse(msgDAO.insertMessage(null), "Null message must be rejected safely");

            List<TinNhanAdmin> thread = msgDAO.getMessagesByContactId(contactId);
            assertEquals(2, thread.size(), "Thread must contain both customer and admin messages");

            Map<Integer, List<TinNhanAdmin>> batch = msgDAO.getMessagesByContactIds(List.of(contactId));
            assertEquals(2, batch.get(contactId).size(), "Batch load must return grouped messages");

            assertTrue(msgDAO.markConversationAsRead(contactId), "Mark as read must succeed");
            assertFalse(msgDAO.getRecentMessages(5).isEmpty(), "Recent messages must not be empty");
        } finally {
            if (adminReply.getMaTinNhan() > 0) msgDAO.deleteMessageById(adminReply.getMaTinNhan());
            if (customerMsg.getMaTinNhan() > 0) msgDAO.deleteMessageById(customerMsg.getMaTinNhan());
            contactDAO.deleteContact(contactId);
            new com.javaweb.dao.ThongBaoDAO().deleteByTitleKeyword("Test Contact 5Tables");
        }
    }

    @Test
    @DisplayName("WS-02: AdminReactWorkspaceDAO manages Preferences, QuickActions, Widgets, and AuditLogs safely")
    void testWorkspaceDaoLifecycle() {
        AdminReactWorkspaceDAO dao = new AdminReactWorkspaceDAO();
        int adminId = 1;

        AdminReactPreference origPref = dao.getOrCreatePreferences(adminId);
        assertNotNull(origPref, "Preferences must initialize cleanly");
        String prevRange = origPref.getChartTimeRange();
        try {
            origPref.setChartTimeRange("7days");
            assertTrue(dao.savePreferences(origPref), "Saving preferences must succeed");
            assertEquals("7days", dao.getOrCreatePreferences(adminId).getChartTimeRange());
        } finally {
            origPref.setChartTimeRange(prevRange != null ? prevRange : "30days");
            dao.savePreferences(origPref);
        }

        List<AdminReactQuickAction> defaults = dao.getOrInitQuickActions(adminId);
        assertFalse(defaults.isEmpty(), "Default quick actions must auto-initialize");

        AdminReactQuickAction badAction = new AdminReactQuickAction();
        badAction.setMaNguoiDung(adminId);
        badAction.setTieuDeAction("XSS");
        badAction.setDuongDan("javascript:alert(1)");
        assertFalse(dao.createQuickAction(badAction), "Unsafe javascript: path must be rejected");

        AdminReactQuickAction testAction = new AdminReactQuickAction();
        testAction.setMaNguoiDung(adminId);
        testAction.setTieuDeAction("Test Action 2026");
        testAction.setDuongDan("/admin/orders");
        assertTrue(dao.createQuickAction(testAction), "Valid internal path quick action must succeed");
        try {
            assertTrue(dao.toggleQuickAction(testAction.getMaAction(), adminId, false));
        } finally {
            dao.deleteQuickAction(testAction.getMaAction(), adminId);
        }

        List<AdminReactDashboardWidget> widgets = dao.getOrInitDashboardWidgets();
        assertFalse(widgets.isEmpty(), "Dashboard widgets must auto-initialize");
        String firstCode = widgets.get(0).getMaWidgetCode();
        boolean origVisible = widgets.get(0).isTrangThaiHienThi();
        try {
            assertTrue(dao.updateWidgetVisibility(firstCode, !origVisible));
        } finally {
            dao.updateWidgetVisibility(firstCode, origVisible);
        }

        AdminReactAuditLog audit = new AdminReactAuditLog();
        audit.setMaNguoiDung(adminId);
        audit.setHanhDong("TEST_VERIFY");
        audit.setModule("WORKSPACE");
        audit.setChiTiet("JUnit verification entry");
        assertTrue(dao.recordAudit(audit), "Audit log insertion must succeed");
        try {
            assertFalse(dao.getRecentAuditLogs(5).isEmpty(), "Audit logs must be queryable");
        } finally {
            dao.deleteAuditLogById(audit.getMaAudit());
        }
    }

    @Test
    @DisplayName("UI-03: V1 & V2 parity across Manage Contacts, Dashboards, and React Admin Hub")
    void testV1AndV2UiParityAndThemeIsolation() throws Exception {
        String contactV1 = Files.readString(Paths.get("src/main/webapp/views/admin/manage_contacts_v1.jsp"), StandardCharsets.UTF_8);
        String contactV2 = Files.readString(Paths.get("src/main/webapp/views/admin/manage_contacts_v2.jsp"), StandardCharsets.UTF_8);
        for (String page : List.of(contactV1, contactV2)) {
            assertTrue(page.contains("contactMessagesMap"));
            assertTrue(page.contains("name=\"action\" value=\"reply\""));
            assertTrue(page.contains("name=\"replyContent\""));
            assertTrue(page.contains("name=\"csrfToken\""));
        }
        assertFalse(contactV1.contains("cyber-v2-revolution.css"), "Contacts V1 must stay light theme");
        assertTrue(contactV2.contains("cyber-v2-revolution.css"), "Contacts V2 must keep Cyber V2 theme");

        String dashV1 = Files.readString(Paths.get("src/main/webapp/views/admin/dashboard_v1.jsp"), StandardCharsets.UTF_8);
        String dashV2 = Files.readString(Paths.get("src/main/webapp/views/admin/dashboard_v2.jsp"), StandardCharsets.UTF_8);
        assertTrue(dashV1.contains("admin_workspace_hub.jsp") && dashV1.contains("value=\"v1\""));
        assertTrue(dashV2.contains("admin_workspace_hub.jsp") && dashV2.contains("value=\"v2\""));
        assertTrue(dashV1.contains("admin-workspace.js") && dashV2.contains("admin-workspace.js"));
        assertFalse(dashV1.contains("cyber-v2-revolution.css"), "Dashboard V1 must stay light theme");

        String reactJs = Files.readString(Paths.get("src/main/webapp/Javascript/admin/dashboard_v2_react.js"), StandardCharsets.UTF_8);
        assertTrue(reactJs.contains("/admin/api/workspace"));
        assertTrue(reactJs.contains("X-CSRF-TOKEN"));

        String clientContactV1 = Files.readString(Paths.get("src/main/webapp/views/client/info/contact_v1.jsp"), StandardCharsets.UTF_8);
        String clientContactV2 = Files.readString(Paths.get("src/main/webapp/views/client/info/contact_v2.jsp"), StandardCharsets.UTF_8);
        for (String page : List.of(clientContactV1, clientContactV2)) {
            assertTrue(page.contains("btn-success") && page.contains("#059669"),
                    "Contact submit button must define solid emerald background so text is always visible");
        }
        assertFalse(clientContactV1.contains("cyber-v2-revolution.css"), "Client contact V1 must stay light theme");
    }

    @Test
    @DisplayName("EXT-04: SystemConfig, Shifts, and Suppliers JSPs & Sidebars support full V1/V2 CRUD with CSRF & Footers")
    void testRemaining3ModulesAndFull33Coverage() throws Exception {
        for (String jspName : List.of("system_config.jsp", "shifts.jsp", "suppliers.jsp")) {
            String src = Files.readString(Paths.get("src/main/webapp/views/admin/" + jspName), StandardCharsets.UTF_8);
            assertTrue(src.contains("class=\"admin-shell\""), jspName + " must use admin-shell");
            assertTrue(src.contains("class=\"admin-main-wrap\""), jspName + " must use admin-main-wrap");
            assertTrue(src.contains("class=\"admin-main-content\""), jspName + " must use admin-main-content");
            assertTrue(src.contains("isV2Theme"), jspName + " must switch dynamically between V1 and V2");
            assertTrue(src.contains("footer_v1.jsp") && src.contains("footer_v2.jsp"), jspName + " must include V1/V2 footer");
            assertTrue(src.contains("name=\"csrfToken\""), jspName + " must embed CSRF token in POST forms");
        }

        String workspaceHub = Files.readString(Paths.get("src/main/webapp/views/layout/admin_workspace_hub.jsp"), StandardCharsets.UTF_8);
        assertTrue(workspaceHub.contains("/admin/suppliers"), "Workspace Hub must link to /admin/suppliers");
        assertTrue(workspaceHub.contains("/admin/shifts"), "Workspace Hub must link to /admin/shifts");
        assertTrue(workspaceHub.contains("/admin/system-config"), "Workspace Hub must link to /admin/system-config");
    }
}
