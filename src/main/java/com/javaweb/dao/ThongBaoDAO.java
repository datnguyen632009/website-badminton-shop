package com.javaweb.dao;

import com.javaweb.connect.DBConnection;
import com.javaweb.model.ThongBao;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.ArrayList;
import java.util.Collection;
import java.util.Collections;
import java.util.HashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.logging.Level;
import java.util.logging.Logger;

public class ThongBaoDAO {
    private static final Logger LOGGER = Logger.getLogger(ThongBaoDAO.class.getName());

    public ThongBaoDAO() {
        ensureTableExists();
    }

    private void ensureTableExists() {
        String sql = "IF OBJECT_ID('THONG_BAO', 'U') IS NULL " +
                     "CREATE TABLE THONG_BAO (" +
                     "    MaThongBao INT IDENTITY(1,1) PRIMARY KEY," +
                     "    MaNguoiDung INT NOT NULL," +
                     "    TieuDe NVARCHAR(200) NOT NULL," +
                     "    NoiDung NVARCHAR(MAX) NOT NULL," +
                     "    LoaiThongBao NVARCHAR(50) DEFAULT 'ORDER'," +
                     "    LienKet VARCHAR(500)," +
                     "    DaDoc BIT DEFAULT 0," +
                     "    NgayTao DATETIME DEFAULT GETDATE()," +
                     "    FOREIGN KEY (MaNguoiDung) REFERENCES NGUOI_DUNG(MaNguoiDung) ON DELETE CASCADE" +
                     ");";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.executeUpdate();
        } catch (SQLException e) {
            LOGGER.log(Level.WARNING, "ensureTableExists THONG_BAO: " + e.getMessage());
        }
    }

    public boolean insertNotification(ThongBao tb) {
        if (tb == null || tb.getMaNguoiDung() <= 0 || tb.getTieuDe() == null || tb.getNoiDung() == null) {
            return false;
        }
        String loai = tb.getLoaiThongBao() != null ? tb.getLoaiThongBao() : "ORDER";
        try (Connection conn = DBConnection.getConnection()) {
            Integer recentTriggerId = findRecentMatchingNotificationId(conn, tb, loai);
            if (recentTriggerId != null) {
                String updateSql = "UPDATE THONG_BAO SET TieuDe = ?, NoiDung = ?, LoaiThongBao = ?, LienKet = ? WHERE MaThongBao = ?";
                try (PreparedStatement ups = conn.prepareStatement(updateSql)) {
                    ups.setString(1, tb.getTieuDe());
                    ups.setString(2 , tb.getNoiDung());
                    ups.setString(3, loai);
                    ups.setString(4, tb.getLienKet());
                    ups.setInt(5, recentTriggerId);
                    if (ups.executeUpdate() > 0) {
                        return true;
                    }
                }
            }
            String sql = "INSERT INTO THONG_BAO (MaNguoiDung, TieuDe, NoiDung, LoaiThongBao, LienKet, DaDoc, NgayTao) " +
                         "VALUES (?, ?, ?, ?, ?, 0, GETDATE())";
            try (PreparedStatement ps = conn.prepareStatement(sql)) {
                ps.setInt(1, tb.getMaNguoiDung());
                ps.setString(2, tb.getTieuDe());
                ps.setString(3, tb.getNoiDung());
                ps.setString(4, loai);
                ps.setString(5, tb.getLienKet());
                return ps.executeUpdate() > 0;
            }
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "insertNotification error: " + e.getMessage(), e);
            return false;
        }
    }

    /**
     * Tránh tạo bản ghi trùng lặp khi SQL Trigger vừa chèn thông báo cho cùng sự kiện trong vài giây trước đó,
     * đồng thời cập nhật nội dung chi tiết & LienKet có contextPath từ Servlet vào bản ghi trigger.
     */
    private Integer findRecentMatchingNotificationId(Connection conn, ThongBao incoming, String incomingType) {
        String link = incoming.getLienKet();
        if (link == null || link.trim().isEmpty()) {
            return null;
        }
        String sql = "SELECT TOP 1 MaThongBao, TieuDe, LoaiThongBao, LienKet " +
                     "FROM THONG_BAO " +
                     "WHERE MaNguoiDung = ? " +
                     "  AND LienKet IS NOT NULL AND LEN(LienKet) > 1 " +
                     "  AND ? LIKE '%' + LienKet " +
                     "  AND ABS(DATEDIFF(SECOND, NgayTao, GETDATE())) <= 10 " +
                     "ORDER BY MaThongBao DESC";
        try (PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, incoming.getMaNguoiDung());
            ps.setString(2, link.trim());
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    String existingType = rs.getString("LoaiThongBao");
                    String existingTitle = rs.getString("TieuDe");
                    if (!isCompatibleCategory(existingType, incomingType)) {
                        return null;
                    }
                    String incRef = extractEntityRef(incoming.getTieuDe());
                    String extRef = extractEntityRef(existingTitle);
                    if (incRef != null && extRef != null && !incRef.equalsIgnoreCase(extRef)) {
                        return null;
                    }
                    return rs.getInt("MaThongBao");
                }
            }
        } catch (SQLException e) {
            LOGGER.log(Level.FINE, "findRecentMatchingNotificationId skipped: " + e.getMessage());
        }
        return null;
    }

    private boolean isCompatibleCategory(String existingType, String incomingType) {
        if (existingType == null || incomingType == null) return true;
        if (existingType.equalsIgnoreCase(incomingType)) return true;
        if (existingType.startsWith("STRINGING") && (incomingType.startsWith("STRINGING") || "PAYMENT_SUCCESS".equalsIgnoreCase(incomingType))) {
            return true;
        }
        return ("WARRANTY".equalsIgnoreCase(existingType) || "ADMIN_ALERT".equalsIgnoreCase(existingType))
                && ("WARRANTY".equalsIgnoreCase(incomingType) || "ADMIN_ALERT".equalsIgnoreCase(incomingType));
    }

    private String extractEntityRef(String title) {
        if (title == null) return null;
        java.util.regex.Matcher m = java.util.regex.Pattern.compile("#(?:DV-)?(\\d+)").matcher(title);
        return m.find() ? m.group(1) : null;
    }

    /**
     * Gửi thông báo thật đến toàn bộ danh sách quản trị viên đang hoạt động.
     */
    public int notifyAdmins(List<com.javaweb.model.NguoiDung> adminUsers, String loaiThongBao, String tieuDe, String noiDung, String lienKet) {
        if (adminUsers == null || adminUsers.isEmpty()) {
            return 0;
        }
        int sent = 0;
        for (com.javaweb.model.NguoiDung admin : adminUsers) {
            if (admin == null || admin.getMaNguoiDung() <= 0) continue;
            ThongBao adminTb = new ThongBao();
            adminTb.setMaNguoiDung(admin.getMaNguoiDung());
            adminTb.setLoaiThongBao(loaiThongBao);
            adminTb.setTieuDe(tieuDe);
            adminTb.setNoiDung(noiDung);
            adminTb.setLienKet(lienKet);
            if (insertNotification(adminTb)) {
                sent++;
            }
        }
        return sent;
    }

    private ThongBao mapNotification(ResultSet rs) throws SQLException {
        ThongBao tb = new ThongBao();
        tb.setMaThongBao(rs.getInt("MaThongBao"));
        tb.setMaNguoiDung(rs.getInt("MaNguoiDung"));
        tb.setTieuDe(rs.getString("TieuDe"));
        tb.setNoiDung(rs.getString("NoiDung"));
        tb.setLoaiThongBao(rs.getString("LoaiThongBao"));
        tb.setLienKet(rs.getString("LienKet"));
        tb.setDaDoc(rs.getBoolean("DaDoc"));
        tb.setNgayTao(rs.getTimestamp("NgayTao"));
        return tb;
    }

    public List<ThongBao> getNotificationsByUserId(int userId) {
        List<ThongBao> list = new ArrayList<>();
        String sql = "SELECT MaThongBao, MaNguoiDung, TieuDe, NoiDung, LoaiThongBao, LienKet, DaDoc, NgayTao " +
                     "FROM THONG_BAO WHERE MaNguoiDung = ? ORDER BY NgayTao DESC, MaThongBao DESC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, userId);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    list.add(mapNotification(rs));
                }
            }
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "getNotificationsByUserId error: " + e.getMessage(), e);
        }
        return list;
    }

    public List<ThongBao> getRecentNotifications(int userId, int limit) {
        List<ThongBao> list = new ArrayList<>();
        String sql = "SELECT TOP (?) * FROM THONG_BAO WHERE MaNguoiDung = ? ORDER BY NgayTao DESC, MaThongBao DESC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, limit);
            ps.setInt(2, userId);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    list.add(mapNotification(rs));
                }
            }
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "getRecentNotifications error: " + e.getMessage(), e);
        }
        return list;
    }

    /**
     * Lấy thông báo bảo mật (SECURITY) chưa đọc mới nhất có chứa mật khẩu cấp lại cho tài khoản.
     */
    public ThongBao getLatestUnreadPasswordResetNotification(int userId) {
        String sql = "SELECT TOP 1 MaThongBao, MaNguoiDung, TieuDe, NoiDung, LoaiThongBao, LienKet, DaDoc, NgayTao " +
                     "FROM THONG_BAO " +
                     "WHERE MaNguoiDung = ? AND LoaiThongBao = 'SECURITY' AND DaDoc = 0 " +
                     "AND NoiDung LIKE N'%Mật khẩu mới%' " +
                     "ORDER BY NgayTao DESC, MaThongBao DESC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, userId);
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    return mapNotification(rs);
                }
            }
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "getLatestUnreadPasswordResetNotification error: " + e.getMessage(), e);
        }
        return null;
    }

    /**
     * Lấy thông báo bảo mật (SECURITY) cấp lại mật khẩu mới nhất theo từng userId (bất kể đã đọc hay chưa)
     * để đồng bộ tham chiếu mật khẩu cho danh sách quản trị viên mà không gây lỗi N+1.
     */
    public Map<Integer, ThongBao> getLatestPasswordResetNotificationsByUserIds(Collection<Integer> userIds) {
        if (userIds == null || userIds.isEmpty()) {
            return Collections.emptyMap();
        }
        Set<Integer> validIds = new LinkedHashSet<>();
        for (Integer id : userIds) {
            if (id != null && id > 0) {
                validIds.add(id);
            }
        }
        if (validIds.isEmpty()) {
            return Collections.emptyMap();
        }

        List<Integer> orderedIds = new ArrayList<>(validIds);
        String placeholders = String.join(", ", Collections.nCopies(orderedIds.size(), "?"));
        String sql = "SELECT MaThongBao, MaNguoiDung, TieuDe, NoiDung, LoaiThongBao, LienKet, DaDoc, NgayTao " +
                     "FROM THONG_BAO " +
                     "WHERE MaNguoiDung IN (" + placeholders + ") " +
                     "AND LoaiThongBao = 'SECURITY' " +
                     "AND NoiDung LIKE N'%Mật khẩu mới%' " +
                     "ORDER BY NgayTao DESC, MaThongBao DESC";

        Map<Integer, ThongBao> latestByUser = new HashMap<>();
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            for (int i = 0; i < orderedIds.size(); i++) {
                ps.setInt(i + 1, orderedIds.get(i));
            }
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    ThongBao tb = mapNotification(rs);
                    latestByUser.putIfAbsent(tb.getMaNguoiDung(), tb);
                }
            }
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "getLatestPasswordResetNotificationsByUserIds error: " + e.getMessage(), e);
        }
        return latestByUser;
    }

    public int getUnreadCount(int userId) {
        String sql = "SELECT COUNT(*) FROM THONG_BAO WHERE MaNguoiDung = ? AND DaDoc = 0";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, userId);
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    return rs.getInt(1);
                }
            }
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "getUnreadCount error: " + e.getMessage(), e);
        }
        return 0;
    }

    public boolean markAsRead(int notificationId, int userId) {
        String sql = "UPDATE THONG_BAO SET DaDoc = 1 WHERE MaThongBao = ? AND MaNguoiDung = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, notificationId);
            ps.setInt(2, userId);
            return ps.executeUpdate() > 0;
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "markAsRead error: " + e.getMessage(), e);
            return false;
        }
    }

    public boolean markAllAsRead(int userId) {
        String sql = "UPDATE THONG_BAO SET DaDoc = 1 WHERE MaNguoiDung = ? AND DaDoc = 0";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, userId);
            return ps.executeUpdate() > 0;
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "markAllAsRead error: " + e.getMessage(), e);
            return false;
        }
    }

    public boolean deleteNotification(int notificationId, int userId) {
        String sql = "DELETE FROM THONG_BAO WHERE MaThongBao = ? AND MaNguoiDung = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, notificationId);
            ps.setInt(2, userId);
            return ps.executeUpdate() > 0;
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "deleteNotification error: " + e.getMessage(), e);
            return false;
        }
    }

    /**
     * Xóa thông báo phát sinh từ dữ liệu kiểm thử theo từ khóa định danh hẹp (ít nhất 4 ký tự).
     */
    public int deleteByTitleKeyword(String keyword) {
        if (keyword == null || keyword.trim().length() < 4) {
            return 0;
        }
        String sql = "DELETE FROM THONG_BAO WHERE TieuDe LIKE ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setString(1, "%" + keyword.trim() + "%");
            return ps.executeUpdate();
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "deleteByTitleKeyword error: " + e.getMessage(), e);
            return 0;
        }
    }
}
