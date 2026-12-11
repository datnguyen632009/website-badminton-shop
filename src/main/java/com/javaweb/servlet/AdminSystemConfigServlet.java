package com.javaweb.servlet;

import com.javaweb.dao.SystemConfigDAO;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.SystemConfig;
import com.javaweb.utils.AdminServletHelper;
import com.javaweb.utils.AuthUtil;
import com.javaweb.utils.ValidationUtils;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.util.List;

/**
 * AdminSystemConfigServlet - Quản lý Cấu hình tham số động hệ thống (SYSTEM_CONFIG).
 */
@WebServlet(name = "AdminSystemConfigServlet", urlPatterns = {"/admin/system-config", "/admin/system-config/", "/admin/config", "/admin/system"})
public class AdminSystemConfigServlet extends HttpServlet {
    private final SystemConfigDAO configDAO = new SystemConfigDAO();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        NguoiDung admin = AuthUtil.requireAdmin(request, response);
        if (admin == null) {
            return;
        }
        AdminServletHelper.applyThemeFlag(request);
        List<SystemConfig> configs = configDAO.getAllConfigs();
        request.setAttribute("configs", configs);
        request.setAttribute("maintenanceMode", configDAO.isMaintenanceMode());
        request.setAttribute("paymentKillSwitch", configDAO.isPaymentKillSwitchActive());
        request.getRequestDispatcher("/views/admin/system_config.jsp").forward(request, response);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");
        NguoiDung admin = AuthUtil.requireAdmin(request, response);
        if (admin == null || !AdminServletHelper.verifyCsrf(request, response)) {
            return;
        }

        String action = request.getParameter("action");
        String adminName = admin.getHoTen() != null ? admin.getHoTen() : "Admin";

        if ("toggleFlag".equals(action)) {
            String key = safeTrim(request.getParameter("configKey"));
            if (key.isEmpty()) {
                request.getSession().setAttribute("errorMessage", "Thiếu khóa cấu hình cần chuyển trạng thái.");
            } else {
                boolean nextVal = !configDAO.getBoolean(key, false);
                SystemConfig existing = configDAO.getConfigByKey(key);
                String desc = existing != null && existing.getDescription() != null ? existing.getDescription() : "Cờ cấu hình hệ thống";
                if (configDAO.saveOrUpdateConfig(key, String.valueOf(nextVal), desc, adminName)) {
                    AdminServletHelper.recordAudit(request, admin, "SYSTEM_CONFIG", "TOGGLE_FLAG", key + " -> " + nextVal);
                    request.getSession().setAttribute("successMessage", "Đã chuyển cờ " + key + " sang " + nextVal + ".");
                } else {
                    request.getSession().setAttribute("errorMessage", "Không thể cập nhật cờ cấu hình.");
                }
            }
        } else if ("saveConfig".equals(action)) {
            String key = safeTrim(request.getParameter("configKey")).toUpperCase();
            String value = safeTrim(request.getParameter("configValue"));
            String description = ValidationUtils.escapeHtml(safeTrim(request.getParameter("description")));
            if (!key.matches("^[A-Z0-9_]{2,100}$") || value.isEmpty() || value.length() > 1000) {
                request.getSession().setAttribute("errorMessage", "Khóa cấu hình (A-Z, 0-9, _) hoặc giá trị không hợp lệ!");
            } else {
                String safeVal = ValidationUtils.escapeHtml(value);
                if (configDAO.saveOrUpdateConfig(key, safeVal, description, adminName)) {
                    AdminServletHelper.recordAudit(request, admin, "SYSTEM_CONFIG", "SAVE_CONFIG", key + " = " + safeVal);
                    request.getSession().setAttribute("successMessage", "Đã lưu cấu hình " + key + " thành công!");
                } else {
                    request.getSession().setAttribute("errorMessage", "Lưu cấu hình vào CSDL thất bại!");
                }
            }
        } else {
            request.getSession().setAttribute("errorMessage", "Hành động không hợp lệ.");
        }

        response.sendRedirect(request.getContextPath() + "/admin/system-config");
    }

    private String safeTrim(String val) {
        return val != null ? val.trim() : "";
    }
}
