package com.javaweb.model;

import java.sql.Timestamp;

/**
 * Domain model ánh xạ bảng ADMIN_REACT_QUICK_ACTIONS (lối tắt thao tác nhanh của Admin).
 */
public class AdminReactQuickAction {
    private int maAction;
    private int maNguoiDung;
    private String tieuDeAction;
    private String duongDan;
    private String iconClass = "bi-lightning-charge";
    private int thuTuHienThi = 1;
    private boolean kichHoat = true;
    private Timestamp ngayTao;

    public AdminReactQuickAction() {
    }

    public int getMaAction() {
        return maAction;
    }

    public void setMaAction(int maAction) {
        this.maAction = maAction;
    }

    public int getMaNguoiDung() {
        return maNguoiDung;
    }

    public void setMaNguoiDung(int maNguoiDung) {
        this.maNguoiDung = maNguoiDung;
    }

    public String getTieuDeAction() {
        return tieuDeAction;
    }

    public void setTieuDeAction(String tieuDeAction) {
        this.tieuDeAction = tieuDeAction;
    }

    public String getDuongDan() {
        return duongDan;
    }

    public void setDuongDan(String duongDan) {
        this.duongDan = duongDan;
    }

    public String getIconClass() {
        return iconClass;
    }

    public void setIconClass(String iconClass) {
        this.iconClass = iconClass;
    }

    public int getThuTuHienThi() {
        return thuTuHienThi;
    }

    public void setThuTuHienThi(int thuTuHienThi) {
        this.thuTuHienThi = thuTuHienThi;
    }

    public boolean isKichHoat() {
        return kichHoat;
    }

    public void setKichHoat(boolean kichHoat) {
        this.kichHoat = kichHoat;
    }

    public Timestamp getNgayTao() {
        return ngayTao;
    }

    public void setNgayTao(Timestamp ngayTao) {
        this.ngayTao = ngayTao;
    }

    @Override
    public String toString() {
        return String.format("AdminReactQuickAction{maAction=%d, maNguoiDung=%d, title='%s', path='%s', active=%s}",
                maAction, maNguoiDung, tieuDeAction, duongDan, kichHoat);
    }
}
