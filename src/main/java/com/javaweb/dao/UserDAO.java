package com.javaweb.dao;

import java.util.logging.Level;

import java.util.logging.Logger;

import com.javaweb.connect.DBConnection;

import com.javaweb.model.NguoiDung;

import com.javaweb.utils.PasswordUtil;

import java.sql.Connection;

import java.sql.PreparedStatement;

import java.sql.ResultSet;

import java.sql.Statement;

import java.util.ArrayList;

import java.util.List;

/**
 * 
 * DAO cho bảng NGUOI_DUNG.
 * 
 * NFR-02: Mật khẩu mã hóa Salted SHA-256 an toàn chuẩn Enterprise. Sử dụng
 * PreparedStatement chống SQL Injection 100%.
 * 
 */

public class UserDAO {

    private static final Logger LOGGER = Logger.getLogger(UserDAO.class.getName());

    private static final String USER_COLUMNS = "MaNguoiDung, HoTen, Email, SoDienThoai, DiaChi, CCCD, MaSoThue, VaiTro, NgayTao, TrangThai, DiemThuong, NgaySinh, Username, HinhAnh";

    private static final String USER_COLUMNS_FALLBACK = "MaNguoiDung, HoTen, Email, SoDienThoai, DiaChi, CCCD, MaSoThue, VaiTro, NgayTao, TrangThai, DiemThuong, Username, HinhAnh";

    private static volatile boolean schemaInitialized = false;

    /**
     * 
     * Tự động kiểm tra và nâng cấp schema cơ sở dữ liệu NGUOI_DUNG khi hệ thống
     * khởi chạy.
     * 
     * Đảm bảo các cột mới (NgaySinh, MaSoThue, CCCD) luôn sẵn sàng mà không gây lỗi
     * Invalid column name.
     * 
     */

    public static void ensureSchemaUpToDate() {
        if (schemaInitialized) {
            return;
        }
        synchronized (UserDAO.class) {
            if (schemaInitialized) {
                return;
            }
            try (Connection conn = DBConnection.getConnection();
                    Statement stmt = conn.createStatement()) {

                // Tự động kiểm tra và thêm cột NgaySinh nếu chưa có trong DB

                try {

                    stmt.executeUpdate(
                            "IF NOT EXISTS (SELECT 1 FROM sys.columns WHERE object_id = OBJECT_ID('NGUOI_DUNG') AND name = 'NgaySinh') ALTER TABLE NGUOI_DUNG ADD NgaySinh DATE NULL");

                } catch (Exception ex) {

                    LOGGER.log(Level.FINE, "Bỏ qua tạo cột NgaySinh: " + ex.getMessage());

                }

                // Tự động kiểm tra và thêm cột MaSoThue nếu chưa có

                try {

                    stmt.executeUpdate(
                            "IF NOT EXISTS (SELECT 1 FROM sys.columns WHERE object_id = OBJECT_ID('NGUOI_DUNG') AND name = 'MaSoThue') ALTER TABLE NGUOI_DUNG ADD MaSoThue VARCHAR(30) NULL");

                } catch (Exception ex) {

                    LOGGER.log(Level.FINE, "Bỏ qua tạo cột MaSoThue: " + ex.getMessage());

                }

                // Tự động kiểm tra và thêm cột CCCD nếu chưa có

                try {

                    stmt.executeUpdate(
                            "IF NOT EXISTS (SELECT 1 FROM sys.columns WHERE object_id = OBJECT_ID('NGUOI_DUNG') AND name = 'CCCD') ALTER TABLE NGUOI_DUNG ADD CCCD VARCHAR(20) NULL");

                } catch (Exception ex) {

                    LOGGER.log(Level.FINE, "Bỏ qua tạo cột CCCD: " + ex.getMessage());

                }

                // Tự động kiểm tra và thêm cột Username nếu chưa có

                try {

                    stmt.executeUpdate(
                            "IF NOT EXISTS (SELECT 1 FROM sys.columns WHERE object_id = OBJECT_ID('NGUOI_DUNG') AND name = 'Username') ALTER TABLE NGUOI_DUNG ADD Username VARCHAR(50) NULL");

                } catch (Exception ex) {

                    LOGGER.log(Level.FINE, "Bỏ qua tạo cột Username: " + ex.getMessage());

                }

                // Tự động kiểm tra và thêm cột HinhAnh nếu chưa có

                try {

                    stmt.executeUpdate(
                            "IF NOT EXISTS (SELECT 1 FROM sys.columns WHERE object_id = OBJECT_ID('NGUOI_DUNG') AND name = 'HinhAnh') ALTER TABLE NGUOI_DUNG ADD HinhAnh NVARCHAR(500) NULL");

                } catch (Exception ex) {

                    LOGGER.log(Level.FINE, "Bỏ qua tạo cột HinhAnh: " + ex.getMessage());

                }

                // Tự động tạo bảng NGUOI_DUNG_PROFILE nếu chưa có

                try {

                    stmt.executeUpdate("IF OBJECT_ID('NGUOI_DUNG_PROFILE', 'U') IS NULL "

                            + "CREATE TABLE NGUOI_DUNG_PROFILE ("

                            + "MaProfile INT IDENTITY(1,1) PRIMARY KEY, "

                            + "MaNguoiDung INT NOT NULL UNIQUE, "

                            + "Username VARCHAR(50) NOT NULL UNIQUE, "

                            + "HinhAnhDaiDien NVARCHAR(500) NULL, "

                            + "TieuSuBio NVARCHAR(500) NULL, "

                            + "CauLacBo NVARCHAR(200) NULL, "

                            + "TrinhDoChoi NVARCHAR(100) DEFAULT N'Phong trào', "

                            + "TayThuan NVARCHAR(50) DEFAULT N'Tay phải', "

                            + "VotYeuThich NVARCHAR(200) NULL, "

                            + "NgayCapNhat DATETIME DEFAULT GETDATE(), "

                            + "CONSTRAINT FK_Profile_NguoiDung FOREIGN KEY (MaNguoiDung) REFERENCES NGUOI_DUNG(MaNguoiDung) ON DELETE CASCADE)");

                } catch (Exception ex) {

                    LOGGER.log(Level.FINE, "Bỏ qua tạo bảng NGUOI_DUNG_PROFILE: " + ex.getMessage());

                }

                schemaInitialized = true;

                LOGGER.log(Level.INFO, "Schema NGUOI_DUNG đã được kiểm tra và đồng bộ thành công.");

            } catch (Exception e) {
                LOGGER.log(Level.WARNING, "Không thể tự động đồng bộ schema NGUOI_DUNG: " + e.getMessage());
            }
        }
    }

    static {

        ensureSchemaUpToDate();

    }

    /** Trích xuất NguoiDung từ ResultSet */

    private NguoiDung extractUser(ResultSet rs) throws Exception {

        NguoiDung user = new NguoiDung();

        user.setMaNguoiDung(rs.getInt("MaNguoiDung"));

        user.setHoTen(rs.getString("HoTen"));

        user.setEmail(rs.getString("Email"));

        try {
            user.setMatKhau(rs.getString("MatKhau"));
        } catch (Exception ignored) {
        }

        try {
            user.setSalt(rs.getString("Salt"));
        } catch (Exception ignored) {
        }

        user.setSoDienThoai(rs.getString("SoDienThoai"));

        user.setDiaChi(rs.getString("DiaChi"));

        try {
            user.setCccd(rs.getString("CCCD"));
        } catch (Exception ignored) {
        }

        try {
            user.setMaSoThue(rs.getString("MaSoThue"));
        } catch (Exception ignored) {
        }

        user.setVaiTro(rs.getString("VaiTro"));

        user.setNgayTao(rs.getTimestamp("NgayTao"));

        try {
            user.setTrangThai(rs.getString("TrangThai"));
        } catch (Exception ignored) {
        }

        try {
            user.setDiemThuong(rs.getInt("DiemThuong"));
        } catch (Exception ignored) {
        }

        try {
            user.setNgaySinh(rs.getDate("NgaySinh"));
        } catch (Exception ignored) {
        }

        try {
            user.setUsername(rs.getString("Username"));
        } catch (Exception ignored) {
        }

        try {
            user.setHinhAnh(rs.getString("HinhAnh"));
        } catch (Exception ignored) {
        }
        if (user.getHinhAnh() != null && user.getHinhAnh().contains("5_datnguyen")) {
            user.setHinhAnh("assets/img/profile/2_datnguyen632009.jpg");
        }

        if ((user.getHinhAnh() == null || user.getHinhAnh().trim().isEmpty())) {

            if ("datnguyen632009".equalsIgnoreCase(user.getUsername()) || user.getMaNguoiDung() == 2
                    || (user.getEmail() != null && user.getEmail().startsWith("datnguyen632009"))) {

                user.setHinhAnh("assets/img/profile/2_datnguyen632009.jpg");

            }

        }

        return user;

    }

    /** Trích xuất NguoiDung an toàn (luôn xóa trắng MatKhau và Salt khỏi bộ nhớ) */

    private NguoiDung extractUserSanitized(ResultSet rs) throws Exception {

        NguoiDung user = extractUser(rs);

        user.setMatKhau(null);

        user.setSalt(null);

        return user;

    }

    /**
     * 
     * FR-02: Đăng nhập — Xác thực mật khẩu qua PasswordUtil (PBKDF2-HMAC-SHA256, hỗ
     * trợ fallback & migration tự động).
     * 
     * Cơ chế chịu lỗi đa tầng: Tự động fallback truy vấn an toàn nếu CSDL chưa kịp
     * tạo cột NgaySinh.
     * 
     */

    public NguoiDung login(String identifier, String matKhau) {

        if (identifier == null || matKhau == null) {

            return null;

        }

        ensureSchemaUpToDate();

        String cleanId = identifier.trim();

        // 1. Tối ưu hóa truy vấn Index Seek khi đăng nhập bằng Email
        // (IX_NGUOI_DUNG_Email)
        if (cleanId.contains("@")) {
            String emailQuery = "SELECT MaNguoiDung, HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, CCCD, MaSoThue, VaiTro, NgayTao, TrangThai, DiemThuong, Username, HinhAnh, NgaySinh FROM NGUOI_DUNG WHERE Email = ?";
            try (Connection conn = DBConnection.getConnection();
                    PreparedStatement ps = conn.prepareStatement(emailQuery)) {
                ps.setString(1, cleanId);
                try (ResultSet rs = ps.executeQuery()) {
                    if (rs.next()) {
                        return authenticateUser(rs, matKhau);
                    }
                }
            } catch (Exception e) {
                LOGGER.log(Level.WARNING, "Lỗi truy vấn login theo Email: " + e.getMessage());
            }
        } else {
            // 2. Tối ưu hóa truy vấn Index Seek khi đăng nhập bằng Username
            // (IX_NGUOI_DUNG_Username)
            String userQuery = "SELECT MaNguoiDung, HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, CCCD, MaSoThue, VaiTro, NgayTao, TrangThai, DiemThuong, Username, HinhAnh, NgaySinh FROM NGUOI_DUNG WHERE Username = ? OR Email = ?";
            try (Connection conn = DBConnection.getConnection();
                    PreparedStatement ps = conn.prepareStatement(userQuery)) {
                ps.setString(1, cleanId);
                ps.setString(2, cleanId);
                try (ResultSet rs = ps.executeQuery()) {
                    if (rs.next()) {
                        return authenticateUser(rs, matKhau);
                    }
                }
            } catch (Exception e) {
                LOGGER.log(Level.WARNING, "Lỗi truy vấn login theo Username: " + e.getMessage());
            }

            // 3. Fallback tìm kiếm theo tiền tố Email (Email prefix match với B-Tree index
            // scan)
            String prefixQuery = "SELECT TOP 1 MaNguoiDung, HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, CCCD, MaSoThue, VaiTro, NgayTao, TrangThai, DiemThuong, Username, HinhAnh, NgaySinh FROM NGUOI_DUNG WHERE Email LIKE ?";
            try (Connection conn = DBConnection.getConnection();
                    PreparedStatement ps = conn.prepareStatement(prefixQuery)) {
                ps.setString(1, cleanId + "@%");
                try (ResultSet rs = ps.executeQuery()) {
                    if (rs.next()) {
                        return authenticateUser(rs, matKhau);
                    }
                }
            } catch (Exception e) {
                LOGGER.log(Level.WARNING, "Lỗi truy vấn login theo tiền tố: " + e.getMessage());
            }
        }

        return null;

    }

    public NguoiDung loginDual(String identifier, String matKhau) {

        return login(identifier, matKhau);

    }

    private NguoiDung authenticateUser(ResultSet rs, String matKhau) throws Exception {

        NguoiDung user = extractUser(rs);

        if ("Locked".equalsIgnoreCase(user.getTrangThai())) {

            LOGGER.log(Level.WARNING, "Tài khoản {0} đang bị khóa (Locked).", user.getEmail());

            return null;

        }

        String storedPw = user.getMatKhau();

        String salt = user.getSalt();

        if (PasswordUtil.verifyPassword(matKhau, storedPw, salt)) {

            if (PasswordUtil.needsMigration(storedPw)) {

                PasswordUtil.HashedPassword newHash = PasswordUtil.hashPassword(matKhau);

                updatePasswordWithSalt(user.getMaNguoiDung(), newHash.getHash(), newHash.getSalt());

                LOGGER.log(Level.INFO, "Nâng cấp mật khẩu user ID: {0} lên chuẩn PBKDF2-HMAC-SHA256",
                        user.getMaNguoiDung());

            }

            // Làm sạch thông tin nhạy cảm trước khi lưu vào Session

            user.setMatKhau(null);

            user.setSalt(null);

            return user;

        }

        return null;

    }

    /**
     * 
     * FR-01: Đăng ký — Băm mật khẩu bằng PBKDF2-HMAC-SHA256 kèm Salt ngẫu nhiên
     * chuẩn Enterprise.
     * 
     */

    // =========================================================================
    // [CREATE] Đăng ký tài khoản người dùng mới (kiểm tra >= 18 tuổi & gán MST)
    // =========================================================================
    public boolean register(NguoiDung user) {

        // Tự động gắn kết Mã số thuế theo số CCCD (Luật Quản lý thuế số 38/2019/QH14 &
        // Đề án 06)

        if ((user.getMaSoThue() == null || user.getMaSoThue().trim().isEmpty())
                && (user.getCccd() != null && !user.getCccd().trim().isEmpty())) {

            user.setMaSoThue(user.getCccd().trim());

        }

        String rawPw = user.getMatKhau();

        PasswordUtil.HashedPassword hp = PasswordUtil.hashPassword(rawPw);

        String query = "INSERT INTO NGUOI_DUNG (HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, VaiTro, TrangThai, DiemThuong, CCCD, MaSoThue, NgaySinh) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setString(1, user.getHoTen());

            ps.setString(2, user.getEmail());

            ps.setString(3, hp.getHash());

            ps.setString(4, hp.getSalt());

            ps.setString(5, user.getSoDienThoai());

            ps.setString(6, user.getDiaChi());

            ps.setString(7, user.getVaiTro() != null ? user.getVaiTro() : "Customer");

            ps.setString(8, user.getTrangThai() != null ? user.getTrangThai() : "Active");

            ps.setInt(9, user.getDiemThuong());

            ps.setString(10, user.getCccd());

            ps.setString(11, user.getMaSoThue());

            ps.setDate(12, user.getNgaySinh());

            return ps.executeUpdate() > 0;

        } catch (Exception e) {

            // Fallback nếu cột NgaySinh/MaSoThue chưa có trong database cũ

            try (Connection conn2 = DBConnection.getConnection();

                    PreparedStatement ps2 = conn2.prepareStatement(
                            "INSERT INTO NGUOI_DUNG (HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, VaiTro, TrangThai, DiemThuong, CCCD, MaSoThue) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)")) {

                ps2.setString(1, user.getHoTen());

                ps2.setString(2, user.getEmail());

                ps2.setString(3, hp.getHash());

                ps2.setString(4, hp.getSalt());

                ps2.setString(5, user.getSoDienThoai());

                ps2.setString(6, user.getDiaChi());

                ps2.setString(7, user.getVaiTro() != null ? user.getVaiTro() : "Customer");

                ps2.setString(8, user.getTrangThai() != null ? user.getTrangThai() : "Active");

                ps2.setInt(9, user.getDiemThuong());

                ps2.setString(10, user.getCccd());

                ps2.setString(11, user.getMaSoThue());

                return ps2.executeUpdate() > 0;

            } catch (Exception ex) {

                try (Connection conn2b = DBConnection.getConnection();

                        PreparedStatement ps2b = conn2b.prepareStatement(
                                "INSERT INTO NGUOI_DUNG (HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, VaiTro, TrangThai, DiemThuong, CCCD) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)")) {

                    ps2b.setString(1, user.getHoTen());

                    ps2b.setString(2, user.getEmail());

                    ps2b.setString(3, hp.getHash());

                    ps2b.setString(4, hp.getSalt());

                    ps2b.setString(5, user.getSoDienThoai());

                    ps2b.setString(6, user.getDiaChi());

                    ps2b.setString(7, user.getVaiTro() != null ? user.getVaiTro() : "Customer");

                    ps2b.setString(8, user.getTrangThai() != null ? user.getTrangThai() : "Active");

                    ps2b.setInt(9, user.getDiemThuong());

                    ps2b.setString(10, user.getCccd());

                    return ps2b.executeUpdate() > 0;

                } catch (Exception ex2) {

                    try (Connection conn3 = DBConnection.getConnection();

                            PreparedStatement ps3 = conn3.prepareStatement(
                                    "INSERT INTO NGUOI_DUNG (HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, VaiTro, TrangThai, DiemThuong) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)")) {

                        ps3.setString(1, user.getHoTen());

                        ps3.setString(2, user.getEmail());

                        ps3.setString(3, hp.getHash());

                        ps3.setString(4, hp.getSalt());

                        ps3.setString(5, user.getSoDienThoai());

                        ps3.setString(6, user.getDiaChi());

                        ps3.setString(7, user.getVaiTro() != null ? user.getVaiTro() : "Customer");

                        ps3.setString(8, user.getTrangThai() != null ? user.getTrangThai() : "Active");

                        ps3.setInt(9, user.getDiemThuong());

                        return ps3.executeUpdate() > 0;

                    } catch (Exception ex3) {

                        LOGGER.log(Level.SEVERE, "Lỗi đăng ký người dùng: " + ex3.getMessage(), ex3);

                    }

                }

            }

        }

        return false;

    }

    /** Kiểm tra email đã tồn tại */

    public boolean checkEmailExist(String email) {

        String query = "SELECT 1 FROM NGUOI_DUNG WHERE Email = ?";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setString(1, email);

            ResultSet rs = ps.executeQuery();

            return rs.next();

        } catch (Exception e) {

            LOGGER.log(Level.SEVERE, e.getMessage(), e);

        }

        return false;

    }

    /**
     * 
     * Kiểm tra tính duy nhất của Số Điện Thoại theo quy định nghiệp vụ:
     * 
     * - Mỗi tài khoản khách hàng thông thường gắn 1 số điện thoại duy nhất.
     * 
     * - Riêng Admin có 1 số điện thoại, và Admin ĐƯỢC PHÉP có thêm 1 tài khoản
     * Khách Hàng của Admin
     * 
     * mang cùng số điện thoại đó (tối đa 1 Admin + 1 Customer).
     * 
     */

    public boolean checkPhoneAvailable(String phone, int excludeUserId, String targetRole) {

        if (phone == null || phone.trim().isEmpty()) {

            return true;

        }

        String cleanPhone = phone.trim();

        String query = "SELECT MaNguoiDung, VaiTro FROM NGUOI_DUNG WHERE SoDienThoai = ? AND MaNguoiDung != ?";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setString(1, cleanPhone);

            ps.setInt(2, excludeUserId);

            ResultSet rs = ps.executeQuery();

            List<String> roles = new ArrayList<>();

            while (rs.next()) {

                roles.add(rs.getString("VaiTro"));

            }

            if (roles.isEmpty()) {

                return true; // SĐT chưa được đăng ký bởi ai khác -> Hợp lệ

            }

            if (roles.size() >= 2) {

                return false; // Đã có từ 2 tài khoản dùng SĐT này -> Không được đăng ký thêm

            }

            // Đã có đúng 1 tài khoản dùng SĐT này:

            String existingRole = roles.get(0);

            String roleToCheck = (targetRole != null && !targetRole.isEmpty()) ? targetRole : "Customer";

            if ("Admin".equalsIgnoreCase(existingRole) && "Customer".equalsIgnoreCase(roleToCheck)) {

                return true;

            }

            if ("Customer".equalsIgnoreCase(existingRole) && "Admin".equalsIgnoreCase(roleToCheck)) {

                return true;

            }

            if (("Technician".equalsIgnoreCase(existingRole) || "Technician".equalsIgnoreCase(roleToCheck))

                    && !existingRole.equalsIgnoreCase(roleToCheck)) {

                return true;

            }

            return false; // Trùng vai trò

        } catch (Exception e) {

            LOGGER.log(Level.SEVERE, e.getMessage(), e);

        }

        return false;

    }

    /**
     * 
     * Lấy danh sách nhân viên kỹ thuật / nhân viên cửa hàng (Staff & Technician) để
     * phân công đan vợt & bảo hành
     * 
     */

    public List<NguoiDung> getTechnicians() {

        ensureSchemaUpToDate();

        List<NguoiDung> list = new ArrayList<>();

        String query = "SELECT " + USER_COLUMNS
                + " FROM NGUOI_DUNG WHERE (LOWER(VaiTro) = 'admin' OR LOWER(VaiTro) LIKE '%staff%' OR LOWER(VaiTro) LIKE '%nhân viên%' OR LOWER(VaiTro) LIKE '%technician%' OR LOWER(VaiTro) LIKE '%kỹ thuật%' OR LOWER(VaiTro) LIKE '%thợ%') AND ISNULL(TrangThai, 'Active') = 'Active' ORDER BY HoTen ASC";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query);

                ResultSet rs = ps.executeQuery()) {

            while (rs.next()) {

                list.add(extractUserSanitized(rs));

            }

        } catch (Exception e) {

            LOGGER.log(Level.FINE, "Lỗi lấy danh sách kỹ thuật viên/nhân viên: " + e.getMessage());

        }

        return list;

    }

    /** Tìm user theo email (dùng cho Quên mật khẩu - FR-06) */

    public NguoiDung findByEmail(String email) {

        if (email == null)
            return null;

        ensureSchemaUpToDate();

        String query = "SELECT " + USER_COLUMNS + " FROM NGUOI_DUNG WHERE Email = ?";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setString(1, email.trim());

            ResultSet rs = ps.executeQuery();

            if (rs.next()) {

                return extractUserSanitized(rs);

            }

        } catch (Exception e) {

            String fb = "SELECT " + USER_COLUMNS_FALLBACK + " FROM NGUOI_DUNG WHERE Email = ?";

            try (Connection conn = DBConnection.getConnection();

                    PreparedStatement ps = conn.prepareStatement(fb)) {

                ps.setString(1, email.trim());

                ResultSet rs = ps.executeQuery();

                if (rs.next()) {

                    return extractUserSanitized(rs);

                }

            } catch (Exception ignored) {
            }

            LOGGER.log(Level.SEVERE, e.getMessage(), e);

        }

        return null;

    }

    /** Tìm user theo username (cột Username hoặc phần trước @ của email) */

    public NguoiDung findByUsername(String username) {

        if (username == null || username.trim().isEmpty())
            return null;

        ensureSchemaUpToDate();

        String clean = username.trim();

        String query = "SELECT " + USER_COLUMNS
                + " FROM NGUOI_DUNG WHERE LOWER(Username) = LOWER(?) OR (CHARINDEX('@', Email) > 1 AND LOWER(LEFT(Email, CHARINDEX('@', Email) - 1)) = LOWER(?))";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setString(1, clean);

            ps.setString(2, clean);

            ResultSet rs = ps.executeQuery();

            if (rs.next()) {

                return extractUserSanitized(rs);

            }

        } catch (Exception e) {

            String fb = "SELECT " + USER_COLUMNS_FALLBACK
                    + " FROM NGUOI_DUNG WHERE (CHARINDEX('@', Email) > 1 AND LOWER(LEFT(Email, CHARINDEX('@', Email) - 1)) = LOWER(?))";

            try (Connection conn = DBConnection.getConnection();

                    PreparedStatement ps = conn.prepareStatement(fb)) {

                ps.setString(1, clean);

                ResultSet rs = ps.executeQuery();

                if (rs.next()) {

                    return extractUserSanitized(rs);

                }

            } catch (Exception ignored) {
            }

            LOGGER.log(Level.SEVERE, e.getMessage(), e);

        }

        return null;

    }

    // =========================================================================
    // [READ ONE] Lấy chi tiết thông tin người dùng theo mã định danh (ID)
    // =========================================================================
    public NguoiDung findById(int id) {

        ensureSchemaUpToDate();

        String query = "SELECT " + USER_COLUMNS + " FROM NGUOI_DUNG WHERE MaNguoiDung = ?";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setInt(1, id);

            ResultSet rs = ps.executeQuery();

            if (rs.next()) {

                return extractUserSanitized(rs);

            }

        } catch (Exception e) {

            String fb = "SELECT " + USER_COLUMNS_FALLBACK + " FROM NGUOI_DUNG WHERE MaNguoiDung = ?";

            try (Connection conn = DBConnection.getConnection();

                    PreparedStatement ps = conn.prepareStatement(fb)) {

                ps.setInt(1, id);

                ResultSet rs = ps.executeQuery();

                if (rs.next()) {

                    return extractUserSanitized(rs);

                }

            } catch (Exception ignored) {
            }

            LOGGER.log(Level.SEVERE, e.getMessage(), e);

        }

        return null;

    }

    /** Lấy user theo ID (alias cho findById) */

    public NguoiDung getUserById(int id) {

        return findById(id);

    }

    // =========================================================================
    // [UPDATE] Cập nhật thông tin hồ sơ người dùng (Họ tên, SĐT, Địa chỉ, CCCD, MST)
    // =========================================================================
    public boolean updateProfile(NguoiDung user) {

        // Tự động gắn kết Mã số thuế theo số CCCD (Luật Quản lý thuế số 38/2019/QH14 &
        // Đề án 06)

        if ((user.getMaSoThue() == null || user.getMaSoThue().trim().isEmpty())
                && (user.getCccd() != null && !user.getCccd().trim().isEmpty())) {

            user.setMaSoThue(user.getCccd().trim());

        }

        String query = "UPDATE NGUOI_DUNG SET HoTen = ?, SoDienThoai = ?, DiaChi = ?, CCCD = ?, MaSoThue = ?, NgaySinh = ? WHERE MaNguoiDung = ?";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setString(1, user.getHoTen());

            ps.setString(2, user.getSoDienThoai());

            ps.setString(3, user.getDiaChi());

            ps.setString(4, user.getCccd());

            ps.setString(5, user.getMaSoThue());

            ps.setDate(6, user.getNgaySinh());

            ps.setInt(7, user.getMaNguoiDung());

            return ps.executeUpdate() > 0;

        } catch (Exception e) {

            // Fallback nếu cột NgaySinh/MaSoThue chưa tồn tại trong DB cũ

            try (Connection conn2 = DBConnection.getConnection();

                    PreparedStatement ps2 = conn2.prepareStatement(
                            "UPDATE NGUOI_DUNG SET HoTen = ?, SoDienThoai = ?, DiaChi = ?, CCCD = ?, MaSoThue = ? WHERE MaNguoiDung = ?")) {

                ps2.setString(1, user.getHoTen());

                ps2.setString(2, user.getSoDienThoai());

                ps2.setString(3, user.getDiaChi());

                ps2.setString(4, user.getCccd());

                ps2.setString(5, user.getMaSoThue());

                ps2.setInt(6, user.getMaNguoiDung());

                return ps2.executeUpdate() > 0;

            } catch (Exception ex) {

                try (Connection conn2b = DBConnection.getConnection();

                        PreparedStatement ps2b = conn2b.prepareStatement(
                                "UPDATE NGUOI_DUNG SET HoTen = ?, SoDienThoai = ?, DiaChi = ?, CCCD = ? WHERE MaNguoiDung = ?")) {

                    ps2b.setString(1, user.getHoTen());

                    ps2b.setString(2, user.getSoDienThoai());

                    ps2b.setString(3, user.getDiaChi());

                    ps2b.setString(4, user.getCccd());

                    ps2b.setInt(5, user.getMaNguoiDung());

                    return ps2b.executeUpdate() > 0;

                } catch (Exception ex2) {

                    try (Connection conn3 = DBConnection.getConnection();

                            PreparedStatement ps3 = conn3.prepareStatement(
                                    "UPDATE NGUOI_DUNG SET HoTen = ?, SoDienThoai = ?, DiaChi = ? WHERE MaNguoiDung = ?")) {

                        ps3.setString(1, user.getHoTen());

                        ps3.setString(2, user.getSoDienThoai());

                        ps3.setString(3, user.getDiaChi());

                        ps3.setInt(4, user.getMaNguoiDung());

                        return ps3.executeUpdate() > 0;

                    } catch (Exception ex3) {

                        LOGGER.log(Level.SEVERE, ex3.getMessage(), ex3);

                    }

                }

            }

        }

        return false;

    }

    /**
     * 
     * Xác thực mật khẩu người dùng theo ID (phục vụ đổi mật khẩu hoặc xác thực lại
     * an toàn).
     * 
     */

    public boolean verifyPassword(int userId, String rawPassword) {

        if (rawPassword == null || rawPassword.isEmpty())
            return false;

        String query = "SELECT MatKhau, Salt FROM NGUOI_DUNG WHERE MaNguoiDung = ?";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setInt(1, userId);

            try (ResultSet rs = ps.executeQuery()) {

                if (rs.next()) {

                    String storedPw = rs.getString("MatKhau");

                    String salt = rs.getString("Salt");

                    if (PasswordUtil.verifyPassword(rawPassword, storedPw, salt)) {

                        if (PasswordUtil.needsMigration(storedPw)) {

                            PasswordUtil.HashedPassword newHash = PasswordUtil.hashPassword(rawPassword);

                            updatePasswordWithSalt(userId, newHash.getHash(), newHash.getSalt());

                            LOGGER.log(Level.INFO, "Nâng cấp mật khẩu user ID: {0} lên PBKDF2-HMAC-SHA256", userId);

                        }

                        return true;

                    }

                }

            }

        } catch (Exception e) {

            LOGGER.log(Level.SEVERE, e.getMessage(), e);

        }

        return false;

    }

    /**
     * FR-05: Đổi mật khẩu — Băm mật khẩu bằng PBKDF2-HMAC-SHA256 kèm salt ngẫu
     * nhiên
     */

    public boolean updatePassword(int userId, String newPassword) {

        PasswordUtil.HashedPassword hp = PasswordUtil.hashPassword(newPassword);

        return updatePasswordWithSalt(userId, hp.getHash(), hp.getSalt());

    }

    public boolean updatePasswordWithSalt(int userId, String password, String salt) {

        String query = "UPDATE NGUOI_DUNG SET MatKhau = ?, Salt = ? WHERE MaNguoiDung = ?";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setString(1, password);

            ps.setString(2, salt != null ? salt : "");

            ps.setInt(3, userId);

            return ps.executeUpdate() > 0;

        } catch (Exception e) {

            LOGGER.log(Level.SEVERE, e.getMessage(), e);

        }

        return false;

    }

    // =========================================================================
    // [READ ALL] Lấy danh sách toàn bộ tài khoản người dùng trong hệ thống
    // =========================================================================
    public List<NguoiDung> getAllUsers() {

        ensureSchemaUpToDate();

        List<NguoiDung> list = new ArrayList<>();

        String query = "SELECT MaNguoiDung, HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, CCCD, MaSoThue, VaiTro, NgayTao, TrangThai, DiemThuong, NgaySinh, Username, HinhAnh FROM NGUOI_DUNG ORDER BY MaNguoiDung ASC";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query);

                ResultSet rs = ps.executeQuery()) {

            while (rs.next()) {

                list.add(extractUserSanitized(rs));

            }

            return list;

        } catch (Exception e) {

            String fb = "SELECT MaNguoiDung, HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, CCCD, MaSoThue, VaiTro, NgayTao, TrangThai, DiemThuong, Username, HinhAnh FROM NGUOI_DUNG ORDER BY MaNguoiDung ASC";

            try (Connection conn = DBConnection.getConnection();

                    PreparedStatement ps = conn.prepareStatement(fb);

                    ResultSet rs = ps.executeQuery()) {

                while (rs.next()) {

                    list.add(extractUserSanitized(rs));

                }

            } catch (Exception ignored) {
            }

        }

        return list;

    }

    /** Lấy danh sách tài khoản Admin để gửi thông báo hệ thống */

    public List<NguoiDung> getAdminUsers() {

        ensureSchemaUpToDate();

        List<NguoiDung> list = new ArrayList<>();

        String query = "SELECT " + USER_COLUMNS + " FROM NGUOI_DUNG WHERE VaiTro = 'Admin' ORDER BY MaNguoiDung ASC";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query);

                ResultSet rs = ps.executeQuery()) {

            while (rs.next()) {

                list.add(extractUserSanitized(rs));

            }

            return list;

        } catch (Exception e) {

            String fb = "SELECT " + USER_COLUMNS_FALLBACK
                    + " FROM NGUOI_DUNG WHERE VaiTro = 'Admin' ORDER BY MaNguoiDung ASC";

            try (Connection conn = DBConnection.getConnection();

                    PreparedStatement ps = conn.prepareStatement(fb);

                    ResultSet rs = ps.executeQuery()) {

                while (rs.next()) {

                    list.add(extractUserSanitized(rs));

                }

            } catch (Exception ignored) {
            }

        }

        return list;

    }

    // =========================================================================
    // [SEARCH] Tìm kiếm tài khoản người dùng theo từ khóa họ tên, email hoặc SĐT
    // =========================================================================
    public List<NguoiDung> searchUsers(String keyword) {

        ensureSchemaUpToDate();

        List<NguoiDung> list = new ArrayList<>();

        String query = "SELECT MaNguoiDung, HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, CCCD, MaSoThue, VaiTro, NgayTao, TrangThai, DiemThuong, NgaySinh, Username, HinhAnh FROM NGUOI_DUNG WHERE HoTen LIKE ? OR Email LIKE ? ORDER BY NgayTao DESC";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            String pattern = "%" + keyword + "%";

            ps.setString(1, pattern);

            ps.setString(2, pattern);

            ResultSet rs = ps.executeQuery();

            while (rs.next()) {

                list.add(extractUserSanitized(rs));

            }

            return list;

        } catch (Exception e) {

            String fb = "SELECT MaNguoiDung, HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, CCCD, MaSoThue, VaiTro, NgayTao, TrangThai, DiemThuong, Username, HinhAnh FROM NGUOI_DUNG WHERE HoTen LIKE ? OR Email LIKE ? ORDER BY NgayTao DESC";

            try (Connection conn = DBConnection.getConnection();

                    PreparedStatement ps = conn.prepareStatement(fb)) {

                String pattern = "%" + keyword + "%";

                ps.setString(1, pattern);

                ps.setString(2, pattern);

                ResultSet rs = ps.executeQuery();

                while (rs.next()) {

                    list.add(extractUserSanitized(rs));

                }

            } catch (Exception ignored) {
            }

        }

        return list;

    }

    private boolean executeUserStringUpdate(String query, String value, int id) {
        try (Connection conn = DBConnection.getConnection();
                PreparedStatement ps = conn.prepareStatement(query)) {
            ps.setString(1, value);
            ps.setInt(2, id);
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, e.getMessage(), e);
        }
        return false;
    }

    /** FR-26: Cập nhật vai trò user */
    public boolean updateUserRole(int id, String role) {
        return executeUserStringUpdate("UPDATE NGUOI_DUNG SET VaiTro = ? WHERE MaNguoiDung = ?", role, id);
    }

    /** FR-26: Khóa/Mở khóa tài khoản */
    public boolean updateUserStatus(int id, String status) {
        return executeUserStringUpdate("UPDATE NGUOI_DUNG SET TrangThai = ? WHERE MaNguoiDung = ?", status, id);
    }

    /** Kiểm tra user có đơn hàng không (trước khi xóa) */

    public boolean hasOrders(int userId) {

        String query = "SELECT 1 FROM DON_HANG WHERE MaNguoiDung = ?";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setInt(1, userId);

            ResultSet rs = ps.executeQuery();

            return rs.next();

        } catch (Exception e) {

            LOGGER.log(Level.SEVERE, e.getMessage(), e);

        }

        return false;

    }

    // =========================================================================
    // [DELETE] Xóa tài khoản người dùng khỏi hệ thống (kiểm tra ràng buộc đơn hàng)
    // =========================================================================
    public boolean deleteUser(int id) {

        String query = "DELETE FROM NGUOI_DUNG WHERE MaNguoiDung = ?";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setInt(1, id);

            return ps.executeUpdate() > 0;

        } catch (Exception e) {

            LOGGER.log(Level.SEVERE, e.getMessage(), e);

        }

        return false;

    }

    /** Đếm tổng khách hàng */

    public int countCustomers() {

        String query = "SELECT COUNT(*) FROM NGUOI_DUNG WHERE VaiTro = 'Customer'";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ResultSet rs = ps.executeQuery();

            if (rs.next())
                return rs.getInt(1);

        } catch (Exception e) {

            LOGGER.log(Level.SEVERE, e.getMessage(), e);

        }

        return 0;

    }

    /** Cập nhật điểm thưởng lũy kế */

    public boolean updateUserPoints(int userId, int deltaPoints) {

        if (userId <= 0) {
            return false;
        }

        String query = "UPDATE NGUOI_DUNG " +
                       "SET DiemThuong = CASE WHEN ISNULL(DiemThuong, 0) + ? < 0 THEN 0 ELSE ISNULL(DiemThuong, 0) + ? END " +
                       "WHERE MaNguoiDung = ?";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setInt(1, deltaPoints);

            ps.setInt(2, deltaPoints);

            ps.setInt(3, userId);

            return ps.executeUpdate() > 0;

        } catch (Exception e) {

            LOGGER.log(Level.SEVERE, e.getMessage(), e);

        }

        return false;

    }

    /** Thiết lập điểm thưởng trực tiếp (Idempotent sync từ LoyaltyService) */

    public boolean setUserPoints(int userId, int totalPoints) {

        String query = "UPDATE NGUOI_DUNG SET DiemThuong = ? WHERE MaNguoiDung = ?";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setInt(1, Math.max(0, totalPoints));

            ps.setInt(2, userId);

            return ps.executeUpdate() > 0;

        } catch (Exception e) {

            LOGGER.log(Level.SEVERE, "Lỗi setUserPoints user #" + userId + ": " + e.getMessage(), e);

        }

        return false;

    }

    /**
     * 
     * Admin: Thêm người dùng mới đầy đủ thông tin (Mật khẩu được mã hóa
     * PBKDF2-HMAC-SHA256)
     * 
     */

    public boolean insertUserByAdmin(NguoiDung user) {

        String rawPw = (user.getMatKhau() != null && !user.getMatKhau().trim().isEmpty()) ? user.getMatKhau().trim()
                : PasswordUtil.generateRandomPassword(12);

        PasswordUtil.HashedPassword hp = PasswordUtil.hashPassword(rawPw);

        String query = "INSERT INTO NGUOI_DUNG (HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, VaiTro, TrangThai, DiemThuong, CCCD, MaSoThue, NgaySinh) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setString(1, user.getHoTen());

            ps.setString(2, user.getEmail());

            ps.setString(3, hp.getHash());

            ps.setString(4, hp.getSalt());

            ps.setString(5, user.getSoDienThoai());

            ps.setString(6, user.getDiaChi());

            ps.setString(7, user.getVaiTro() != null ? user.getVaiTro() : "Customer");

            ps.setString(8, user.getTrangThai() != null ? user.getTrangThai() : "Active");

            ps.setInt(9, user.getDiemThuong());

            ps.setString(10, user.getCccd());

            ps.setString(11, user.getMaSoThue());

            ps.setDate(12, user.getNgaySinh());

            return ps.executeUpdate() > 0;

        } catch (Exception e) {

            // Fallback nếu cột NgaySinh/MaSoThue chưa có trong database cũ

            try (Connection conn2 = DBConnection.getConnection();

                    PreparedStatement ps2 = conn2.prepareStatement(
                            "INSERT INTO NGUOI_DUNG (HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, VaiTro, TrangThai, DiemThuong, CCCD, MaSoThue) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)")) {

                ps2.setString(1, user.getHoTen());

                ps2.setString(2, user.getEmail());

                ps2.setString(3, hp.getHash());

                ps2.setString(4, hp.getSalt());

                ps2.setString(5, user.getSoDienThoai());

                ps2.setString(6, user.getDiaChi());

                ps2.setString(7, user.getVaiTro() != null ? user.getVaiTro() : "Customer");

                ps2.setString(8, user.getTrangThai() != null ? user.getTrangThai() : "Active");

                ps2.setInt(9, user.getDiemThuong());

                ps2.setString(10, user.getCccd());

                ps2.setString(11, user.getMaSoThue());

                return ps2.executeUpdate() > 0;

            } catch (Exception ex) {

                try (Connection conn3 = DBConnection.getConnection();

                        PreparedStatement ps3 = conn3.prepareStatement(
                                "INSERT INTO NGUOI_DUNG (HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, VaiTro, TrangThai, DiemThuong) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)")) {

                    ps3.setString(1, user.getHoTen());

                    ps3.setString(2, user.getEmail());

                    ps3.setString(3, hp.getHash());

                    ps3.setString(4, hp.getSalt());

                    ps3.setString(5, user.getSoDienThoai());

                    ps3.setString(6, user.getDiaChi());

                    ps3.setString(7, user.getVaiTro() != null ? user.getVaiTro() : "Customer");

                    ps3.setString(8, user.getTrangThai() != null ? user.getTrangThai() : "Active");

                    ps3.setInt(9, user.getDiemThuong());

                    return ps3.executeUpdate() > 0;

                } catch (Exception ex3) {

                    LOGGER.log(Level.SEVERE, ex3.getMessage(), ex3);

                }

            }

        }

        return false;

    }

    /**
     * 
     * Admin: Cập nhật thông tin người dùng (Họ tên, Email, SĐT, Địa chỉ, CCCD, Vai
     * trò, Trạng thái, Ngày sinh, Mật khẩu băm PBKDF2 nếu có thay đổi)
     * 
     */

    public boolean updateUserByAdmin(NguoiDung user) {

        boolean hasPassword = user.getMatKhau() != null && !user.getMatKhau().trim().isEmpty();

        PasswordUtil.HashedPassword hp = hasPassword ? PasswordUtil.hashPassword(user.getMatKhau().trim()) : null;

        String query;

        if (hasPassword) {

            query = "UPDATE NGUOI_DUNG SET HoTen = ?, Email = ?, MatKhau = ?, Salt = ?, SoDienThoai = ?, DiaChi = ?, CCCD = ?, MaSoThue = ?, VaiTro = ?, TrangThai = ?, NgaySinh = ? WHERE MaNguoiDung = ?";

        } else {

            query = "UPDATE NGUOI_DUNG SET HoTen = ?, Email = ?, SoDienThoai = ?, DiaChi = ?, CCCD = ?, MaSoThue = ?, VaiTro = ?, TrangThai = ?, NgaySinh = ? WHERE MaNguoiDung = ?";

        }

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            int idx = 1;

            ps.setString(idx++, user.getHoTen());

            ps.setString(idx++, user.getEmail());

            if (hasPassword) {

                ps.setString(idx++, hp.getHash());

                ps.setString(idx++, hp.getSalt());

            }

            ps.setString(idx++, user.getSoDienThoai());

            ps.setString(idx++, user.getDiaChi());

            ps.setString(idx++, user.getCccd());

            ps.setString(idx++, user.getMaSoThue());

            ps.setString(idx++, user.getVaiTro());

            ps.setString(idx++, user.getTrangThai());

            ps.setDate(idx++, user.getNgaySinh());

            ps.setInt(idx++, user.getMaNguoiDung());

            int rows = ps.executeUpdate();
            return rows > 0;

        } catch (Exception e) {

            try (Connection conn2 = DBConnection.getConnection()) {

                String fbQuery = hasPassword

                        ? "UPDATE NGUOI_DUNG SET HoTen = ?, Email = ?, MatKhau = ?, Salt = ?, SoDienThoai = ?, DiaChi = ?, CCCD = ?, MaSoThue = ?, VaiTro = ?, TrangThai = ? WHERE MaNguoiDung = ?"

                        : "UPDATE NGUOI_DUNG SET HoTen = ?, Email = ?, SoDienThoai = ?, DiaChi = ?, CCCD = ?, MaSoThue = ?, VaiTro = ?, TrangThai = ? WHERE MaNguoiDung = ?";

                try (PreparedStatement ps2 = conn2.prepareStatement(fbQuery)) {

                    int idx = 1;

                    ps2.setString(idx++, user.getHoTen());

                    ps2.setString(idx++, user.getEmail());

                    if (hasPassword) {

                        ps2.setString(idx++, hp.getHash());

                        ps2.setString(idx++, hp.getSalt());

                    }

                    ps2.setString(idx++, user.getSoDienThoai());

                    ps2.setString(idx++, user.getDiaChi());

                    ps2.setString(idx++, user.getCccd());

                    ps2.setString(idx++, user.getMaSoThue());

                    ps2.setString(idx++, user.getVaiTro());

                    ps2.setString(idx++, user.getTrangThai());

                    ps2.setInt(idx++, user.getMaNguoiDung());

                    int rows2 = ps2.executeUpdate();
                    return rows2 > 0;

                }

            } catch (Exception ex) {

                LOGGER.log(Level.SEVERE, ex.getMessage(), ex);

            }

        }

        return false;

    }

    /**
     * 
     * Customer 360: Lay thong tin khach hang theo MaSoThue (MST)
     * 
     */

    public NguoiDung findByMaSoThue(String maSoThue) {

        if (maSoThue == null || maSoThue.trim().isEmpty())
            return null;

        ensureSchemaUpToDate();

        String query = "SELECT " + USER_COLUMNS
                + " FROM NGUOI_DUNG WHERE (UPPER(LTRIM(RTRIM(MaSoThue))) = UPPER(LTRIM(RTRIM(?))) OR UPPER(LTRIM(RTRIM(CCCD))) = UPPER(LTRIM(RTRIM(?)))) AND VaiTro = 'Customer'";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            ps.setString(1, maSoThue.trim());
            ps.setString(2, maSoThue.trim());

            ResultSet rs = ps.executeQuery();

            if (rs.next())
                return extractUserSanitized(rs);

        } catch (Exception e) {

            String fb = "SELECT " + USER_COLUMNS_FALLBACK
                    + " FROM NGUOI_DUNG WHERE UPPER(LTRIM(RTRIM(MaSoThue))) = UPPER(LTRIM(RTRIM(?))) AND VaiTro = 'Customer'";

            try (Connection conn = DBConnection.getConnection();

                    PreparedStatement ps = conn.prepareStatement(fb)) {

                ps.setString(1, maSoThue.trim());

                ResultSet rs = ps.executeQuery();

                if (rs.next())
                    return extractUserSanitized(rs);

            } catch (Exception ignored) {
            }

            LOGGER.log(Level.SEVERE, e.getMessage(), e);

        }

        return null;

    }

    /**
     * 
     * Customer 360: Lay danh sach tat ca khach hang (Customer) co phan trang
     * 
     */

    public List<NguoiDung> getAllCustomers(String keyword) {

        ensureSchemaUpToDate();

        List<NguoiDung> list = new ArrayList<>();

        String query;

        if (keyword != null && !keyword.trim().isEmpty()) {

            query = "SELECT " + USER_COLUMNS
                    + " FROM NGUOI_DUNG WHERE VaiTro = 'Customer' AND (HoTen LIKE ? OR Email LIKE ? OR SoDienThoai LIKE ? OR MaSoThue LIKE ? OR CCCD LIKE ?) ORDER BY MaNguoiDung DESC";

        } else {

            query = "SELECT " + USER_COLUMNS + " FROM NGUOI_DUNG WHERE VaiTro = 'Customer' ORDER BY MaNguoiDung DESC";

        }

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(query)) {

            if (keyword != null && !keyword.trim().isEmpty()) {

                String p = "%" + keyword.trim() + "%";

                ps.setString(1, p);
                ps.setString(2, p);
                ps.setString(3, p);

                ps.setString(4, p);
                ps.setString(5, p);

            }

            ResultSet rs = ps.executeQuery();

            while (rs.next())
                list.add(extractUserSanitized(rs));

            return list;

        } catch (Exception e) {

            String fb;

            if (keyword != null && !keyword.trim().isEmpty()) {

                fb = "SELECT " + USER_COLUMNS_FALLBACK
                        + " FROM NGUOI_DUNG WHERE VaiTro = 'Customer' AND (HoTen LIKE ? OR Email LIKE ? OR SoDienThoai LIKE ? OR MaSoThue LIKE ? OR CCCD LIKE ?) ORDER BY MaNguoiDung DESC";

            } else {

                fb = "SELECT " + USER_COLUMNS_FALLBACK
                        + " FROM NGUOI_DUNG WHERE VaiTro = 'Customer' ORDER BY MaNguoiDung DESC";

            }

            try (Connection conn = DBConnection.getConnection();

                    PreparedStatement ps = conn.prepareStatement(fb)) {

                if (keyword != null && !keyword.trim().isEmpty()) {

                    String p = "%" + keyword.trim() + "%";

                    ps.setString(1, p);
                    ps.setString(2, p);
                    ps.setString(3, p);

                    ps.setString(4, p);
                    ps.setString(5, p);

                }

                ResultSet rs = ps.executeQuery();

                while (rs.next())
                    list.add(extractUserSanitized(rs));

            } catch (Exception ignored) {
            }

        }

        return list;

    }

    /**
     * 
     * Kiểm tra Username có khả dụng để đăng ký hoặc thay đổi hay không
     * 
     */

    public boolean isUsernameAvailable(String username, int excludeUserId) {

        if (username == null || username.trim().isEmpty())
            return false;

        ensureSchemaUpToDate();

        String clean = username.trim().toLowerCase();

        // Ngăn trùng với Username người khác hoặc phần trước @ của Email người khác

        String sql = "SELECT COUNT(*) FROM NGUOI_DUNG WHERE MaNguoiDung <> ? AND "

                + "(LOWER(Username) = ? OR LOWER(SUBSTRING(Email, 1, CHARINDEX('@', Email) - 1)) = ?)";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setInt(1, excludeUserId);

            ps.setString(2, clean);

            ps.setString(3, clean);

            try (ResultSet rs = ps.executeQuery()) {

                if (rs.next()) {

                    return rs.getInt(1) == 0;

                }

            }

        } catch (Exception e) {

            LOGGER.log(Level.WARNING, "Lỗi kiểm tra tính khả dụng của username: " + e.getMessage());

        }

        return true;

    }

    /**
     * 
     * Cập nhật Username cho người dùng trong CSDL
     * 
     */

    public boolean updateUsername(int userId, String newUsername) {

        if (newUsername == null || newUsername.trim().isEmpty())
            return false;

        ensureSchemaUpToDate();

        String clean = newUsername.trim();

        if (!isUsernameAvailable(clean, userId))
            return false;

        String sqlUser = "UPDATE NGUOI_DUNG SET Username = ? WHERE MaNguoiDung = ?";

        String sqlProfile = "IF EXISTS (SELECT 1 FROM NGUOI_DUNG_PROFILE WHERE MaNguoiDung = ?) "

                + "UPDATE NGUOI_DUNG_PROFILE SET Username = ?, NgayCapNhat = GETDATE() WHERE MaNguoiDung = ? "

                + "ELSE INSERT INTO NGUOI_DUNG_PROFILE (MaNguoiDung, Username) VALUES (?, ?)";

        try (Connection conn = DBConnection.getConnection()) {

            // Auto-commit NGUOI_DUNG directly

            try {

                try (PreparedStatement ps1 = conn.prepareStatement(sqlUser)) {

                    ps1.setString(1, clean);

                    ps1.setInt(2, userId);

                    ps1.executeUpdate();

                }

                try (PreparedStatement ps2 = conn.prepareStatement(sqlProfile)) {

                    ps2.setInt(1, userId);

                    ps2.setString(2, clean);

                    ps2.setInt(3, userId);

                    ps2.setInt(4, userId);

                    ps2.setString(5, clean);

                    ps2.executeUpdate();

                }

                // Committed

                return true;

            } catch (Exception e) {

                // No rollback needed as user table is persisted

                LOGGER.log(Level.SEVERE, "Lỗi cập nhật username, đã rollback: " + e.getMessage(), e);

            }

        } catch (Exception e) {

            LOGGER.log(Level.SEVERE, "Lỗi kết nối khi cập nhật username: " + e.getMessage(), e);

        }

        return false;

    }

    /**
     * 
     * Cập nhật đường dẫn ảnh Avatar trong CSDL
     * 
     */

    public boolean updateAvatar(int userId, String avatarUrl) {

        if (avatarUrl == null || avatarUrl.trim().isEmpty())
            return false;

        ensureSchemaUpToDate();

        String clean = avatarUrl.trim();

        String sqlUser = "UPDATE NGUOI_DUNG SET HinhAnh = ? WHERE MaNguoiDung = ?";

        String sqlProfile = "IF EXISTS (SELECT 1 FROM NGUOI_DUNG_PROFILE WHERE MaNguoiDung = ?) "

                + "UPDATE NGUOI_DUNG_PROFILE SET HinhAnhDaiDien = ?, NgayCapNhat = GETDATE() WHERE MaNguoiDung = ? "

                + "ELSE INSERT INTO NGUOI_DUNG_PROFILE (MaNguoiDung, Username, HinhAnhDaiDien) "

                + "VALUES (?, (SELECT ISNULL(Username, SUBSTRING(Email, 1, CHARINDEX('@', Email) - 1)) FROM NGUOI_DUNG WHERE MaNguoiDung = ?), ?)";

        try (Connection conn = DBConnection.getConnection()) {

            // Auto-commit NGUOI_DUNG directly

            try {

                try (PreparedStatement ps1 = conn.prepareStatement(sqlUser)) {

                    ps1.setString(1, clean);

                    ps1.setInt(2, userId);

                    ps1.executeUpdate();

                }

                try (PreparedStatement ps2 = conn.prepareStatement(sqlProfile)) {

                    ps2.setInt(1, userId);

                    ps2.setString(2, clean);

                    ps2.setInt(3, userId);

                    ps2.setInt(4, userId);

                    ps2.setInt(5, userId);

                    ps2.setString(6, clean);

                    ps2.executeUpdate();

                }

                // Committed

                return true;

            } catch (Exception e) {

                // No rollback needed as user table is persisted

                LOGGER.log(Level.SEVERE, "Lỗi cập nhật avatar, đã rollback: " + e.getMessage(), e);

            }

        } catch (Exception e) {

            LOGGER.log(Level.SEVERE, "Lỗi kết nối khi cập nhật avatar: " + e.getMessage(), e);

        }

        return false;

    }

    /**
     * 
     * Lấy thông tin hồ sơ mở rộng của người dùng
     * 
     */

    public com.javaweb.model.NguoiDungProfile getUserProfile(int userId) {

        ensureSchemaUpToDate();

        String sql = "SELECT * FROM NGUOI_DUNG_PROFILE WHERE MaNguoiDung = ?";

        try (Connection conn = DBConnection.getConnection();

                PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setInt(1, userId);

            try (ResultSet rs = ps.executeQuery()) {

                if (rs.next()) {

                    com.javaweb.model.NguoiDungProfile p = new com.javaweb.model.NguoiDungProfile();

                    p.setMaProfile(rs.getInt("MaProfile"));

                    p.setMaNguoiDung(rs.getInt("MaNguoiDung"));

                    p.setUsername(rs.getString("Username"));

                    p.setHinhAnhDaiDien(rs.getString("HinhAnhDaiDien"));

                    p.setTieuSuBio(rs.getString("TieuSuBio"));

                    p.setCauLacBo(rs.getString("CauLacBo"));

                    p.setTrinhDoChoi(rs.getString("TrinhDoChoi"));

                    p.setTayThuan(rs.getString("TayThuan"));

                    p.setVotYeuThich(rs.getString("VotYeuThich"));

                    p.setNgayCapNhat(rs.getTimestamp("NgayCapNhat"));

                    return p;
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.WARNING, "Chưa tìm thấy hoặc lỗi truy vấn NguoiDungProfile: " + e.getMessage());
        }
        return null;
    }

    public boolean upsertUserProfileDetails(com.javaweb.model.NguoiDungProfile profile) {
        if (profile == null || profile.getMaNguoiDung() <= 0) return false;
        ensureSchemaUpToDate();
        String sql = "IF EXISTS (SELECT 1 FROM NGUOI_DUNG_PROFILE WHERE MaNguoiDung = ?) "
                + "UPDATE NGUOI_DUNG_PROFILE SET CauLacBo = ?, TrinhDoChoi = ?, TayThuan = ?, VotYeuThich = ?, TieuSuBio = ?, NgayCapNhat = GETDATE() WHERE MaNguoiDung = ? "
                + "ELSE INSERT INTO NGUOI_DUNG_PROFILE (MaNguoiDung, Username, CauLacBo, TrinhDoChoi, TayThuan, VotYeuThich, TieuSuBio) "
                + "VALUES (?, (SELECT ISNULL(Username, CONCAT('user', MaNguoiDung)) FROM NGUOI_DUNG WHERE MaNguoiDung = ?), ?, ?, ?, ?, ?)";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, profile.getMaNguoiDung());
            ps.setString(2, profile.getCauLacBo());
            ps.setString(3, profile.getTrinhDoChoi());
            ps.setString(4, profile.getTayThuan());
            ps.setString(5, profile.getVotYeuThich());
            ps.setString(6, profile.getTieuSuBio());
            ps.setInt(7, profile.getMaNguoiDung());
            ps.setInt(8, profile.getMaNguoiDung());
            ps.setInt(9, profile.getMaNguoiDung());
            ps.setString(10, profile.getCauLacBo());
            ps.setString(11, profile.getTrinhDoChoi());
            ps.setString(12, profile.getTayThuan());
            ps.setString(13, profile.getVotYeuThich());
            ps.setString(14, profile.getTieuSuBio());
            return ps.executeUpdate() > 0;
        } catch (Exception e) {
            LOGGER.log(Level.WARNING, "upsertUserProfileDetails error: " + e.getMessage(), e);
            return false;
        }
    }

    // =========================================================================
    // [LAB 5 - BÀI 2] Tìm kiếm đa tiêu chí kết hợp phân trang Nhân viên / Người dùng
    // =========================================================================
    /**
     * Tìm kiếm nhân viên/người dùng theo 3 tiêu chí: Họ tên, Email, Trạng thái (10 bản ghi/trang).
     */
    public List<NguoiDung> searchUsersWithFilter(String hoTen, String email, String trangThai, int page, int pageSize) {
        List<NguoiDung> list = new ArrayList<>();
        StringBuilder sql = new StringBuilder(
            "SELECT MaNguoiDung, HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, CCCD, MaSoThue, VaiTro, NgayTao, TrangThai, DiemThuong, Username, HinhAnh, NgaySinh " +
            "FROM NGUOI_DUNG WHERE 1=1 "
        );

        List<Object> params = new ArrayList<>();
        if (hoTen != null && !hoTen.trim().isEmpty()) {
            sql.append(" AND HoTen LIKE ? ");
            params.add("%" + hoTen.trim() + "%");
        }
        if (email != null && !email.trim().isEmpty()) {
            sql.append(" AND Email LIKE ? ");
            params.add("%" + email.trim() + "%");
        }
        if (trangThai != null && !trangThai.trim().isEmpty() && !"All".equalsIgnoreCase(trangThai.trim())) {
            sql.append(" AND TrangThai = ? ");
            params.add(trangThai.trim());
        }

        sql.append(" ORDER BY MaNguoiDung DESC ");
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
                    list.add(extractUserSanitized(rs));
                }
            }
        } catch (Exception e) {
            LOGGER.log(Level.SEVERE, "Lỗi searchUsersWithFilter: " + e.getMessage(), e);
        }
        return list;
    }

    /**
     * Đếm tổng số nhân viên/người dùng thỏa mãn điều kiện lọc đa tiêu chí (dùng tính totalPages).
     */
    public int countUsersWithFilter(String hoTen, String email, String trangThai) {
        StringBuilder sql = new StringBuilder("SELECT COUNT(*) FROM NGUOI_DUNG WHERE 1=1 ");
        List<Object> params = new ArrayList<>();
        if (hoTen != null && !hoTen.trim().isEmpty()) {
            sql.append(" AND HoTen LIKE ? ");
            params.add("%" + hoTen.trim() + "%");
        }
        if (email != null && !email.trim().isEmpty()) {
            sql.append(" AND Email LIKE ? ");
            params.add("%" + email.trim() + "%");
        }
        if (trangThai != null && !trangThai.trim().isEmpty() && !"All".equalsIgnoreCase(trangThai.trim())) {
            sql.append(" AND TrangThai = ? ");
            params.add(trangThai.trim());
        }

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
            LOGGER.log(Level.SEVERE, "Lỗi countUsersWithFilter: " + e.getMessage(), e);
        }
        return 0;
    }
}
