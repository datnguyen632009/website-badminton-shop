package com.javaweb.servlet;

import com.javaweb.dao.AdminReactWorkspaceDAO;
import com.javaweb.dao.ContactDAO;
import com.javaweb.dao.TinNhanAdminDAO;
import com.javaweb.model.AdminReactAuditLog;
import com.javaweb.model.AdminReactDashboardWidget;
import com.javaweb.model.AdminReactPreference;
import com.javaweb.model.AdminReactQuickAction;
import com.javaweb.model.LienHe;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.TinNhanAdmin;
import com.javaweb.utils.AjaxResponseUtil;
import com.javaweb.utils.AuthUtil;
import com.javaweb.utils.CSRFUtils;
import com.javaweb.utils.ValidationUtils;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;
import java.util.List;
import java.util.Map;

/**
 * REST JSON API cho Admin Workspace (ADMIN_REACT_PREFERENCES, QUICK_ACTIONS, AUDIT_LOG, DASHBOARD_WIDGET, TIN_NHAN_ADMIN).
 */
@WebServlet(name = "AdminWorkspaceApiServlet", urlPatterns = {"/admin/api/workspace"})
public class AdminWorkspaceApiServlet extends HttpServlet {

    private final AdminReactWorkspaceDAO workspaceDAO = new AdminReactWorkspaceDAO();
    private final TinNhanAdminDAO tinNhanAdminDAO = new TinNhanAdminDAO();
    private final ContactDAO contactDAO = new ContactDAO();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        NguoiDung admin = AuthUtil.requireAdmin(request, response);
        if (admin == null) {
            return;
        }
        int adminId = admin.getMaNguoiDung();
        AdminReactPreference pref = workspaceDAO.getOrCreatePreferences(adminId);
        List<AdminReactQuickAction> actions = workspaceDAO.getOrInitQuickActions(adminId);
        List<AdminReactDashboardWidget> widgets = workspaceDAO.getOrInitDashboardWidgets();
        List<AdminReactAuditLog> logs = workspaceDAO.getRecentAuditLogs(15);
        List<TinNhanAdmin> messages = tinNhanAdminDAO.getRecentMessages(15);

        response.setStatus(HttpServletResponse.SC_OK);
        response.setContentType("application/json;charset=UTF-8");
        response.setCharacterEncoding("UTF-8");
        response.getWriter().write(buildSnapshotJson(pref, actions, widgets, logs, messages));
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");
        NguoiDung admin = AuthUtil.requireAdmin(request, response);
        if (admin == null) {
            return;
        }
        HttpSession session = request.getSession(false);
        String sessionCsrf = session != null ? (String) session.getAttribute(CSRFUtils.CSRF_TOKEN_SESSION_ATTR) : null;
        String reqCsrf = CSRFUtils.extractToken(request);
        if (sessionCsrf != null && !CSRFUtils.validateToken(sessionCsrf, reqCsrf)) {
            AjaxResponseUtil.writeError(response, HttpServletResponse.SC_FORBIDDEN, "CSRF_INVALID", "Token bảo mật không hợp lệ.");
            return;
        }

        String action = request.getParameter("action");
        if (action == null || action.trim().isEmpty()) {
            AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "MISSING_ACTION", "Thiếu tham số action.");
            return;
        }
        dispatchAction(action.trim(), admin, request, response);
    }

    private void dispatchAction(String action, NguoiDung admin, HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        switch (action) {
            case "savePreferences" -> handleSavePreferences(admin, request, response);
            case "toggleQuickAction" -> handleToggleQuickAction(admin, request, response);
            case "addQuickAction" -> handleAddQuickAction(admin, request, response);
            case "deleteQuickAction" -> handleDeleteQuickAction(admin, request, response);
            case "toggleWidget" -> handleToggleWidget(admin, request, response);
            case "replyMessage" -> handleReplyMessage(admin, request, response);
            default -> AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "UNKNOWN_ACTION", "Action không được hỗ trợ.");
        }
    }

    private void handleSavePreferences(NguoiDung admin, HttpServletRequest request, HttpServletResponse response) throws IOException {
        AdminReactPreference pref = workspaceDAO.getOrCreatePreferences(admin.getMaNguoiDung());
        String theme = request.getParameter("themeMode");
        String tab = request.getParameter("activeTab");
        String range = request.getParameter("chartTimeRange");
        if (theme != null) pref.setThemeMode(theme);
        if (tab != null) pref.setActiveTab(tab);
        if (range != null) pref.setChartTimeRange(range);
        if (request.getParameter("sidebarCollapsed") != null) {
            pref.setSidebarCollapsed(Boolean.parseBoolean(request.getParameter("sidebarCollapsed")));
        }
        if (request.getParameter("compactMode") != null) {
            pref.setCompactMode(Boolean.parseBoolean(request.getParameter("compactMode")));
        }
        String refreshStr = request.getParameter("autoRefreshInterval");
        if (refreshStr != null && !refreshStr.trim().isEmpty()) {
            try {
                pref.setAutoRefreshInterval(Integer.parseInt(refreshStr.trim()));
            } catch (NumberFormatException ignored) {
            }
        }
        boolean ok = workspaceDAO.savePreferences(pref);
        if (!ok) {
            AjaxResponseUtil.writeError(response, HttpServletResponse.SC_INTERNAL_SERVER_ERROR, "PREF_SAVE_FAILED", "Không thể lưu tùy chọn.");
            return;
        }
        recordAudit(admin, request, "UPDATE_PREFERENCES", "WORKSPACE", "Theme=" + pref.getThemeMode() + ", Tab=" + pref.getActiveTab());
        AjaxResponseUtil.writeSuccess(response, "Đã lưu tùy chọn workspace vào ADMIN_REACT_PREFERENCES!", Map.of("maPreference", pref.getMaPreference()));
    }

    private void recordAudit(NguoiDung admin, HttpServletRequest request, String action, String module, String detail) {
        AdminReactAuditLog log = new AdminReactAuditLog();
        log.setMaNguoiDung(admin.getMaNguoiDung());
        log.setHanhDong(action);
        log.setModule(module);
        log.setChiTiet(detail);
        log.setIpAddress(request.getRemoteAddr());
        log.setUserAgent(request.getHeader("User-Agent"));
        workspaceDAO.recordAudit(log);
    }

    private void handleToggleQuickAction(NguoiDung admin, HttpServletRequest request, HttpServletResponse response) throws IOException {
        try {
            int maAction = Integer.parseInt(request.getParameter("maAction"));
            boolean kichHoat = Boolean.parseBoolean(request.getParameter("kichHoat"));
            if (workspaceDAO.toggleQuickAction(maAction, admin.getMaNguoiDung(), kichHoat)) {
                recordAudit(admin, request, "TOGGLE_QUICK_ACTION", "QUICK_ACTIONS", "MaAction=" + maAction + ", KichHoat=" + kichHoat);
                AjaxResponseUtil.writeSuccess(response, "Đã cập nhật trạng thái Quick Action!", Map.of("maAction", maAction, "kichHoat", kichHoat));
                return;
            }
            AjaxResponseUtil.writeError(response, HttpServletResponse.SC_NOT_FOUND, "ACTION_NOT_FOUND", "Không tìm thấy Quick Action.");
        } catch (NumberFormatException e) {
            AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "INVALID_ID", "Mã Quick Action không hợp lệ.");
        }
    }

    private void handleAddQuickAction(NguoiDung admin, HttpServletRequest request, HttpServletResponse response) throws IOException {
        String title = request.getParameter("tieuDeAction");
        String path = request.getParameter("duongDan");
        String icon = request.getParameter("iconClass");
        if (title == null || title.trim().isEmpty() || path == null || path.trim().isEmpty()) {
            AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "INVALID_ACTION_DATA", "Vui lòng nhập tiêu đề và đường dẫn hợp lệ.");
            return;
        }
        AdminReactQuickAction qa = new AdminReactQuickAction();
        qa.setMaNguoiDung(admin.getMaNguoiDung());
        qa.setTieuDeAction(ValidationUtils.escapeHtml(title.trim()));
        qa.setDuongDan(path.trim());
        qa.setIconClass(icon != null && !icon.trim().isEmpty() ? icon.trim() : "bi-lightning-charge");
        qa.setThuTuHienThi(99);
        qa.setKichHoat(true);

        if (workspaceDAO.createQuickAction(qa)) {
            recordAudit(admin, request, "ADD_QUICK_ACTION", "QUICK_ACTIONS", qa.getTieuDeAction() + " -> " + qa.getDuongDan());
            AjaxResponseUtil.writeSuccess(response, "Đã thêm Quick Action mới!", Map.of("maAction", qa.getMaAction(), "duongDan", qa.getDuongDan()));
            return;
        }
        AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "ADD_ACTION_FAILED", "Đường dẫn phải bắt đầu bằng / (nội bộ).");
    }

    private void handleDeleteQuickAction(NguoiDung admin, HttpServletRequest request, HttpServletResponse response) throws IOException {
        try {
            int maAction = Integer.parseInt(request.getParameter("maAction"));
            if (workspaceDAO.deleteQuickAction(maAction, admin.getMaNguoiDung())) {
                recordAudit(admin, request, "DELETE_QUICK_ACTION", "QUICK_ACTIONS", "MaAction=" + maAction);
                AjaxResponseUtil.writeSuccess(response, "Đã xóa Quick Action!", Map.of("maAction", maAction));
                return;
            }
            AjaxResponseUtil.writeError(response, HttpServletResponse.SC_NOT_FOUND, "ACTION_NOT_FOUND", "Không tìm thấy Quick Action.");
        } catch (NumberFormatException e) {
            AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "INVALID_ID", "Mã Quick Action không hợp lệ.");
        }
    }

    private void handleToggleWidget(NguoiDung admin, HttpServletRequest request, HttpServletResponse response) throws IOException {
        String code = request.getParameter("maWidgetCode");
        boolean visible = Boolean.parseBoolean(request.getParameter("trangThaiHienThi"));
        if (code == null || code.trim().isEmpty()) {
            AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "MISSING_WIDGET_CODE", "Thiếu mã widget.");
            return;
        }
        if (workspaceDAO.updateWidgetVisibility(code.trim(), visible)) {
            recordAudit(admin, request, "TOGGLE_WIDGET", "WIDGET", code.trim() + " -> " + (visible ? "Hiện" : "Ẩn"));
            AjaxResponseUtil.writeSuccess(response, "Đã cập nhật cấu hình Widget!", Map.of("maWidgetCode", code.trim(), "trangThaiHienThi", visible));
            return;
        }
        AjaxResponseUtil.writeError(response, HttpServletResponse.SC_NOT_FOUND, "WIDGET_NOT_FOUND", "Không tìm thấy widget.");
    }

    private void handleReplyMessage(NguoiDung admin, HttpServletRequest request, HttpServletResponse response) throws IOException {
        String replyRaw = request.getParameter("replyContent");
        String replyText = replyRaw != null ? replyRaw.trim() : "";
        if (replyText.isEmpty() || replyText.length() > 3000) {
            AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "INVALID_REPLY", "Nội dung phản hồi phải từ 1 đến 3000 ký tự.");
            return;
        }
        Integer maLienHe = null;
        String idParam = request.getParameter("maLienHe");
        if (idParam != null && !idParam.trim().isEmpty()) {
            try {
                int parsed = Integer.parseInt(idParam.trim());
                if (parsed > 0) {
                    maLienHe = parsed;
                }
            } catch (NumberFormatException e) {
                AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "INVALID_CONTACT_ID", "Mã liên hệ không hợp lệ.");
                return;
            }
        }
        if (maLienHe != null) {
            LienHe target = contactDAO.getContactById(maLienHe);
            if (target == null) {
                maLienHe = null;
            }
        }
        TinNhanAdmin msg = new TinNhanAdmin();
        msg.setMaLienHe(maLienHe);
        msg.setGuiTu(admin.getHoTen() != null ? admin.getHoTen() : "Quản trị viên");
        msg.setEmailGuiTu(admin.getEmail() != null ? admin.getEmail() : "admin@badmintonshop.vn");
        msg.setNoiDung(ValidationUtils.escapeHtml(replyText));
        msg.setTuAdmin(true);
        msg.setDaDoc(true);
        if (tinNhanAdminDAO.insertMessage(msg)) {
            if (maLienHe != null) {
                contactDAO.updateContactStatus(maLienHe, true);
                tinNhanAdminDAO.markConversationAsRead(maLienHe);
            }
            recordAudit(admin, request, "REPLY_MESSAGE_API", "TIN_NHAN_ADMIN", "MaTinNhan=" + msg.getMaTinNhan());
            AjaxResponseUtil.writeSuccess(response, "Đã lưu phản hồi vào TIN_NHAN_ADMIN!", Map.of("maTinNhan", msg.getMaTinNhan()));
            return;
        }
        AjaxResponseUtil.writeError(response, HttpServletResponse.SC_INTERNAL_SERVER_ERROR, "MESSAGE_SAVE_FAILED", "Không thể lưu tin nhắn.");
    }

    private String buildSnapshotJson(AdminReactPreference pref, List<AdminReactQuickAction> actions,
                                     List<AdminReactDashboardWidget> widgets, List<AdminReactAuditLog> logs,
                                     List<TinNhanAdmin> messages) {
        StringBuilder sb = new StringBuilder();
        sb.append("{\"success\":true,\"data\":{");
        sb.append("\"preferences\":{")
          .append("\"themeMode\":\"").append(AjaxResponseUtil.escapeJson(pref.getThemeMode())).append("\",")
          .append("\"sidebarCollapsed\":").append(pref.isSidebarCollapsed()).append(",")
          .append("\"activeTab\":\"").append(AjaxResponseUtil.escapeJson(pref.getActiveTab())).append("\",")
          .append("\"chartTimeRange\":\"").append(AjaxResponseUtil.escapeJson(pref.getChartTimeRange())).append("\",")
          .append("\"compactMode\":").append(pref.isCompactMode()).append(",")
          .append("\"autoRefreshInterval\":").append(pref.getAutoRefreshInterval())
          .append("},");
        sb.append("\"quickActions\":[");
        for (int i = 0; i < actions.size(); i++) {
            if (i > 0) sb.append(',');
            AdminReactQuickAction a = actions.get(i);
            sb.append("{\"maAction\":").append(a.getMaAction())
              .append(",\"tieuDeAction\":\"").append(AjaxResponseUtil.escapeJson(a.getTieuDeAction())).append("\"")
              .append(",\"duongDan\":\"").append(AjaxResponseUtil.escapeJson(a.getDuongDan())).append("\"")
              .append(",\"iconClass\":\"").append(AjaxResponseUtil.escapeJson(a.getIconClass())).append("\"")
              .append(",\"kichHoat\":").append(a.isKichHoat()).append("}");
        }
        sb.append("],\"widgets\":[");
        for (int i = 0; i < widgets.size(); i++) {
            if (i > 0) sb.append(',');
            AdminReactDashboardWidget w = widgets.get(i);
            sb.append("{\"maWidgetCode\":\"").append(AjaxResponseUtil.escapeJson(w.getMaWidgetCode())).append("\"")
              .append(",\"tenWidget\":\"").append(AjaxResponseUtil.escapeJson(w.getTenWidget())).append("\"")
              .append(",\"trangThaiHienThi\":").append(w.isTrangThaiHienThi()).append("}");
        }
        sb.append("],\"auditLogs\":[");
        for (int i = 0; i < logs.size(); i++) {
            if (i > 0) sb.append(',');
            AdminReactAuditLog l = logs.get(i);
            sb.append("{\"maAudit\":").append(l.getMaAudit())
              .append(",\"hanhDong\":\"").append(AjaxResponseUtil.escapeJson(l.getHanhDong())).append("\"")
              .append(",\"module\":\"").append(AjaxResponseUtil.escapeJson(l.getModule())).append("\"")
              .append(",\"chiTiet\":\"").append(AjaxResponseUtil.escapeJson(l.getChiTiet())).append("\"")
              .append(",\"thoiGian\":\"").append(l.getThoiGian() != null ? l.getThoiGian().toString() : "").append("\"}");
        }
        sb.append("],\"messages\":[");
        for (int i = 0; i < messages.size(); i++) {
            if (i > 0) sb.append(',');
            TinNhanAdmin m = messages.get(i);
            sb.append("{\"maTinNhan\":").append(m.getMaTinNhan())
              .append(",\"maLienHe\":").append(m.getMaLienHe() != null ? m.getMaLienHe() : "null")
              .append(",\"guiTu\":\"").append(AjaxResponseUtil.escapeJson(m.getGuiTu())).append("\"")
              .append(",\"emailGuiTu\":\"").append(AjaxResponseUtil.escapeJson(m.getEmailGuiTu())).append("\"")
              .append(",\"noiDung\":\"").append(AjaxResponseUtil.escapeJson(m.getNoiDung())).append("\"")
              .append(",\"tuAdmin\":").append(m.isTuAdmin())
              .append(",\"daDoc\":").append(m.isDaDoc())
              .append(",\"ngayGui\":\"").append(m.getNgayGui() != null ? m.getNgayGui().toString() : "").append("\"}");
        }
        sb.append("]}}");
        return sb.toString();
    }
}
