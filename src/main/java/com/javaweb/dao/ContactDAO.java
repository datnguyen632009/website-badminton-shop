package com.javaweb.dao;
import java.util.logging.Level;
import java.util.logging.Logger;

import com.javaweb.connect.DBConnection;
import com.javaweb.model.LienHe;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.Statement;
import java.util.ArrayList;
import java.util.List;

public class ContactDAO {
    private static final Logger LOGGER = Logger.getLogger(ContactDAO.class.getName());


    /** Thêm yêu cầu liên hệ mới từ khách hàng */
    public boolean insertContact(LienHe lienHe) {
        return insertContactAndReturnId(lienHe) > 0;
    }

    /** Thêm yêu cầu liên hệ mới và trả về MaLienHe vừa tạo (-1 nếu thất bại). */
    public int insertContactAndReturnId(LienHe lienHe) {
        String query = "INSERT INTO LIEN_HE (HoTen, SoDienThoai, Email, ChuDeCanHoTro, NoiDungChiTiet) VALUES (?, ?, ?, ?, ?)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query, Statement.RETURN_GENERATED_KEYS)) {
            ps.setString(1, lienHe.getHoTen());
            ps.setString(2, lienHe.getSoDienThoai());
            ps.setString(3, lienHe.getEmail());
            ps.setString(4, lienHe.getChuDeCanHoTro());
            ps.setString(5, lienHe.getNoiDungChiTiet());
            int affected = ps.executeUpdate();
            if (affected > 0) {
                try (ResultSet keys = ps.getGeneratedKeys()) {
                    if (keys.next()) {
                        int generatedId = keys.getInt(1);
                        lienHe.setMaLienHe(generatedId);
                        return generatedId;
                    }
                }
                return 1;
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return -1;
    }

    /** Lấy danh sách toàn bộ liên hệ */
    public List<LienHe> getAllContacts() {
        List<LienHe> list = new ArrayList<>();
        String query = "SELECT MaLienHe, HoTen, SoDienThoai, Email, ChuDeCanHoTro, NoiDungChiTiet, TrangThai, NgayTao " +
                       "FROM LIEN_HE ORDER BY NgayTao DESC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query);
             ResultSet rs = ps.executeQuery()) {
            while (rs.next()) {
                LienHe lh = new LienHe();
                lh.setMaLienHe(rs.getInt("MaLienHe"));
                lh.setHoTen(rs.getString("HoTen"));
                lh.setSoDienThoai(rs.getString("SoDienThoai"));
                lh.setEmail(rs.getString("Email"));
                lh.setChuDeCanHoTro(rs.getString("ChuDeCanHoTro"));
                lh.setNoiDungChiTiet(rs.getString("NoiDungChiTiet"));
                lh.setTrangThai(rs.getBoolean("TrangThai"));
                lh.setNgayTao(rs.getTimestamp("NgayTao"));
                list.add(lh);
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return list;
    }

    /** Lấy thông tin liên hệ theo mã */
    public LienHe getContactById(int maLienHe) {
        String query = "SELECT MaLienHe, HoTen, SoDienThoai, Email, ChuDeCanHoTro, NoiDungChiTiet, TrangThai, NgayTao " +
                       "FROM LIEN_HE WHERE MaLienHe = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query)) {
            ps.setInt(1, maLienHe);
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    LienHe lh = new LienHe();
                    lh.setMaLienHe(rs.getInt("MaLienHe"));
                    lh.setHoTen(rs.getString("HoTen"));
                    lh.setSoDienThoai(rs.getString("SoDienThoai"));
                    lh.setEmail(rs.getString("Email"));
                    lh.setChuDeCanHoTro(rs.getString("ChuDeCanHoTro"));
                    lh.setNoiDungChiTiet(rs.getString("NoiDungChiTiet"));
                    lh.setTrangThai(rs.getBoolean("TrangThai"));
                    lh.setNgayTao(rs.getTimestamp("NgayTao"));
                    return lh;
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return null;
    }

    /** Cập nhật trạng thái xử lý liên hệ */
    public boolean updateContactStatus(int maLienHe, boolean trangThai) {
        String query = "UPDATE LIEN_HE SET TrangThai = ? WHERE MaLienHe = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query)) {
            ps.setBoolean(1, trangThai);
            ps.setInt(2, maLienHe);
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return false;
    }

    /** Xóa liên hệ theo mã */
    public boolean deleteContact(int maLienHe) {
        String query = "DELETE FROM LIEN_HE WHERE MaLienHe = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query)) {
            ps.setInt(1, maLienHe);
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return false;
    }
}
