package com.javaweb.dao;

import com.javaweb.connect.DBConnection;
import com.javaweb.model.TinNhanAdmin;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
import java.sql.Types;
import java.util.ArrayList;
import java.util.Collection;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.logging.Level;
import java.util.logging.Logger;

/**
 * DAO thao tác với bảng TIN_NHAN_ADMIN (hội thoại liên hệ Admin ↔ Khách hàng).
 */
public class TinNhanAdminDAO {
    private static final Logger LOGGER = Logger.getLogger(TinNhanAdminDAO.class.getName());

    private TinNhanAdmin mapRow(ResultSet rs) throws SQLException {
        TinNhanAdmin msg = new TinNhanAdmin();
        msg.setMaTinNhan(rs.getInt("MaTinNhan"));
        int lienHeId = rs.getInt("MaLienHe");
        msg.setMaLienHe(rs.wasNull() ? null : lienHeId);
        msg.setGuiTu(rs.getString("GuiTu"));
        msg.setEmailGuiTu(rs.getString("EmailGuiTu"));
        msg.setNoiDung(rs.getString("NoiDung"));
        msg.setTuAdmin(rs.getBoolean("TuAdmin"));
        msg.setDaDoc(rs.getBoolean("DaDoc"));
        msg.setNgayGui(rs.getTimestamp("NgayGui"));
        return msg;
    }

    /** Thêm mới một tin nhắn vào TIN_NHAN_ADMIN và trả về true nếu thành công. */
    public boolean insertMessage(TinNhanAdmin msg) {
        if (msg == null || msg.getGuiTu() == null || msg.getEmailGuiTu() == null || msg.getNoiDung() == null) {
            return false;
        }
        String sql = "INSERT INTO TIN_NHAN_ADMIN (MaLienHe, GuiTu, EmailGuiTu, NoiDung, TuAdmin, DaDoc) "
                   + "VALUES (?, ?, ?, ?, ?, ?)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {
            if (msg.getMaLienHe() != null && msg.getMaLienHe() > 0) {
                ps.setInt(1, msg.getMaLienHe());
            } else {
                ps.setNull(1, Types.INTEGER);
            }
            ps.setString(2, msg.getGuiTu().trim());
            ps.setString(3, msg.getEmailGuiTu().trim());
            ps.setString(4, msg.getNoiDung().trim());
            ps.setBoolean(5, msg.isTuAdmin());
            ps.setBoolean(6, msg.isDaDoc());

            int affected = ps.executeUpdate();
            if (affected > 0) {
                try (ResultSet keys = ps.getGeneratedKeys()) {
                    if (keys.next()) {
                        msg.setMaTinNhan(keys.getInt(1));
                    }
                }
                return true;
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "insertMessage failed: " + e.getMessage(), e);
        }
        return false;
    }

    /** Lấy lịch sử tin nhắn thuộc về một yêu cầu liên hệ (sắp xếp theo thời gian tăng dần). */
    public List<TinNhanAdmin> getMessagesByContactId(int maLienHe) {
        if (maLienHe <= 0) {
            return Collections.emptyList();
        }
        List<TinNhanAdmin> list = new ArrayList<>();
        String sql = "SELECT MaTinNhan, MaLienHe, GuiTu, EmailGuiTu, NoiDung, TuAdmin, DaDoc, NgayGui "
                   + "FROM TIN_NHAN_ADMIN WHERE MaLienHe = ? ORDER BY NgayGui ASC, MaTinNhan ASC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, maLienHe);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    list.add(mapRow(rs));
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "getMessagesByContactId failed: " + e.getMessage(), e);
        }
        return list;
    }

    /** Nạp toàn bộ hội thoại cho danh sách MaLienHe trong 1 truy vấn duy nhất (chống N+1). */
    public Map<Integer, List<TinNhanAdmin>> getMessagesByContactIds(Collection<Integer> contactIds) {
        Map<Integer, List<TinNhanAdmin>> grouped = new LinkedHashMap<>();
        if (contactIds == null || contactIds.isEmpty()) {
            return grouped;
        }
        List<Integer> validIds = new ArrayList<>();
        for (Integer id : contactIds) {
            if (id != null && id > 0) {
                validIds.add(id);
                grouped.putIfAbsent(id, new ArrayList<>());
            }
        }
        if (validIds.isEmpty()) {
            return grouped;
        }

        String placeholders = String.join(",", Collections.nCopies(validIds.size(), "?"));
        String sql = "SELECT MaTinNhan, MaLienHe, GuiTu, EmailGuiTu, NoiDung, TuAdmin, DaDoc, NgayGui "
                   + "FROM TIN_NHAN_ADMIN WHERE MaLienHe IN (" + placeholders + ") "
                   + "ORDER BY NgayGui ASC, MaTinNhan ASC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            for (int i = 0; i < validIds.size(); i++) {
                ps.setInt(i + 1, validIds.get(i));
            }
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    TinNhanAdmin msg = mapRow(rs);
                    if (msg.getMaLienHe() != null) {
                        grouped.computeIfAbsent(msg.getMaLienHe(), k -> new ArrayList<>()).add(msg);
                    }
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "getMessagesByContactIds failed: " + e.getMessage(), e);
        }
        return grouped;
    }

    /** Lấy các tin nhắn gần nhất cho React Admin Hub. */
    public List<TinNhanAdmin> getRecentMessages(int limit) {
        int safeLimit = Math.max(1, Math.min(100, limit));
        List<TinNhanAdmin> list = new ArrayList<>();
        String sql = "SELECT TOP (?) MaTinNhan, MaLienHe, GuiTu, EmailGuiTu, NoiDung, TuAdmin, DaDoc, NgayGui "
                   + "FROM TIN_NHAN_ADMIN ORDER BY NgayGui DESC, MaTinNhan DESC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, safeLimit);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    list.add(mapRow(rs));
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "getRecentMessages failed: " + e.getMessage(), e);
        }
        return list;
    }

    /** Đánh dấu tất cả tin nhắn khách hàng trong một liên hệ là đã đọc. */
    public boolean markConversationAsRead(int maLienHe) {
        if (maLienHe <= 0) {
            return false;
        }
        String sql = "UPDATE TIN_NHAN_ADMIN SET DaDoc = 1 WHERE MaLienHe = ? AND TuAdmin = 0 AND DaDoc = 0";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, maLienHe);
            ps.executeUpdate();
            return true;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "markConversationAsRead failed: " + e.getMessage(), e);
        }
        return false;
    }

    /** Xóa 1 bản ghi tin nhắn theo ID (phục vụ dọn dẹp kiểm thử). */
    public boolean deleteMessageById(int maTinNhan) {
        if (maTinNhan <= 0) {
            return false;
        }
        String sql = "DELETE FROM TIN_NHAN_ADMIN WHERE MaTinNhan = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, maTinNhan);
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "deleteMessageById failed: " + e.getMessage(), e);
        }
        return false;
    }
}
