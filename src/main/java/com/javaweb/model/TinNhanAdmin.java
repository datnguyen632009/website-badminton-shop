package com.javaweb.model;

import java.sql.Timestamp;

/**
 * Domain model ánh xạ bảng TIN_NHAN_ADMIN (hộp thư trao đổi & phản hồi Admin - Khách hàng).
 */
public class TinNhanAdmin {
    private int maTinNhan;
    private Integer maLienHe;
    private String guiTu;
    private String emailGuiTu;
    private String noiDung;
    private boolean tuAdmin;
    private boolean daDoc;
    private Timestamp ngayGui;

    public TinNhanAdmin() {
    }

    public int getMaTinNhan() {
        return maTinNhan;
    }

    public void setMaTinNhan(int maTinNhan) {
        this.maTinNhan = maTinNhan;
    }

    public Integer getMaLienHe() {
        return maLienHe;
    }

    public void setMaLienHe(Integer maLienHe) {
        this.maLienHe = maLienHe;
    }

    public String getGuiTu() {
        return guiTu;
    }

    public void setGuiTu(String guiTu) {
        this.guiTu = guiTu;
    }

    public String getEmailGuiTu() {
        return emailGuiTu;
    }

    public void setEmailGuiTu(String emailGuiTu) {
        this.emailGuiTu = emailGuiTu;
    }

    public String getNoiDung() {
        return noiDung;
    }

    public void setNoiDung(String noiDung) {
        this.noiDung = noiDung;
    }

    public boolean isTuAdmin() {
        return tuAdmin;
    }

    public void setTuAdmin(boolean tuAdmin) {
        this.tuAdmin = tuAdmin;
    }

    public boolean isDaDoc() {
        return daDoc;
    }

    public void setDaDoc(boolean daDoc) {
        this.daDoc = daDoc;
    }

    public Timestamp getNgayGui() {
        return ngayGui;
    }

    public void setNgayGui(Timestamp ngayGui) {
        this.ngayGui = ngayGui;
    }

    @Override
    public String toString() {
        return String.format("TinNhanAdmin{maTinNhan=%d, maLienHe=%s, guiTu='%s', tuAdmin=%s, daDoc=%s}",
                maTinNhan, maLienHe, guiTu, tuAdmin, daDoc);
    }
}
