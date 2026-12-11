package com.javaweb.dao;

import com.javaweb.connect.DBConnection;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Timestamp;
import java.util.logging.Level;
import java.util.logging.Logger;

public class PasswordResetDAO {
    private static final Logger LOGGER = Logger.getLogger(PasswordResetDAO.class.getName());

    public PasswordResetDAO() {
        ensureTableExists();
    }

    private void ensureTableExists() {
        String sql = "IF OBJECT_ID('PASSWORD_RESET_TOKEN', 'U') IS NULL " +
                     "CREATE TABLE PASSWORD_RESET_TOKEN (" +
                     "    MaToken INT IDENTITY(1,1) PRIMARY KEY," +
                     "    MaNguoiDung INT NOT NULL," +
                     "    TokenHash VARCHAR(255) NOT NULL," +
                     "    ExpiresAt DATETIME NOT NULL," +
                     "    UsedAt DATETIME," +
                     "    CreatedAt DATETIME DEFAULT GETDATE()," +
                     "    FOREIGN KEY (MaNguoiDung) REFERENCES NGUOI_DUNG(MaNguoiDung) ON DELETE CASCADE" +
                     ");";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.executeUpdate();
        } catch (SQLException e) {
            LOGGER.log(Level.WARNING, "ensureTableExists PASSWORD_RESET_TOKEN: " + e.getMessage());
        }
    }

    public boolean createResetToken(int userId, String tokenHash, Timestamp expiresAt) {
        // First invalidate any existing unused tokens for this user
        invalidateUserTokens(userId);

        String sql = "INSERT INTO PASSWORD_RESET_TOKEN (MaNguoiDung, TokenHash, ExpiresAt, CreatedAt) VALUES (?, ?, ?, GETDATE())";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, userId);
            ps.setString(2, tokenHash);
            ps.setTimestamp(3, expiresAt);
            return ps.executeUpdate() > 0;
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "createResetToken error: " + e.getMessage(), e);
            return false;
        }
    }

    public Integer validateAndGetUserId(String tokenHash) {
        String sql = "SELECT MaNguoiDung, ExpiresAt, UsedAt FROM PASSWORD_RESET_TOKEN WHERE TokenHash = ? AND UsedAt IS NULL";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setString(1, tokenHash);
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    Timestamp expiresAt = rs.getTimestamp("ExpiresAt");
                    if (expiresAt != null && expiresAt.after(new Timestamp(System.currentTimeMillis()))) {
                        return rs.getInt("MaNguoiDung");
                    }
                }
            }
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "validateAndGetUserId error: " + e.getMessage(), e);
        }
        return null;
    }

    public boolean markTokenUsed(String tokenHash) {
        String sql = "UPDATE PASSWORD_RESET_TOKEN SET UsedAt = GETDATE() WHERE TokenHash = ? AND UsedAt IS NULL";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setString(1, tokenHash);
            return ps.executeUpdate() > 0;
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "markTokenUsed error: " + e.getMessage(), e);
            return false;
        }
    }

    /**
     * Tiêu thụ token nguyên tử (atomic single-use):
     * Chỉ đánh dấu UsedAt = GETDATE() nếu token chưa từng được sử dụng (UsedAt IS NULL)
     * và còn hạn sử dụng (ExpiresAt > GETDATE()).
     * Trả về userId nếu tiêu thụ thành công đúng 1 lần, hoặc null nếu token đã hết hạn/đã dùng/không hợp lệ.
     */
    public Integer consumeTokenAndGetUserId(String tokenHash) {
        if (tokenHash == null || tokenHash.trim().isEmpty()) {
            return null;
        }
        Integer userId = validateAndGetUserId(tokenHash);
        if (userId == null) {
            return null;
        }

        String sql = "UPDATE PASSWORD_RESET_TOKEN SET UsedAt = GETDATE() WHERE TokenHash = ? AND UsedAt IS NULL AND ExpiresAt > GETDATE()";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setString(1, tokenHash);
            int affected = ps.executeUpdate();
            if (affected == 1) {
                return userId;
            }
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "consumeTokenAndGetUserId error: " + e.getMessage(), e);
        }
        return null;
    }

    public boolean invalidateUserTokens(int userId) {
        String sql = "UPDATE PASSWORD_RESET_TOKEN SET UsedAt = GETDATE() WHERE MaNguoiDung = ? AND UsedAt IS NULL";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, userId);
            ps.executeUpdate();
            return true;
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "invalidateUserTokens error: " + e.getMessage(), e);
            return false;
        }
    }

    public java.util.List<String[]> getRecentTokensSummary(int limit) {
        java.util.List<String[]> list = new java.util.ArrayList<>();
        String sql = "SELECT TOP (?) MaToken, MaNguoiDung, LEFT(TokenHash, 8) AS HashPrefix, ExpiresAt, UsedAt, CreatedAt " +
                     "FROM PASSWORD_RESET_TOKEN ORDER BY MaToken DESC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, Math.max(1, Math.min(limit, 100)));
            try (ResultSet rs = ps.executeQuery()) {
                Timestamp now = new Timestamp(System.currentTimeMillis());
                while (rs.next()) {
                    Timestamp exp = rs.getTimestamp("ExpiresAt");
                    Timestamp used = rs.getTimestamp("UsedAt");
                    String state = used != null ? "ĐÃ SỬ DỤNG" : (exp != null && exp.before(now) ? "HẾT HẠN" : "CÒN HIỆU LỰC");
                    list.add(new String[] {
                            String.valueOf(rs.getInt("MaToken")),
                            String.valueOf(rs.getInt("MaNguoiDung")),
                            rs.getString("HashPrefix") + "...",
                            state,
                            exp != null ? exp.toString() : "",
                            rs.getTimestamp("CreatedAt") != null ? rs.getTimestamp("CreatedAt").toString() : ""
                    });
                }
            }
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "getRecentTokensSummary error: " + e.getMessage(), e);
        }
        return list;
    }

    public int purgeExpiredTokens() {
        String sql = "DELETE FROM PASSWORD_RESET_TOKEN WHERE UsedAt IS NOT NULL OR ExpiresAt < GETDATE()";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            return ps.executeUpdate();
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "purgeExpiredTokens error: " + e.getMessage(), e);
            return 0;
        }
    }
}
