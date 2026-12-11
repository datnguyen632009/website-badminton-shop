package com.javaweb.dao;
import java.util.logging.Level;
import java.util.logging.Logger;

import com.javaweb.connect.DBConnection;
import com.javaweb.model.ThanhToan;

import java.sql.*;
import java.util.ArrayList;
import java.util.List;

/**
 * DAO cho bảng THANH_TOAN - quản lý lịch sử giao dịch thanh toán
 */
public class ThanhToanDAO {
    private static final Logger LOGGER = Logger.getLogger(ThanhToanDAO.class.getName());


    // =========================================================================
    // [READ ALL] Lấy danh sách tất cả giao dịch thanh toán trong hệ thống
    // =========================================================================
    public List<ThanhToan> getAllPayments() {
        List<ThanhToan> list = new ArrayList<>();
        String sql = "SELECT tt.*, dh.TongTien, dh.TrangThaiDonHang, nd.MaNguoiDung, nd.HoTen AS TenKhachHang, nd.Email " +
                     "FROM THANH_TOAN tt " +
                     "JOIN DON_HANG dh ON tt.MaDonHang = dh.MaDonHang " +
                     "JOIN NGUOI_DUNG nd ON dh.MaNguoiDung = nd.MaNguoiDung " +
                     "ORDER BY tt.ThoiGianThanhToan DESC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {
            while (rs.next()) {
                ThanhToan tt = mapRow(rs);
                tt.setTongTien(rs.getBigDecimal("TongTien"));
                tt.setMaNguoiDung(rs.getInt("MaNguoiDung"));
                tt.setTenKhachHang(rs.getString("TenKhachHang"));
                tt.setEmail(rs.getString("Email"));
                tt.setTrangThaiDonHang(rs.getString("TrangThaiDonHang"));
                list.add(tt);
            }
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return list;
    }

    /**
     * Lấy danh sách thanh toán của một User cụ thể
     */
    public List<ThanhToan> getPaymentsByUserId(int userId) {
        List<ThanhToan> list = new ArrayList<>();
        String sql = "SELECT tt.*, dh.TongTien, dh.TrangThaiDonHang, nd.MaNguoiDung, nd.HoTen AS TenKhachHang, nd.Email " +
                     "FROM THANH_TOAN tt " +
                     "JOIN DON_HANG dh ON tt.MaDonHang = dh.MaDonHang " +
                     "JOIN NGUOI_DUNG nd ON dh.MaNguoiDung = nd.MaNguoiDung " +
                     "WHERE dh.MaNguoiDung = ? " +
                     "ORDER BY tt.ThoiGianThanhToan DESC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, userId);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    ThanhToan tt = mapRow(rs);
                    tt.setTongTien(rs.getBigDecimal("TongTien"));
                tt.setMaNguoiDung(rs.getInt("MaNguoiDung"));
                    tt.setTenKhachHang(rs.getString("TenKhachHang"));
                    tt.setEmail(rs.getString("Email"));
                    tt.setTrangThaiDonHang(rs.getString("TrangThaiDonHang"));
                    list.add(tt);
                }
            }
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return list;
    }

    /**
     * Lấy thanh toán theo mã đơn hàng
     */
    public ThanhToan getPaymentByOrderId(int maDonHang) {
        String sql = "SELECT tt.*, dh.TongTien, dh.TrangThaiDonHang, nd.MaNguoiDung, nd.HoTen AS TenKhachHang, nd.Email " +
                     "FROM THANH_TOAN tt " +
                     "JOIN DON_HANG dh ON tt.MaDonHang = dh.MaDonHang " +
                     "JOIN NGUOI_DUNG nd ON dh.MaNguoiDung = nd.MaNguoiDung " +
                     "WHERE tt.MaDonHang = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, maDonHang);
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    ThanhToan tt = mapRow(rs);
                    tt.setTongTien(rs.getBigDecimal("TongTien"));
                    tt.setMaNguoiDung(rs.getInt("MaNguoiDung"));
                    tt.setTenKhachHang(rs.getString("TenKhachHang"));
                    tt.setEmail(rs.getString("Email"));
                    tt.setTrangThaiDonHang(rs.getString("TrangThaiDonHang"));
                    return tt;
                }
            }
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return null;
    }

    /** Truy vấn hàng loạt thanh toán theo danh sách mã đơn hàng (chống N+1 queries). */
    public java.util.Map<Integer, ThanhToan> getPaymentsByOrderIds(List<Integer> orderIds) {
        java.util.Map<Integer, ThanhToan> result = new java.util.HashMap<>();
        if (orderIds == null || orderIds.isEmpty()) {
            return result;
        }
        StringBuilder placeholders = new StringBuilder();
        for (int i = 0; i < orderIds.size(); i++) {
            if (i > 0) placeholders.append(',');
            placeholders.append('?');
        }
        String sql = "SELECT tt.*, dh.TongTien, dh.TrangThaiDonHang, nd.MaNguoiDung, nd.HoTen AS TenKhachHang, nd.Email " +
                     "FROM THANH_TOAN tt " +
                     "JOIN DON_HANG dh ON tt.MaDonHang = dh.MaDonHang " +
                     "JOIN NGUOI_DUNG nd ON dh.MaNguoiDung = nd.MaNguoiDung " +
                     "WHERE tt.MaDonHang IN (" + placeholders + ")";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            for (int i = 0; i < orderIds.size(); i++) {
                ps.setInt(i + 1, orderIds.get(i));
            }
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    ThanhToan tt = mapRow(rs);
                    tt.setTongTien(rs.getBigDecimal("TongTien"));
                    tt.setMaNguoiDung(rs.getInt("MaNguoiDung"));
                    tt.setTenKhachHang(rs.getString("TenKhachHang"));
                    tt.setEmail(rs.getString("Email"));
                    tt.setTrangThaiDonHang(rs.getString("TrangThaiDonHang"));
                    result.put(tt.getMaDonHang(), tt);
                }
            }
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return result;
    }

    /** Lấy thanh toán theo mã đơn hàng (alias cho getPaymentByOrderId) */
    public ThanhToan getThanhToanByMaDonHang(int maDonHang) {
        return getPaymentByOrderId(maDonHang);
    }

    // =========================================================================
    // [READ ONE] Lấy chi tiết thông tin thanh toán theo mã giao dịch (ID)
    // =========================================================================
    public ThanhToan getPaymentById(int maThanhToan) {
        String sql = "SELECT tt.*, dh.TongTien, dh.TrangThaiDonHang, nd.MaNguoiDung, nd.HoTen AS TenKhachHang, nd.Email " +
                     "FROM THANH_TOAN tt " +
                     "JOIN DON_HANG dh ON tt.MaDonHang = dh.MaDonHang " +
                     "JOIN NGUOI_DUNG nd ON dh.MaNguoiDung = nd.MaNguoiDung " +
                     "WHERE tt.MaThanhToan = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, maThanhToan);
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    ThanhToan tt = mapRow(rs);
                    tt.setTongTien(rs.getBigDecimal("TongTien"));
                    tt.setMaNguoiDung(rs.getInt("MaNguoiDung"));
                    tt.setTenKhachHang(rs.getString("TenKhachHang"));
                    tt.setEmail(rs.getString("Email"));
                    tt.setTrangThaiDonHang(rs.getString("TrangThaiDonHang"));
                    return tt;
                }
            }
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return null;
    }

    // =========================================================================
    // [CREATE] Ghi nhận bản ghi thanh toán mới khi khách hàng đặt hàng
    // =========================================================================
    public boolean insertThanhToan(ThanhToan tt) {
        String sql = "INSERT INTO THANH_TOAN (MaDonHang, MaGiaoDich, PhuongThucThanhToan, TrangThai, ThoiGianThanhToan) " +
                     "VALUES (?, ?, ?, ?, GETDATE())";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, tt.getMaDonHang());
            ps.setString(2, tt.getMaGiaoDich());
            ps.setString(3, tt.getPhuongThucThanhToan());
            ps.setString(4, tt.getTrangThai());
            return ps.executeUpdate() > 0;
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return false;
    }

    // =========================================================================
    // [UPDATE] Cập nhật trạng thái thanh toán và đồng bộ trạng thái đơn hàng
    // =========================================================================
    public boolean updatePaymentStatus(int maThanhToan, String newStatus) {
        if (newStatus == null || newStatus.trim().isEmpty()) {
            return false;
        }
        ThanhToan tt = getPaymentById(maThanhToan);
        if (tt == null) {
            return false;
        }
        // Không cho hồi sinh thanh toán của đơn hàng đã hủy hoặc hạ trạng thái giao dịch đã thanh toán
        if ("Đã hủy".equalsIgnoreCase(tt.getTrangThaiDonHang()) || "Cancelled".equalsIgnoreCase(tt.getTrangThaiDonHang())) {
            return false;
        }
        if (com.javaweb.constant.PaymentStatus.isPaid(tt.getTrangThai())) {
            return false;
        }

        boolean isApprovingPaid = com.javaweb.constant.PaymentStatus.isPaid(newStatus);
        boolean isRejecting = com.javaweb.constant.PaymentStatus.REJECTED.getValue().equalsIgnoreCase(newStatus)
                || "Tu choi".equalsIgnoreCase(newStatus);

        Connection conn = null;
        try {
            conn = DBConnection.getConnection();
            conn.setAutoCommit(false);

            // 1. Atomic state guard: chỉ cập nhật khi chưa ở trạng thái "Đã thanh toán"
            String sql1 = "UPDATE THANH_TOAN SET TrangThai = ? WHERE MaThanhToan = ? AND TrangThai <> N'Đã thanh toán'";
            int payRows;
            try (PreparedStatement ps = conn.prepareStatement(sql1)) {
                ps.setString(1, newStatus);
                ps.setInt(2, maThanhToan);
                payRows = ps.executeUpdate();
            }
            if (payRows == 0) {
                conn.rollback();
                return false;
            }

            // 2. Đồng bộ trạng thái thanh toán trên DON_HANG mà không phá vỡ trạng thái giao vận hoặc hủy đơn bỏ qua hoàn kho
            String ttThanhToan = isApprovingPaid
                    ? com.javaweb.constant.PaymentStatus.PAID.getValue()
                    : (isRejecting ? com.javaweb.constant.PaymentStatus.REJECTED.getValue()
                                   : com.javaweb.constant.PaymentStatus.UNPAID.getValue());

            String sql2 = isApprovingPaid
                    ? "UPDATE DON_HANG SET TrangThaiThanhToan = ?, " +
                      "TrangThaiDonHang = CASE WHEN TrangThaiDonHang IN (N'Chờ xác nhận', 'Pending') THEN N'Đang xử lý' ELSE TrangThaiDonHang END " +
                      "WHERE MaDonHang = ? AND TrangThaiDonHang NOT IN (N'Đã hủy', 'Cancelled')"
                    : "UPDATE DON_HANG SET TrangThaiThanhToan = ? WHERE MaDonHang = ? AND TrangThaiDonHang NOT IN (N'Đã hủy', 'Cancelled')";
            try (PreparedStatement ps = conn.prepareStatement(sql2)) {
                ps.setString(1, ttThanhToan);
                ps.setInt(2, tt.getMaDonHang());
                ps.executeUpdate();
            }

            conn.commit();
            return true;
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
            try { if (conn != null) conn.rollback(); } catch (SQLException ex) { LOGGER.log(Level.SEVERE, "Loi rollback/close ThanhToanDAO: " + ex.getMessage(), ex); }
        } finally {
            if (conn != null) {
                try { conn.setAutoCommit(true); } catch (SQLException ignored) {}
                try { conn.close(); } catch (SQLException ex) { LOGGER.log(Level.SEVERE, "Loi rollback/close ThanhToanDAO: " + ex.getMessage(), ex); }
            }
        }
        return false;
    }

    // =========================================================================
    // [DELETE] Xóa bản ghi thanh toán theo mã giao dịch
    // =========================================================================
    public boolean deletePayment(int maThanhToan) {
        String sql = "DELETE FROM THANH_TOAN WHERE MaThanhToan = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, maThanhToan);
            return ps.executeUpdate() > 0;
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return false;
    }

    /**
     * Đếm số lượng thanh toán đang chờ duyệt
     */
    public int countPendingPayments() {
        String sql = "SELECT COUNT(*) FROM THANH_TOAN WHERE TrangThai = 'Cho xac nhan' OR TrangThai = N'Chờ xác nhận'";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {
            if (rs.next()) return rs.getInt(1);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return 0;
    }

    private ThanhToan mapRow(ResultSet rs) throws SQLException {
        ThanhToan tt = new ThanhToan();
        tt.setMaThanhToan(rs.getInt("MaThanhToan"));
        tt.setMaDonHang(rs.getInt("MaDonHang"));
        tt.setMaGiaoDich(rs.getString("MaGiaoDich"));
        tt.setPhuongThucThanhToan(rs.getString("PhuongThucThanhToan"));
        tt.setTrangThai(rs.getString("TrangThai"));
        tt.setThoiGianThanhToan(rs.getTimestamp("ThoiGianThanhToan"));
        return tt;
    }
}
