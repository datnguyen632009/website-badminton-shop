package com.javaweb.model;

import java.sql.Timestamp;

/**
 * Domain model ánh xạ bảng ADMIN_REACT_AUDIT_LOG (nhật ký kiểm toán thao tác quản trị).
 */
public class AdminReactAuditLog {
    private int maAudit;
    private Integer maNguoiDung;
    private String tenAdmin;
    private String hanhDong;
    private String module;
    private String chiTiet;
    private String ipAddress;
    private String userAgent;
    private Timestamp thoiGian;

    public AdminReactAuditLog() {
    }

    public int getMaAudit() {
        return maAudit;
    }

    public void setMaAudit(int maAudit) {
        this.maAudit = maAudit;
    }

    public Integer getMaNguoiDung() {
        return maNguoiDung;
    }

    public void setMaNguoiDung(Integer maNguoiDung) {
        this.maNguoiDung = maNguoiDung;
    }

    public String getTenAdmin() {
        return tenAdmin;
    }

    public void setTenAdmin(String tenAdmin) {
        this.tenAdmin = tenAdmin;
    }

    public String getHanhDong() {
        return hanhDong;
    }

    public void setHanhDong(String hanhDong) {
        this.hanhDong = hanhDong;
    }

    public String getModule() {
        return module;
    }

    public void setModule(String module) {
        this.module = module;
    }

    public String getChiTiet() {
        return chiTiet;
    }

    public void setChiTiet(String chiTiet) {
        this.chiTiet = chiTiet;
    }

    public String getIpAddress() {
        return ipAddress;
    }

    public void setIpAddress(String ipAddress) {
        this.ipAddress = ipAddress;
    }

    public String getUserAgent() {
        return userAgent;
    }

    public void setUserAgent(String userAgent) {
        this.userAgent = userAgent;
    }

    public Timestamp getThoiGian() {
        return thoiGian;
    }

    public void setThoiGian(Timestamp thoiGian) {
        this.thoiGian = thoiGian;
    }

    @Override
    public String toString() {
        return String.format("AdminReactAuditLog{maAudit=%d, maNguoiDung=%s, module='%s', hanhDong='%s', thoiGian=%s}",
                maAudit, maNguoiDung, module, hanhDong, thoiGian);
    }
}
