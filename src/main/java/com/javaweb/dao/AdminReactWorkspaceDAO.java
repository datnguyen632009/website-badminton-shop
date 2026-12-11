package com.javaweb.dao;

import com.javaweb.connect.DBConnection;
import com.javaweb.model.AdminReactAuditLog;
import com.javaweb.model.AdminReactDashboardWidget;
import com.javaweb.model.AdminReactPreference;
import com.javaweb.model.AdminReactQuickAction;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.Statement;
import java.sql.Types;
import java.util.ArrayList;
import java.util.List;
import java.util.logging.Level;
import java.util.logging.Logger;

/**
 * DAO quản lý 4 bảng Admin Workspace:
 * ADMIN_REACT_PREFERENCES, ADMIN_REACT_QUICK_ACTIONS, ADMIN_REACT_AUDIT_LOG, ADMIN_REACT_DASHBOARD_WIDGET.
 */
public class AdminReactWorkspaceDAO {
    private static final Logger LOGGER = Logger.getLogger(AdminReactWorkspaceDAO.class.getName());

    public AdminReactPreference getOrCreatePreferences(int maNguoiDung) {
        AdminReactPreference pref = findPreferencesByUser(maNguoiDung);
        if (pref != null) {
            return pref;
        }
        AdminReactPreference defaults = new AdminReactPreference();
        defaults.setMaNguoiDung(maNguoiDung);
        if (maNguoiDung > 0) {
            savePreferences(defaults);
            AdminReactPreference persisted = findPreferencesByUser(maNguoiDung);
            if (persisted != null) {
                return persisted;
            }
        }
        return defaults;
    }

    private AdminReactPreference findPreferencesByUser(int maNguoiDung) {
        if (maNguoiDung <= 0) {
            return null;
        }
        String sql = "SELECT TOP 1 MaPreference, MaNguoiDung, ThemeMode, SidebarCollapsed, ActiveTab, "
                   + "ChartTimeRange, CompactMode, AutoRefreshInterval, NgayCapNhat "
                   + "FROM ADMIN_REACT_PREFERENCES WHERE MaNguoiDung = ? ORDER BY MaPreference DESC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, maNguoiDung);
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    AdminReactPreference pref = new AdminReactPreference();
                    pref.setMaPreference(rs.getInt("MaPreference"));
                    pref.setMaNguoiDung(rs.getInt("MaNguoiDung"));
                    pref.setThemeMode(rs.getString("ThemeMode"));
                    pref.setSidebarCollapsed(rs.getBoolean("SidebarCollapsed"));
                    pref.setActiveTab(rs.getString("ActiveTab"));
                    pref.setChartTimeRange(rs.getString("ChartTimeRange"));
                    pref.setCompactMode(rs.getBoolean("CompactMode"));
                    pref.setAutoRefreshInterval(rs.getInt("AutoRefreshInterval"));
                    pref.setNgayCapNhat(rs.getTimestamp("NgayCapNhat"));
                    return pref;
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "findPreferencesByUser failed: " + e.getMessage(), e);
        }
        return null;
    }

    public boolean savePreferences(AdminReactPreference pref) {
        if (pref == null || pref.getMaNguoiDung() <= 0) {
            return false;
        }
        String theme = normalizeNonEmpty(pref.getThemeMode(), "dark", 20);
        String activeTab = normalizeNonEmpty(pref.getActiveTab(), "dashboard", 50);
        String range = normalizeNonEmpty(pref.getChartTimeRange(), "30days", 20);
        int refresh = Math.max(5, Math.min(3600, pref.getAutoRefreshInterval() > 0 ? pref.getAutoRefreshInterval() : 30));

        AdminReactPreference existing = findPreferencesByUser(pref.getMaNguoiDung());
        if (existing == null) {
            String sql = "INSERT INTO ADMIN_REACT_PREFERENCES "
                       + "(MaNguoiDung, ThemeMode, SidebarCollapsed, ActiveTab, ChartTimeRange, CompactMode, AutoRefreshInterval) "
                       + "VALUES (?, ?, ?, ?, ?, ?, ?)";
            try (Connection conn = DBConnection.getConnection();
                 PreparedStatement ps = conn.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {
                ps.setInt(1, pref.getMaNguoiDung());
                ps.setString(2, theme);
                ps.setBoolean(3, pref.isSidebarCollapsed());
                ps.setString(4, activeTab);
                ps.setString(5, range);
                ps.setBoolean(6, pref.isCompactMode());
                ps.setInt(7, refresh);
                if (ps.executeUpdate() > 0) {
                    try (ResultSet keys = ps.getGeneratedKeys()) {
                        if (keys.next()) {
                            pref.setMaPreference(keys.getInt(1));
                        }
                    }
                    return true;
                }
            } catch (Exception e) {
                LOGGER.log(Level.SEVERE, "insert ADMIN_REACT_PREFERENCES failed: " + e.getMessage(), e);
            }
            return false;
        }

        String sql = "UPDATE ADMIN_REACT_PREFERENCES "
                   + "SET ThemeMode = ?, SidebarCollapsed = ?, ActiveTab = ?, ChartTimeRange = ?, "
                   + "CompactMode = ?, AutoRefreshInterval = ?, NgayCapNhat = GETDATE() WHERE MaPreference = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setString(1, theme);
            ps.setBoolean(2, pref.isSidebarCollapsed());
            ps.setString(3, activeTab);
            ps.setString(4, range);
            ps.setBoolean(5, pref.isCompactMode());
            ps.setInt(6, refresh);
            ps.setInt(7, existing.getMaPreference());
            pref.setMaPreference(existing.getMaPreference());
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "update ADMIN_REACT_PREFERENCES failed: " + e.getMessage(), e);
        }
        return false;
    }

    private String normalizeNonEmpty(String raw, String fallback, int maxLen) {
        String val = (raw == null || raw.trim().isEmpty()) ? fallback : raw.trim();
        return val.length() > maxLen ? val.substring(0, maxLen) : val;
    }

    private String truncate(String raw, int maxLen) {
        if (raw == null) {
            return null;
        }
        String trimmed = raw.trim();
        return trimmed.length() > maxLen ? trimmed.substring(0, maxLen) : trimmed;
    }

    public List<AdminReactQuickAction> getOrInitQuickActions(int maNguoiDung) {
        if (maNguoiDung <= 0) {
            return List.of();
        }
        List<AdminReactQuickAction> actions = listQuickActions(maNguoiDung);
        if (actions.isEmpty()) {
            seedDefaultQuickActions(maNguoiDung);
            actions = listQuickActions(maNguoiDung);
        }
        return actions;
    }

    private List<AdminReactQuickAction> listQuickActions(int maNguoiDung) {
        List<AdminReactQuickAction> list = new ArrayList<>();
        String sql = "SELECT MaAction, MaNguoiDung, TieuDeAction, DuongDan, IconClass, ThuTuHienThi, KichHoat, NgayTao "
                   + "FROM ADMIN_REACT_QUICK_ACTIONS WHERE MaNguoiDung = ? ORDER BY ThuTuHienThi ASC, MaAction ASC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, maNguoiDung);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    AdminReactQuickAction action = new AdminReactQuickAction();
                    action.setMaAction(rs.getInt("MaAction"));
                    action.setMaNguoiDung(rs.getInt("MaNguoiDung"));
                    action.setTieuDeAction(rs.getString("TieuDeAction"));
                    action.setDuongDan(rs.getString("DuongDan"));
                    action.setIconClass(rs.getString("IconClass"));
                    action.setThuTuHienThi(rs.getInt("ThuTuHienThi"));
                    action.setKichHoat(rs.getBoolean("KichHoat"));
                    action.setNgayTao(rs.getTimestamp("NgayTao"));
                    list.add(action);
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "listQuickActions failed: " + e.getMessage(), e);
        }
        return list;
    }

    private void seedDefaultQuickActions(int maNguoiDung) {
        Object[][] defaults = {
            {"Xử Lý Đơn Hàng", "/admin/orders", "bi-bag-check-fill", 1},
            {"Quản Lý Sản Phẩm", "/admin/products", "bi-box-seam-fill", 2},
            {"Hộp Thư Liên Hệ", "/admin/contacts", "bi-chat-dots-fill", 3},
            {"Báo Cáo P&L", "/admin/financial-pnl", "bi-graph-up-arrow", 4}
        };
        for (Object[] row : defaults) {
            AdminReactQuickAction item = new AdminReactQuickAction();
            item.setMaNguoiDung(maNguoiDung);
            item.setTieuDeAction((String) row[0]);
            item.setDuongDan((String) row[1]);
            item.setIconClass((String) row[2]);
            item.setThuTuHienThi((Integer) row[3]);
            item.setKichHoat(true);
            createQuickAction(item);
        }
    }

    public boolean createQuickAction(AdminReactQuickAction action) {
        if (action == null || action.getMaNguoiDung() <= 0
                || action.getTieuDeAction() == null || action.getTieuDeAction().trim().isEmpty()
                || action.getDuongDan() == null || action.getDuongDan().trim().isEmpty()) {
            return false;
        }
        String safePath = sanitizeAdminPath(action.getDuongDan());
        if (safePath == null) {
            return false;
        }
        String sql = "INSERT INTO ADMIN_REACT_QUICK_ACTIONS "
                   + "(MaNguoiDung, TieuDeAction, DuongDan, IconClass, ThuTuHienThi, KichHoat) VALUES (?, ?, ?, ?, ?, ?)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {
            ps.setInt(1, action.getMaNguoiDung());
            ps.setString(2, normalizeNonEmpty(action.getTieuDeAction(), "Thao tác", 100));
            ps.setString(3, safePath);
            ps.setString(4, normalizeIconClass(action.getIconClass()));
            ps.setInt(5, Math.max(1, action.getThuTuHienThi()));
            ps.setBoolean(6, action.isKichHoat());
            if (ps.executeUpdate() > 0) {
                try (ResultSet keys = ps.getGeneratedKeys()) {
                    if (keys.next()) {
                        action.setMaAction(keys.getInt(1));
                    }
                }
                return true;
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "createQuickAction failed: " + e.getMessage(), e);
        }
        return false;
    }

    public boolean toggleQuickAction(int maAction, int maNguoiDung, boolean kichHoat) {
        if (maAction <= 0 || maNguoiDung <= 0) {
            return false;
        }
        String sql = "UPDATE ADMIN_REACT_QUICK_ACTIONS SET KichHoat = ? WHERE MaAction = ? AND MaNguoiDung = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setBoolean(1, kichHoat);
            ps.setInt(2, maAction);
            ps.setInt(3, maNguoiDung);
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "toggleQuickAction failed: " + e.getMessage(), e);
        }
        return false;
    }

    public boolean deleteQuickAction(int maAction, int maNguoiDung) {
        if (maAction <= 0 || maNguoiDung <= 0) {
            return false;
        }
        String sql = "DELETE FROM ADMIN_REACT_QUICK_ACTIONS WHERE MaAction = ? AND MaNguoiDung = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, maAction);
            ps.setInt(2, maNguoiDung);
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "deleteQuickAction failed: " + e.getMessage(), e);
        }
        return false;
    }

    private String normalizeIconClass(String icon) {
        String val = (icon == null || icon.trim().isEmpty()) ? "bi-lightning-charge" : icon.trim();
        if (!val.matches("^[a-zA-Z0-9\\s\\-_]+$")) {
            return "bi-lightning-charge";
        }
        return truncate(val, 100);
    }

    private String sanitizeAdminPath(String path) {
        String trimmed = path.trim();
        if (!trimmed.startsWith("/") || trimmed.startsWith("//")) {
            return null;
        }
        return truncate(trimmed, 255);
    }

    public List<AdminReactDashboardWidget> getOrInitDashboardWidgets() {
        List<AdminReactDashboardWidget> widgets = listDashboardWidgets();
        if (widgets.isEmpty()) {
            seedDefaultWidgets();
            widgets = listDashboardWidgets();
        }
        return widgets;
    }

    private List<AdminReactDashboardWidget> listDashboardWidgets() {
        List<AdminReactDashboardWidget> list = new ArrayList<>();
        String sql = "SELECT MaWidget, MaWidgetCode, TenWidget, ViTriCot, ThuTuSapXep, TrangThaiHienThi, NgayTao "
                   + "FROM ADMIN_REACT_DASHBOARD_WIDGET ORDER BY ViTriCot ASC, ThuTuSapXep ASC, MaWidget ASC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {
            while (rs.next()) {
                AdminReactDashboardWidget w = new AdminReactDashboardWidget();
                w.setMaWidget(rs.getInt("MaWidget"));
                w.setMaWidgetCode(rs.getString("MaWidgetCode"));
                w.setTenWidget(rs.getString("TenWidget"));
                w.setViTriCot(rs.getInt("ViTriCot"));
                w.setThuTuSapXep(rs.getInt("ThuTuSapXep"));
                w.setTrangThaiHienThi(rs.getBoolean("TrangThaiHienThi"));
                w.setNgayTao(rs.getTimestamp("NgayTao"));
                list.add(w);
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "listDashboardWidgets failed: " + e.getMessage(), e);
        }
        return list;
    }

    private void seedDefaultWidgets() {
        Object[][] defaults = {
            {"kpi_summary", "Thẻ Chỉ Số KPI Tổng Quan", 1, 1},
            {"revenue_charts", "Biểu Đồ Doanh Thu & Đơn Hàng", 1, 2},
            {"inventory_alerts", "Top Bán Chạy & Tồn Kho Thấp", 2, 3},
            {"customer_crm_orders", "Đơn Hàng Gần Đây & Khách Hàng", 2, 4}
        };
        String sql = "IF NOT EXISTS (SELECT 1 FROM ADMIN_REACT_DASHBOARD_WIDGET WHERE MaWidgetCode = ?) "
                   + "INSERT INTO ADMIN_REACT_DASHBOARD_WIDGET "
                   + "(MaWidgetCode, TenWidget, ViTriCot, ThuTuSapXep, TrangThaiHienThi) VALUES (?, ?, ?, ?, 1)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            for (Object[] row : defaults) {
                String code = (String) row[0];
                ps.setString(1, code);
                ps.setString(2, code);
                ps.setString(3, (String) row[1]);
                ps.setInt(4, (Integer) row[2]);
                ps.setInt(5, (Integer) row[3]);
                ps.executeUpdate();
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "seedDefaultWidgets failed: " + e.getMessage(), e);
        }
    }

    public boolean updateWidgetVisibility(String widgetCode, boolean visible) {
        if (widgetCode == null || widgetCode.trim().isEmpty()) {
            return false;
        }
        String sql = "UPDATE ADMIN_REACT_DASHBOARD_WIDGET SET TrangThaiHienThi = ? WHERE MaWidgetCode = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setBoolean(1, visible);
            ps.setString(2, widgetCode.trim());
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "updateWidgetVisibility failed: " + e.getMessage(), e);
        }
        return false;
    }

    public boolean updateWidgetConfig(String widgetCode, int viTriCot, int thuTuSapXep, boolean visible) {
        if (widgetCode == null || widgetCode.trim().isEmpty()) {
            return false;
        }
        String sql = "UPDATE ADMIN_REACT_DASHBOARD_WIDGET "
                   + "SET ViTriCot = ?, ThuTuSapXep = ?, TrangThaiHienThi = ? WHERE MaWidgetCode = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, Math.max(1, viTriCot));
            ps.setInt(2, Math.max(1, thuTuSapXep));
            ps.setBoolean(3, visible);
            ps.setString(4, widgetCode.trim());
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "updateWidgetConfig failed: " + e.getMessage(), e);
        }
        return false;
    }

    public boolean recordAudit(AdminReactAuditLog log) {
        if (log == null || log.getHanhDong() == null || log.getHanhDong().trim().isEmpty()
                || log.getModule() == null || log.getModule().trim().isEmpty()) {
            return false;
        }
        String sql = "INSERT INTO ADMIN_REACT_AUDIT_LOG "
                   + "(MaNguoiDung, HanhDong, Module, ChiTiet, IpAddress, UserAgent) VALUES (?, ?, ?, ?, ?, ?)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {
            if (log.getMaNguoiDung() != null && log.getMaNguoiDung() > 0) {
                ps.setInt(1, log.getMaNguoiDung());
            } else {
                ps.setNull(1, Types.INTEGER);
            }
            ps.setString(2, normalizeNonEmpty(log.getHanhDong(), "ACTION", 100));
            ps.setString(3, normalizeNonEmpty(log.getModule(), "WORKSPACE", 50));
            ps.setString(4, log.getChiTiet());
            ps.setString(5, truncate(log.getIpAddress(), 50));
            ps.setString(6, truncate(log.getUserAgent(), 255));
            if (ps.executeUpdate() > 0) {
                try (ResultSet keys = ps.getGeneratedKeys()) {
                    if (keys.next()) {
                        log.setMaAudit(keys.getInt(1));
                    }
                }
                return true;
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "recordAudit failed: " + e.getMessage(), e);
        }
        return false;
    }

    public List<AdminReactAuditLog> getRecentAuditLogs(int limit) {
        int safeLimit = Math.max(1, Math.min(100, limit));
        List<AdminReactAuditLog> list = new ArrayList<>();
        String sql = "SELECT TOP (?) a.MaAudit, a.MaNguoiDung, u.HoTen AS TenAdmin, "
                   + "a.HanhDong, a.Module, a.ChiTiet, a.IpAddress, a.UserAgent, a.ThoiGian "
                   + "FROM ADMIN_REACT_AUDIT_LOG a "
                   + "LEFT JOIN NGUOI_DUNG u ON a.MaNguoiDung = u.MaNguoiDung "
                   + "ORDER BY a.ThoiGian DESC, a.MaAudit DESC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, safeLimit);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    AdminReactAuditLog item = new AdminReactAuditLog();
                    item.setMaAudit(rs.getInt("MaAudit"));
                    int uid = rs.getInt("MaNguoiDung");
                    item.setMaNguoiDung(rs.wasNull() ? null : uid);
                    item.setTenAdmin(rs.getString("TenAdmin"));
                    item.setHanhDong(rs.getString("HanhDong"));
                    item.setModule(rs.getString("Module"));
                    item.setChiTiet(rs.getString("ChiTiet"));
                    item.setIpAddress(rs.getString("IpAddress"));
                    item.setUserAgent(rs.getString("UserAgent"));
                    item.setThoiGian(rs.getTimestamp("ThoiGian"));
                    list.add(item);
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "getRecentAuditLogs failed: " + e.getMessage(), e);
        }
        return list;
    }

    public boolean deleteAuditLogById(int maAudit) {
        if (maAudit <= 0) {
            return false;
        }
        String sql = "DELETE FROM ADMIN_REACT_AUDIT_LOG WHERE MaAudit = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, maAudit);
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "deleteAuditLogById failed: " + e.getMessage(), e);
        }
        return false;
    }
}
