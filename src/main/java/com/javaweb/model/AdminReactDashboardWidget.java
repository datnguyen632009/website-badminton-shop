package com.javaweb.model;

import java.sql.Timestamp;

/**
 * Domain model ánh xạ bảng ADMIN_REACT_DASHBOARD_WIDGET (cấu hình widget trên Admin Dashboard).
 */
public class AdminReactDashboardWidget {
    private int maWidget;
    private String maWidgetCode;
    private String tenWidget;
    private int viTriCot = 1;
    private int thuTuSapXep = 1;
    private boolean trangThaiHienThi = true;
    private Timestamp ngayTao;

    public AdminReactDashboardWidget() {
    }

    public int getMaWidget() {
        return maWidget;
    }

    public void setMaWidget(int maWidget) {
        this.maWidget = maWidget;
    }

    public String getMaWidgetCode() {
        return maWidgetCode;
    }

    public void setMaWidgetCode(String maWidgetCode) {
        this.maWidgetCode = maWidgetCode;
    }

    public String getTenWidget() {
        return tenWidget;
    }

    public void setTenWidget(String tenWidget) {
        this.tenWidget = tenWidget;
    }

    public int getViTriCot() {
        return viTriCot;
    }

    public void setViTriCot(int viTriCot) {
        this.viTriCot = viTriCot;
    }

    public int getThuTuSapXep() {
        return thuTuSapXep;
    }

    public void setThuTuSapXep(int thuTuSapXep) {
        this.thuTuSapXep = thuTuSapXep;
    }

    public boolean isTrangThaiHienThi() {
        return trangThaiHienThi;
    }

    public void setTrangThaiHienThi(boolean trangThaiHienThi) {
        this.trangThaiHienThi = trangThaiHienThi;
    }

    public Timestamp getNgayTao() {
        return ngayTao;
    }

    public void setNgayTao(Timestamp ngayTao) {
        this.ngayTao = ngayTao;
    }

    @Override
    public String toString() {
        return String.format("AdminReactDashboardWidget{maWidget=%d, code='%s', tenWidget='%s', col=%d, order=%d, visible=%s}",
                maWidget, maWidgetCode, tenWidget, viTriCot, thuTuSapXep, trangThaiHienThi);
    }
}
