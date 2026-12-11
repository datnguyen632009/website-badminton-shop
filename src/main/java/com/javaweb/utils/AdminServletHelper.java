package com.javaweb.utils;

import com.javaweb.dao.AdminReactWorkspaceDAO;
import com.javaweb.model.AdminReactAuditLog;
import com.javaweb.model.NguoiDung;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;

/**
 * Helper dùng chung cho các Admin Servlet (CSRF check, nhận diện V1/V2, ghi Audit Log).
 */
public final class AdminServletHelper {
    private static final AdminReactWorkspaceDAO WORKSPACE_DAO = new AdminReactWorkspaceDAO();

    private AdminServletHelper() {
    }

    public static boolean verifyCsrf(HttpServletRequest request, HttpServletResponse response) throws IOException {
        HttpSession session = request.getSession(false);
        String sessionCsrf = session != null ? (String) session.getAttribute(CSRFUtils.CSRF_TOKEN_SESSION_ATTR) : null;
        String requestCsrf = CSRFUtils.extractToken(request);
        if (sessionCsrf != null && !CSRFUtils.validateToken(sessionCsrf, requestCsrf)) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return false;
        }
        return true;
    }

    public static boolean applyThemeFlag(HttpServletRequest request) {
        boolean isV2 = "v2".equalsIgnoreCase(ViewResolver.getCurrentVersion(request));
        request.setAttribute("isV2Theme", isV2);
        return isV2;
    }

    public static void recordAudit(HttpServletRequest request, NguoiDung admin, String module, String action, String detail) {
        if (admin == null) {
            return;
        }
        AdminReactAuditLog log = new AdminReactAuditLog();
        log.setMaNguoiDung(admin.getMaNguoiDung());
        log.setHanhDong(action);
        log.setModule(module);
        log.setChiTiet(detail);
        log.setIpAddress(request != null ? request.getRemoteAddr() : null);
        log.setUserAgent(request != null ? request.getHeader("User-Agent") : null);
        WORKSPACE_DAO.recordAudit(log);
    }
}
