package com.javaweb.dao;
import java.util.logging.Level;
import java.util.logging.Logger;

import com.javaweb.connect.DBConnection;
import com.javaweb.model.SanPham;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.util.ArrayList;
import java.util.List;

public class ProductDAO {
    private static final Logger LOGGER = Logger.getLogger(ProductDAO.class.getName());


    /** Hàm helper trích xuất SanPham từ ResultSet và lấy luôn đường dẫn ảnh chính (hỗ trợ JOIN chống N+1) */
    private SanPham extractProduct(ResultSet rs) throws Exception {
        SanPham sp = new SanPham();
        sp.setMaSanPham(rs.getInt("MaSanPham"));
        sp.setMaDanhMuc(rs.getInt("MaDanhMuc"));
        sp.setTenSanPham(rs.getString("TenSanPham"));
        sp.setMoTa(rs.getString("MoTa"));
        try { sp.setDacTinhThucChien(rs.getString("DacTinhThucChien")); } catch (Exception ignored) {}
        sp.setGia(rs.getBigDecimal("Gia"));
        sp.setSoLuongTon(rs.getInt("SoLuongTon"));
        sp.setNgayCapNhat(rs.getTimestamp("NgayCapNhat"));
        
        try { sp.setThuongHieu(rs.getString("ThuongHieu")); } catch (Exception ignored) {}
        try { sp.setLoaiVot(rs.getString("LoaiVot")); } catch (Exception ignored) {}
        try { sp.setDoCung(rs.getString("DoCung")); } catch (Exception ignored) {}
        try { sp.setChatLieu(rs.getString("ChatLieu")); } catch (Exception ignored) {}
        try { sp.setTrongLuong(rs.getString("TrongLuong")); } catch (Exception ignored) {}
        try { sp.setTrangThai(rs.getString("TrangThai")); } catch (Exception ignored) {}
        try { sp.setTenDanhMuc(rs.getString("TenDanhMuc")); } catch (Exception ignored) {}

        // Kiểm tra xem DuongDanAnh đã được join sẵn từ query chưa (chống N+1 query)
        String joinedImg = null;
        try {
            joinedImg = rs.getString("DuongDanAnh");
        } catch (Exception ignored) {}

        if (joinedImg != null) {
            sp.setAnhChinh(joinedImg);
        } else {
            // Fallback truy vấn riêng chỉ khi query gốc chưa join ảnh
            String imgQuery = "SELECT TOP 1 DuongDanAnh FROM HINH_ANH_SAN_PHAM WHERE MaSanPham = ? ORDER BY LaAnhChinh DESC, MaHinhAnh ASC";
            try (Connection conn = DBConnection.getConnection();
                 PreparedStatement psImg = conn.prepareStatement(imgQuery)) {
                psImg.setInt(1, sp.getMaSanPham());
                try (ResultSet rsImg = psImg.executeQuery()) {
                    if (rsImg.next()) {
                        sp.setAnhChinh(rsImg.getString("DuongDanAnh"));
                    } else {
                        sp.setAnhChinh("");
                    }
                }
            } catch (Exception e) {
                LOGGER.log(Level.WARNING, "Lỗi lấy ảnh sản phẩm id=" + sp.getMaSanPham(), e);
                sp.setAnhChinh("");
            }
        }
        return sp;
    }

    // =========================================================================
    // [READ ALL] Lấy danh sách tất cả sản phẩm (chống N+1 truy vấn ảnh và flash sale)
    // =========================================================================
    public List<SanPham> getAllProducts() {
        List<SanPham> list = new ArrayList<>();
        String query = "SELECT sp.*, dm.TenDanhMuc, img.DuongDanAnh FROM SAN_PHAM sp " +
                       "LEFT JOIN DANH_MUC dm ON sp.MaDanhMuc = dm.MaDanhMuc " +
                       "OUTER APPLY (SELECT TOP 1 DuongDanAnh FROM HINH_ANH_SAN_PHAM WHERE MaSanPham = sp.MaSanPham ORDER BY LaAnhChinh DESC, MaHinhAnh ASC) img " +
                       "ORDER BY sp.MaSanPham ASC";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query);
             ResultSet rs = ps.executeQuery()) {
            while (rs.next()) {
                list.add(extractProduct(rs));
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return list;
    }

    // =========================================================================
    // [SEARCH / FILTER] Tìm kiếm & Lọc sản phẩm đa tiêu chí kết hợp phân trang
    // =========================================================================
    public List<SanPham> getProductsWithFilter(int maDanhMuc, String thuongHieu, double minPrice, double maxPrice, String loaiVot, String sort, int page, int pageSize) {
        List<SanPham> list = new ArrayList<>();
        StringBuilder query = new StringBuilder(
            "SELECT sp.*, img.DuongDanAnh FROM SAN_PHAM sp " +
            "OUTER APPLY (SELECT TOP 1 DuongDanAnh FROM HINH_ANH_SAN_PHAM WHERE MaSanPham = sp.MaSanPham ORDER BY LaAnhChinh DESC, MaHinhAnh ASC) img " +
            "WHERE (sp.TrangThai = 'Active' OR sp.TrangThai IS NULL) "
        );
        
        if (maDanhMuc > 0) query.append(" AND sp.MaDanhMuc = ? ");
        if (thuongHieu != null && !thuongHieu.isEmpty()) query.append(" AND sp.ThuongHieu = ? ");
        boolean customLoaiVot = false;
        if (loaiVot != null && !loaiVot.isEmpty()) {
            if ("Tấn công".equalsIgnoreCase(loaiVot) || "Thiên công".equalsIgnoreCase(loaiVot)) {
                query.append(" AND (sp.LoaiVot = N'Tấn công' OR sp.LoaiVot = N'Thiên công' OR sp.LoaiVot LIKE N'%công%') ");
                customLoaiVot = true;
            } else if ("Phòng thủ".equalsIgnoreCase(loaiVot) || "Thiên thủ".equalsIgnoreCase(loaiVot)) {
                query.append(" AND (sp.LoaiVot = N'Phòng thủ' OR sp.LoaiVot = N'Thiên thủ' OR sp.LoaiVot LIKE N'%thủ%') ");
                customLoaiVot = true;
            } else if ("Cân bằng".equalsIgnoreCase(loaiVot)) {
                query.append(" AND (sp.LoaiVot = N'Cân bằng' OR sp.LoaiVot LIKE N'%bằng%') ");
                customLoaiVot = true;
            } else {
                query.append(" AND sp.LoaiVot = ? ");
            }
        }
        if (maxPrice > 0) query.append(" AND sp.Gia BETWEEN ? AND ? ");

        if ("price_asc".equals(sort)) query.append(" ORDER BY sp.Gia ASC ");
        else if ("price_desc".equals(sort)) query.append(" ORDER BY sp.Gia DESC ");
        else if ("banchay".equals(sort)) query.append(" ORDER BY (SELECT ISNULL(SUM(SoLuong), 0) FROM CHI_TIET_DON_HANG ctdh WHERE ctdh.MaSanPham = sp.MaSanPham) DESC ");
        else if ("discount".equals(sort) || "khuyenmai".equals(sort)) query.append(" ORDER BY sp.Gia ASC, sp.NgayCapNhat DESC ");
        else query.append(" ORDER BY sp.NgayCapNhat DESC ");

        // Phân trang SQL Server
        query.append(" OFFSET ? ROWS FETCH NEXT ? ROWS ONLY");

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query.toString())) {
            
            int paramIndex = 1;
            if (maDanhMuc > 0) ps.setInt(paramIndex++, maDanhMuc);
            if (thuongHieu != null && !thuongHieu.isEmpty()) ps.setString(paramIndex++, thuongHieu);
            if (loaiVot != null && !loaiVot.isEmpty() && !customLoaiVot) ps.setString(paramIndex++, loaiVot);
            if (maxPrice > 0) {
                ps.setDouble(paramIndex++, minPrice);
                ps.setDouble(paramIndex++, maxPrice);
            }
            
            ps.setInt(paramIndex++, (page - 1) * pageSize);
            ps.setInt(paramIndex++, pageSize);

            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    list.add(extractProduct(rs));
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return list;
    }

    /** Đếm tổng số sản phẩm theo filter (dùng cho phân trang) */
    public int countProductsWithFilter(int maDanhMuc, String thuongHieu, double minPrice, double maxPrice, String loaiVot) {
        StringBuilder query = new StringBuilder("SELECT COUNT(*) FROM SAN_PHAM WHERE (TrangThai = 'Active' OR TrangThai IS NULL) ");
        
        if (maDanhMuc > 0) query.append(" AND MaDanhMuc = ? ");
        if (thuongHieu != null && !thuongHieu.isEmpty()) query.append(" AND ThuongHieu = ? ");
        boolean customLoaiVot = false;
        if (loaiVot != null && !loaiVot.isEmpty()) {
            if ("Tấn công".equalsIgnoreCase(loaiVot) || "Thiên công".equalsIgnoreCase(loaiVot)) {
                query.append(" AND (LoaiVot = N'Tấn công' OR LoaiVot = N'Thiên công' OR LoaiVot LIKE N'%công%') ");
                customLoaiVot = true;
            } else if ("Phòng thủ".equalsIgnoreCase(loaiVot) || "Thiên thủ".equalsIgnoreCase(loaiVot)) {
                query.append(" AND (LoaiVot = N'Phòng thủ' OR LoaiVot = N'Thiên thủ' OR LoaiVot LIKE N'%thủ%') ");
                customLoaiVot = true;
            } else if ("Cân bằng".equalsIgnoreCase(loaiVot)) {
                query.append(" AND (LoaiVot = N'Cân bằng' OR LoaiVot LIKE N'%bằng%') ");
                customLoaiVot = true;
            } else {
                query.append(" AND LoaiVot = ? ");
            }
        }
        if (maxPrice > 0) query.append(" AND Gia BETWEEN ? AND ? ");

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query.toString())) {
            
            int paramIndex = 1;
            if (maDanhMuc > 0) ps.setInt(paramIndex++, maDanhMuc);
            if (thuongHieu != null && !thuongHieu.isEmpty()) ps.setString(paramIndex++, thuongHieu);
            if (loaiVot != null && !loaiVot.isEmpty() && !customLoaiVot) ps.setString(paramIndex++, loaiVot);
            if (maxPrice > 0) {
                ps.setDouble(paramIndex++, minPrice);
                ps.setDouble(paramIndex++, maxPrice);
            }
            
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) return rs.getInt(1);
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return 0;
    }

    /**
     * Tự động tìm khoảng giá MIN - MAX của toàn bộ sản phẩm thực tế trong CSDL
     * @return mảng 2 phần tử: [0] = MinGia, [1] = MaxGia
     */
    public double[] getMinMaxProductPrice() {
        double[] range = new double[]{200000.0, 6000000.0};
        String query = "SELECT ISNULL(MIN(Gia), 200000) AS MinGia, ISNULL(MAX(Gia), 6000000) AS MaxGia " +
                       "FROM SAN_PHAM WHERE (TrangThai = 'Active' OR TrangThai IS NULL)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query);
             ResultSet rs = ps.executeQuery()) {
            if (rs.next()) {
                double min = rs.getDouble("MinGia");
                double max = rs.getDouble("MaxGia");
                if (max > 0) {
                    range[0] = min;
                    range[1] = Math.max(min, max);
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return range;
    }

    // =========================================================================
    // [READ ONE] Lấy chi tiết thông tin sản phẩm theo mã định danh (ID)
    // =========================================================================
    public SanPham getProductById(int id) {
        String query = "SELECT sp.*, dm.TenDanhMuc, img.DuongDanAnh FROM SAN_PHAM sp " +
                       "LEFT JOIN DANH_MUC dm ON sp.MaDanhMuc = dm.MaDanhMuc " +
                       "OUTER APPLY (SELECT TOP 1 DuongDanAnh FROM HINH_ANH_SAN_PHAM WHERE MaSanPham = sp.MaSanPham ORDER BY LaAnhChinh DESC, MaHinhAnh ASC) img " +
                       "WHERE sp.MaSanPham = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query)) {
            ps.setInt(1, id);
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    return extractProduct(rs);
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return null;
    }

    /** FR-13: Lấy sản phẩm liên quan (cùng danh mục, trừ sản phẩm hiện tại) */
    public List<SanPham> getRelatedProducts(int maDanhMuc, int maSanPhamExclude) {
        List<SanPham> list = new ArrayList<>();
        String query = "SELECT TOP 4 sp.*, img.DuongDanAnh FROM SAN_PHAM sp " +
                       "OUTER APPLY (SELECT TOP 1 DuongDanAnh FROM HINH_ANH_SAN_PHAM WHERE MaSanPham = sp.MaSanPham ORDER BY LaAnhChinh DESC, MaHinhAnh ASC) img " +
                       "WHERE sp.MaDanhMuc = ? AND sp.MaSanPham != ? AND (sp.TrangThai = 'Active' OR sp.TrangThai IS NULL)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query)) {
            ps.setInt(1, maDanhMuc);
            ps.setInt(2, maSanPhamExclude);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    list.add(extractProduct(rs));
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return list;
    }

    /** Tìm kiếm sản phẩm theo từ khóa tên hoặc thương hiệu */
    public List<SanPham> searchProducts(String keyword) {
        List<SanPham> list = new ArrayList<>();
        String query = "SELECT sp.*, img.DuongDanAnh FROM SAN_PHAM sp " +
                       "OUTER APPLY (SELECT TOP 1 DuongDanAnh FROM HINH_ANH_SAN_PHAM WHERE MaSanPham = sp.MaSanPham ORDER BY LaAnhChinh DESC, MaHinhAnh ASC) img " +
                       "WHERE (sp.TenSanPham LIKE ? OR sp.ThuongHieu LIKE ?) AND (sp.TrangThai = 'Active' OR sp.TrangThai IS NULL)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query)) {
            String pattern = "%" + keyword + "%";
            ps.setString(1, pattern);
            ps.setString(2, pattern);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    list.add(extractProduct(rs));
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return list;
    }

    // =========================================================================
    // [CREATE] Thêm mới sản phẩm vào hệ thống và sinh mã tự động
    // =========================================================================
    public int insertProduct(SanPham sp) {
        String query = "INSERT INTO SAN_PHAM (MaDanhMuc, TenSanPham, MoTa, DacTinhThucChien, Gia, SoLuongTon, ThuongHieu, LoaiVot, DoCung, ChatLieu, TrongLuong, TrangThai) " +
                       "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query, java.sql.Statement.RETURN_GENERATED_KEYS)) {
            ps.setInt(1, sp.getMaDanhMuc());
            ps.setString(2, sp.getTenSanPham());
            ps.setString(3, sp.getMoTa());
            ps.setString(4, sp.getDacTinhThucChien() != null ? sp.getDacTinhThucChien() : sp.getMoTa());
            ps.setBigDecimal(5, sp.getGia());
            ps.setInt(6, sp.getSoLuongTon());
            ps.setString(7, sp.getThuongHieu());
            ps.setString(8, sp.getLoaiVot());
            ps.setString(9, sp.getDoCung());
            ps.setString(10, sp.getChatLieu());
            ps.setString(11, sp.getTrongLuong());
            ps.setString(12, sp.getTrangThai() != null ? sp.getTrangThai() : "Active");
            ps.executeUpdate();
            try (ResultSet rs = ps.getGeneratedKeys()) {
                if (rs.next()) {
                    return rs.getInt(1);
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return -1;
    }

    /** Thêm hình ảnh chính cho sản phẩm */
    public boolean insertProductImage(int maSanPham, String imagePath) {
        String query = "INSERT INTO HINH_ANH_SAN_PHAM (MaSanPham, DuongDanAnh, LaAnhChinh) VALUES (?, ?, 1)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query)) {
            ps.setInt(1, maSanPham);
            ps.setString(2, imagePath);
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return false;
    }

    private static volatile boolean columnTypeChecked = false;
    private static void ensureUnicodeColumn(Connection conn) {
        if (!columnTypeChecked) {
            synchronized (ProductDAO.class) {
                if (!columnTypeChecked) {
                    try (PreparedStatement ps = conn.prepareStatement(
                            "ALTER TABLE HINH_ANH_SAN_PHAM ALTER COLUMN DuongDanAnh NVARCHAR(500) NOT NULL")) {
                        ps.executeUpdate();
                    } catch (Exception ignored) {}
                    columnTypeChecked = true;
                }
            }
        }
    }

    /** Cập nhật hình ảnh sản phẩm (xóa ảnh cũ và lưu ảnh mới trong cùng giao dịch) */
    public boolean updateProductImage(int maSanPham, String imagePath) {
        // XÓA TẤT CẢ ảnh cũ trước, sau đó INSERT mới trong 1 Transaction — tránh duplicate và mất ảnh
        Connection conn = null;
        try {
            conn = DBConnection.getConnection();
            ensureUnicodeColumn(conn);
            conn.setAutoCommit(false);

            // Bước 1: Xóa tất cả ảnh cũ của sản phẩm này
            String deleteQuery = "DELETE FROM HINH_ANH_SAN_PHAM WHERE MaSanPham = ?";
            try (PreparedStatement psDelete = conn.prepareStatement(deleteQuery)) {
                psDelete.setInt(1, maSanPham);
                psDelete.executeUpdate();
            }

            // Bước 2: Insert record mới với đường dẫn đúng
            String insertQuery = "INSERT INTO HINH_ANH_SAN_PHAM (MaSanPham, DuongDanAnh, LaAnhChinh) VALUES (?, ?, 1)";
            boolean ok = false;
            try (PreparedStatement psInsert = conn.prepareStatement(insertQuery)) {
                psInsert.setInt(1, maSanPham);
                psInsert.setString(2, imagePath);
                ok = psInsert.executeUpdate() > 0;
            }

            conn.commit();
            LOGGER.log(Level.INFO, "[IMG] updateProductImage id={0} path={1} => {2}", new Object[]{maSanPham, imagePath, ok});
            return ok;
        } catch (Exception e) {
            if (conn != null) {
                try { conn.rollback(); } catch (Exception ignored) {}
            }
            LOGGER.log(Level.SEVERE, "[IMG] Lỗi updateProductImage: " + e.getMessage(), e);
        } finally {
            if (conn != null) {
                try { conn.setAutoCommit(true); conn.close(); } catch (Exception ignored) {}
            }
        }
        return false;
    }

    /** Xóa toàn bộ hình ảnh của sản phẩm theo mã */
    public boolean deleteProductImage(int maSanPham) {
        String query = "DELETE FROM HINH_ANH_SAN_PHAM WHERE MaSanPham = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query)) {
            ps.setInt(1, maSanPham);
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return false;
    }

    /** Xóa hình ảnh sản phẩm theo đường dẫn tệp */
    public boolean deleteProductImageByPath(String path) {
        String query = "DELETE FROM HINH_ANH_SAN_PHAM WHERE DuongDanAnh = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query)) {
            ps.setString(1, path);
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return false;
    }

    // =========================================================================
    // [UPDATE] Cập nhật thông tin chi tiết sản phẩm và tồn kho
    // =========================================================================
    public boolean updateProduct(SanPham sp) {
        String query = "UPDATE SAN_PHAM SET MaDanhMuc = ?, TenSanPham = ?, MoTa = ?, DacTinhThucChien = ?, Gia = ?, SoLuongTon = ?, " +
                       "ThuongHieu = ?, LoaiVot = ?, DoCung = ?, ChatLieu = ?, TrongLuong = ?, TrangThai = ?, NgayCapNhat = GETDATE() " +
                       "WHERE MaSanPham = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query)) {
            ps.setInt(1, sp.getMaDanhMuc());
            ps.setString(2, sp.getTenSanPham());
            ps.setString(3, sp.getMoTa());
            ps.setString(4, sp.getDacTinhThucChien() != null ? sp.getDacTinhThucChien() : sp.getMoTa());
            ps.setBigDecimal(5, sp.getGia());
            ps.setInt(6, sp.getSoLuongTon());
            ps.setString(7, sp.getThuongHieu());
            ps.setString(8, sp.getLoaiVot());
            ps.setString(9, sp.getDoCung());
            ps.setString(10, sp.getChatLieu());
            ps.setString(11, sp.getTrongLuong());
            ps.setString(12, sp.getTrangThai() != null ? sp.getTrangThai() : "Active");
            ps.setInt(13, sp.getMaSanPham());
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return false;
    }

    // =========================================================================
    // [DELETE] Ngừng kinh doanh sản phẩm (xóa mềm bảo vệ lịch sử đơn hàng)
    // =========================================================================
    private boolean executeProductIdUpdate(String query, int id) {
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(query)) {
            ps.setInt(1, id);
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return false;
    }

    public boolean deleteProduct(int id) {
        // Thay vì xóa cứng, ta chuyển trạng thái thành Inactive để không mất lịch sử đơn hàng
        return executeProductIdUpdate("UPDATE SAN_PHAM SET TrangThai = 'Inactive', NgayCapNhat = GETDATE() WHERE MaSanPham = ?", id);
    }

    /** Kích hoạt lại sản phẩm đang ngừng kinh doanh */
    public boolean activateProduct(int id) {
        return executeProductIdUpdate("UPDATE SAN_PHAM SET TrangThai = 'Active', NgayCapNhat = GETDATE() WHERE MaSanPham = ?", id);
    }

    // =========================================================================
    // [LAB 5 - BÀI 1] Tìm kiếm đa tiêu chí kết hợp phân trang Sản phẩm (Vợt cầu lông)
    // =========================================================================
    /**
     * Tìm kiếm sản phẩm theo 3 tiêu chí đề bài Lab 5:
     * - Tên sản phẩm (name / keyword)
     * - Loại sản phẩm / Danh mục (maDanhMuc)
     * - Trạng thái kinh doanh (trangThai: Active, Inactive, All)
     * Kết hợp phân trang 10 sản phẩm/trang.
     */
    private void appendAdminProductFilters(StringBuilder sql, List<Object> params, String name, int maDanhMuc, String trangThai) {
        if (name != null && !name.trim().isEmpty()) {
            String cleanName = name.trim();
            String numericId = cleanName.startsWith("#") ? cleanName.substring(1).trim() : cleanName;
            if (numericId.matches("^\\d+$")) {
                try {
                    int idVal = Integer.parseInt(numericId);
                    sql.append(" AND (sp.TenSanPham LIKE ? OR sp.ThuongHieu LIKE ? OR sp.MaSanPham = ?) ");
                    params.add("%" + cleanName + "%");
                    params.add("%" + cleanName + "%");
                    params.add(idVal);
                } catch (NumberFormatException ex) {
                    sql.append(" AND (sp.TenSanPham LIKE ? OR sp.ThuongHieu LIKE ?) ");
                    params.add("%" + cleanName + "%");
                    params.add("%" + cleanName + "%");
                }
            } else {
                sql.append(" AND (sp.TenSanPham LIKE ? OR sp.ThuongHieu LIKE ?) ");
                params.add("%" + cleanName + "%");
                params.add("%" + cleanName + "%");
            }
        }
        if (maDanhMuc > 0) {
            sql.append(" AND sp.MaDanhMuc = ? ");
            params.add(maDanhMuc);
        }
        if (trangThai != null && !trangThai.trim().isEmpty() && !"All".equalsIgnoreCase(trangThai.trim())) {
            String cleanStatus = trangThai.trim();
            if ("Active".equalsIgnoreCase(cleanStatus)) {
                sql.append(" AND (sp.TrangThai = 'Active' OR sp.TrangThai IS NULL) ");
            } else {
                sql.append(" AND sp.TrangThai = ? ");
                params.add(cleanStatus);
            }
        }
    }

    public List<SanPham> searchProductsAdmin(String name, int maDanhMuc, String trangThai, int page, int pageSize) {
        List<SanPham> list = new ArrayList<>();
        StringBuilder sql = new StringBuilder(
            "SELECT sp.*, img.DuongDanAnh, dm.TenDanhMuc " +
            "FROM SAN_PHAM sp " +
            "LEFT JOIN DANH_MUC dm ON sp.MaDanhMuc = dm.MaDanhMuc " +
            "OUTER APPLY (SELECT TOP 1 DuongDanAnh FROM HINH_ANH_SAN_PHAM WHERE MaSanPham = sp.MaSanPham ORDER BY LaAnhChinh DESC, MaHinhAnh ASC) img " +
            "WHERE 1=1 "
        );

        List<Object> params = new ArrayList<>();
        appendAdminProductFilters(sql, params, name, maDanhMuc, trangThai);

        sql.append(" ORDER BY sp.MaSanPham ASC ");
        sql.append(" OFFSET ? ROWS FETCH NEXT ? ROWS ONLY");

        int offset = (Math.max(1, page) - 1) * pageSize;
        params.add(offset);
        params.add(pageSize);

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql.toString())) {
            for (int i = 0; i < params.size(); i++) {
                ps.setObject(i + 1, params.get(i));
            }
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    list.add(extractProduct(rs));
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "Lỗi searchProductsAdmin: " + e.getMessage(), e);
        }
        return list;
    }

    /**
     * Đếm tổng số sản phẩm thỏa mãn điều kiện lọc để phục vụ phân trang 10 sản phẩm/trang.
     */
    public int countSearchProductsAdmin(String name, int maDanhMuc, String trangThai) {
        StringBuilder sql = new StringBuilder("SELECT COUNT(*) FROM SAN_PHAM sp WHERE 1=1 ");
        List<Object> params = new ArrayList<>();
        appendAdminProductFilters(sql, params, name, maDanhMuc, trangThai);

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql.toString())) {
            for (int i = 0; i < params.size(); i++) {
                ps.setObject(i + 1, params.get(i));
            }
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    return rs.getInt(1);
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "Lỗi countSearchProductsAdmin: " + e.getMessage(), e);
        }
        return 0;
    }

    /**
     * Trả về thống kê [đang kinh doanh, tồn kho thấp <= 5] theo đúng bộ lọc hiện hành.
     */
    public int[] countAdminProductStats(String name, int maDanhMuc, String trangThai) {
        StringBuilder sql = new StringBuilder(
            "SELECT " +
            "SUM(CASE WHEN sp.TrangThai = 'Active' OR sp.TrangThai IS NULL THEN 1 ELSE 0 END) AS ActiveCount, " +
            "SUM(CASE WHEN sp.SoLuongTon <= 5 THEN 1 ELSE 0 END) AS LowStockCount " +
            "FROM SAN_PHAM sp WHERE 1=1 "
        );
        List<Object> params = new ArrayList<>();
        appendAdminProductFilters(sql, params, name, maDanhMuc, trangThai);

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql.toString())) {
            for (int i = 0; i < params.size(); i++) {
                ps.setObject(i + 1, params.get(i));
            }
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    return new int[]{rs.getInt("ActiveCount"), rs.getInt("LowStockCount")};
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "Lỗi countAdminProductStats: " + e.getMessage(), e);
        }
        return new int[]{0, 0};
    }
}
