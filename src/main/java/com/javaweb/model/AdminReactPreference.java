package com.javaweb.model;

import java.sql.Timestamp;

/**
 * Domain model ánh xạ bảng ADMIN_REACT_PREFERENCES (tùy chọn giao diện Admin Workspace).
 */
public class AdminReactPreference {
    private int maPreference;
    private int maNguoiDung;
    private String themeMode = "dark";
    private boolean sidebarCollapsed;
    private String activeTab = "dashboard";
    private String chartTimeRange = "30days";
    private boolean compactMode;
    private int autoRefreshInterval = 30;
    private Timestamp ngayCapNhat;

    public AdminReactPreference() {
    }

    public int getMaPreference() {
        return maPreference;
    }

    public void setMaPreference(int maPreference) {
        this.maPreference = maPreference;
    }

    public int getMaNguoiDung() {
        return maNguoiDung;
    }

    public void setMaNguoiDung(int maNguoiDung) {
        this.maNguoiDung = maNguoiDung;
    }

    public String getThemeMode() {
        return themeMode;
    }

    public void setThemeMode(String themeMode) {
        this.themeMode = themeMode;
    }

    public boolean isSidebarCollapsed() {
        return sidebarCollapsed;
    }

    public void setSidebarCollapsed(boolean sidebarCollapsed) {
        this.sidebarCollapsed = sidebarCollapsed;
    }

    public String getActiveTab() {
        return activeTab;
    }

    public void setActiveTab(String activeTab) {
        this.activeTab = activeTab;
    }

    public String getChartTimeRange() {
        return chartTimeRange;
    }

    public void setChartTimeRange(String chartTimeRange) {
        this.chartTimeRange = chartTimeRange;
    }

    public boolean isCompactMode() {
        return compactMode;
    }

    public void setCompactMode(boolean compactMode) {
        this.compactMode = compactMode;
    }

    public int getAutoRefreshInterval() {
        return autoRefreshInterval;
    }

    public void setAutoRefreshInterval(int autoRefreshInterval) {
        this.autoRefreshInterval = autoRefreshInterval;
    }

    public Timestamp getNgayCapNhat() {
        return ngayCapNhat;
    }

    public void setNgayCapNhat(Timestamp ngayCapNhat) {
        this.ngayCapNhat = ngayCapNhat;
    }

    @Override
    public String toString() {
        return String.format("AdminReactPreference{maPreference=%d, maNguoiDung=%d, theme='%s', tab='%s', range='%s', compact=%s}",
                maPreference, maNguoiDung, themeMode, activeTab, chartTimeRange, compactMode);
    }
}
