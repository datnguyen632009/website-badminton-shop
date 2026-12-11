package com.javaweb.dao;
import java.util.logging.Level;
import java.util.logging.Logger;

import com.javaweb.connect.DBConnection;
import com.javaweb.model.GioHang;
import com.javaweb.model.ChiTietGioHang;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.util.ArrayList;
import java.util.List;

public class CartDAO {
    private static final Logger LOGGER = Logger.getLogger(CartDAO.class.getName());


    // =========================================================================
    // [READ] Lấy thông tin giỏ hàng theo mã người dùng
    // =========================================================================
    public GioHang getCartByUserId(int userId) {
        String query = "SELECT MaGioHang, MaNguoiDung, NgayTao FROM GIO_HANG WHERE MaNguoiDung = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query)) {
            ps.setInt(1, userId);
            ResultSet rs = ps.executeQuery();
            if (rs.next()) {
                GioHang cart = new GioHang();
                cart.setMaGioHang(rs.getInt("MaGioHang"));
                cart.setMaNguoiDung(rs.getInt("MaNguoiDung"));
                cart.setNgayTao(rs.getTimestamp("NgayTao"));
                return cart;
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return null;
    }

    // =========================================================================
    // [CREATE] Khởi tạo giỏ hàng mới cho người dùng
    // =========================================================================
    public boolean createCart(int userId) {
        String query = "INSERT INTO GIO_HANG (MaNguoiDung) VALUES (?)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query)) {
            ps.setInt(1, userId);
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return false;
    }

    // =========================================================================
    // [READ DETAILS] Lấy danh sách chi tiết sản phẩm trong giỏ hàng
    // =========================================================================
    public List<ChiTietGioHang> getCartDetails(int cartId) {
        List<ChiTietGioHang> list = new ArrayList<>();
        String query = "SELECT MaChiTietGioHang, MaGioHang, MaSanPham, SoLuong FROM CHI_TIET_GIO_HANG WHERE MaGioHang = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query)) {
            ps.setInt(1, cartId);
            ResultSet rs = ps.executeQuery();
            while (rs.next()) {
                ChiTietGioHang detail = new ChiTietGioHang();
                detail.setMaChiTietGioHang(rs.getInt("MaChiTietGioHang"));
                detail.setMaGioHang(rs.getInt("MaGioHang"));
                detail.setMaSanPham(rs.getInt("MaSanPham"));
                detail.setSoLuong(rs.getInt("SoLuong"));
                list.add(detail);
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return list;
    }

    public boolean upsertCartItem(int cartId, int productId, int quantity) {
        if (cartId <= 0 || productId <= 0 || quantity <= 0) return false;
        String sql = "IF EXISTS (SELECT 1 FROM CHI_TIET_GIO_HANG WHERE MaGioHang = ? AND MaSanPham = ?) "
                + "UPDATE CHI_TIET_GIO_HANG SET SoLuong = ? WHERE MaGioHang = ? AND MaSanPham = ? "
                + "ELSE INSERT INTO CHI_TIET_GIO_HANG (MaGioHang, MaSanPham, SoLuong) VALUES (?, ?, ?)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, cartId);
            ps.setInt(2, productId);
            ps.setInt(3, quantity);
            ps.setInt(4, cartId);
            ps.setInt(5, productId);
            ps.setInt(6, cartId);
            ps.setInt(7, productId);
            ps.setInt(8, quantity);
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
            return false;
        }
    }

    public boolean removeCartItem(int cartId, int productId) {
        String sql = "DELETE FROM CHI_TIET_GIO_HANG WHERE MaGioHang = ? AND MaSanPham = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, cartId);
            ps.setInt(2, productId);
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
            return false;
        }
    }

    public boolean clearCart(int cartId) {
        String sql = "DELETE FROM CHI_TIET_GIO_HANG WHERE MaGioHang = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, cartId);
            ps.executeUpdate();
            return true;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
            return false;
        }
    }
}
