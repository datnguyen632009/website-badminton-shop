-- =========================================================================
-- LAB 3 - BÀI 1: THIẾT KẾ & TẠO CƠ SỞ DỮ LIỆU TRÊN MICROSOFT SQL SERVER 2022
-- HỆ THỐNG: WEBSITE BÁN VỢT CẦU LÔNG VÀ DỊCH VỤ KỸ THUẬT (BADMINTON SHOP)
-- DATABASE: BadmintonShopDB (Đầy đủ 16 bảng nghiệp vụ cốt lõi chuẩn 3NF)
-- =========================================================================

IF NOT EXISTS (SELECT 1 FROM sys.databases WHERE name = 'BadmintonShopDB')
BEGIN
    CREATE DATABASE BadmintonShopDB;
END;
GO

USE BadmintonShopDB;
GO

SET ANSI_NULLS ON;
GO
SET QUOTED_IDENTIFIER ON;
GO

-- PHẦN 1: CẤU TRÚC 16 BẢNG NGHIỆP VỤ CỐT LÕI (PK, FK, UNIQUE, CHECK)
-- 1. Bảng NGUOI_DUNG
CREATE TABLE NGUOI_DUNG (
MaNguoiDung INT IDENTITY(1,1) PRIMARY KEY,
HoTen NVARCHAR(100) NOT NULL,
Email VARCHAR(100) NOT NULL UNIQUE,
MatKhau VARCHAR(255) NOT NULL,
Salt VARCHAR(255) NOT NULL,
SoDienThoai VARCHAR(15),
DiaChi NVARCHAR(255),
CCCD VARCHAR(20),
MaSoThue VARCHAR(30),
VaiTro NVARCHAR(50) DEFAULT 'Customer' CHECK (VaiTro IN ('Admin', 'Customer')),
TrangThai NVARCHAR(20) DEFAULT 'Active', -- 'Active' hoặc 'Locked'
DiemThuong INT DEFAULT 0,
NgayTao DATETIME DEFAULT GETDATE(),
NgaySinh DATE NULL, -- Ngày tháng năm sinh khách hàng (kiểm tra đủ 18 tuổi)
Username VARCHAR(50) NULL,
HinhAnh NVARCHAR(500) NULL
);
GO

-- 2. Bảng DANH_MUC
CREATE TABLE DANH_MUC (
MaDanhMuc INT IDENTITY(1,1) PRIMARY KEY,
TenDanhMuc NVARCHAR(100) NOT NULL,
MoTa NVARCHAR(500)
);
GO

-- 3. Bảng SAN_PHAM
CREATE TABLE SAN_PHAM (
MaSanPham INT IDENTITY(1,1) PRIMARY KEY,
MaDanhMuc INT NOT NULL,
TenSanPham NVARCHAR(200) NOT NULL,
MoTa NVARCHAR(MAX),
Gia DECIMAL(18,2) NOT NULL,
SoLuongTon INT NOT NULL DEFAULT 0,
ThuongHieu NVARCHAR(100),
LoaiVot NVARCHAR(50),
DoCung NVARCHAR(50),
ChatLieu NVARCHAR(100),
TrongLuong NVARCHAR(50),
TrangThai NVARCHAR(20) DEFAULT 'Active', -- 'Active' hoặc 'Hidden'
DacTinhThucChien NVARCHAR(MAX) NULL,
NgayCapNhat DATETIME DEFAULT GETDATE(),
FOREIGN KEY (MaDanhMuc) REFERENCES DANH_MUC(MaDanhMuc)
);
GO

-- Đảm bảo tương thích di chuyển cột DacTinhThucChien (Idempotent Migration)
IF COL_LENGTH('SAN_PHAM', 'DacTinhThucChien') IS NULL
BEGIN
    ALTER TABLE SAN_PHAM ADD DacTinhThucChien NVARCHAR(MAX);
END;
GO

-- 4. Bảng HINH_ANH_SAN_PHAM
CREATE TABLE HINH_ANH_SAN_PHAM (
MaHinhAnh INT IDENTITY(1,1) PRIMARY KEY,
MaSanPham INT NOT NULL,
DuongDanAnh NVARCHAR(500) NOT NULL,
LaAnhChinh BIT DEFAULT 0,
FOREIGN KEY (MaSanPham) REFERENCES SAN_PHAM(MaSanPham) ON DELETE CASCADE
);
GO

-- 5. Bảng MA_GIAM_GIA
CREATE TABLE MA_GIAM_GIA (
MaGiamGia INT IDENTITY(1,1) PRIMARY KEY,
MaCode VARCHAR(50) NOT NULL UNIQUE,
GiaTriGiam DECIMAL(18,2) NOT NULL,
LoaiGiamGia INT DEFAULT 0, -- 0: Số tiền (VND), 1: Phần trăm (%)
NgayHetHan DATETIME NOT NULL,
SoLuongDung INT NOT NULL DEFAULT 0,
IsFlashSale BIT DEFAULT 0, -- 0: Giảm giá thường, 1: Flash Sale
NgayBatDau DATETIME NULL,  -- Thời gian bắt đầu Flash Sale
DonToiThieu DECIMAL(18,2) DEFAULT 0 -- Giá trị đơn hàng tối thiểu áp dụng mã
);
GO

-- 6. Bảng GIO_HANG
CREATE TABLE GIO_HANG (
MaGioHang INT IDENTITY(1,1) PRIMARY KEY,
MaNguoiDung INT NOT NULL UNIQUE,
NgayTao DATETIME DEFAULT GETDATE(),
FOREIGN KEY (MaNguoiDung) REFERENCES NGUOI_DUNG(MaNguoiDung) ON DELETE CASCADE
);
GO

-- 7. Bảng CHI_TIET_GIO_HANG
CREATE TABLE CHI_TIET_GIO_HANG (
MaChiTietGioHang INT IDENTITY(1,1) PRIMARY KEY,
MaGioHang INT NOT NULL,
MaSanPham INT NOT NULL,
SoLuong INT NOT NULL DEFAULT 1,
FOREIGN KEY (MaGioHang) REFERENCES GIO_HANG(MaGioHang) ON DELETE CASCADE,
FOREIGN KEY (MaSanPham) REFERENCES SAN_PHAM(MaSanPham)
);
GO

-- 8. Bảng DON_HANG
CREATE TABLE DON_HANG (
MaDonHang INT IDENTITY(1,1) PRIMARY KEY,
MaNguoiDung INT NOT NULL,
MaGiamGia INT,
TongTien DECIMAL(18,2) NOT NULL,
TrangThaiDonHang NVARCHAR(50) DEFAULT N'Chờ xác nhận', -- 'Chờ xác nhận', 'Đang xử lý', 'Đang giao hàng', 'Hoàn thành', 'Đã hủy'
DiaChiGiaoHang NVARCHAR(255) NOT NULL,
SoDienThoaiNhan VARCHAR(15) NOT NULL,
GhiChu NVARCHAR(500),
LyDoHuy NVARCHAR(500),
PhuongThucThanhToan NVARCHAR(50) DEFAULT 'COD', -- 'COD', 'Chuyển khoản QR'
TrangThaiThanhToan NVARCHAR(50) DEFAULT N'Chưa thanh toán', -- 'Chưa thanh toán', 'Chờ xác nhận', 'Đã thanh toán', 'Từ chối'
NgayDat DATETIME DEFAULT GETDATE(),
FOREIGN KEY (MaNguoiDung) REFERENCES NGUOI_DUNG(MaNguoiDung),
FOREIGN KEY (MaGiamGia) REFERENCES MA_GIAM_GIA(MaGiamGia)
);
GO

-- 9. Bảng CHI_TIET_DON_HANG
CREATE TABLE CHI_TIET_DON_HANG (
MaChiTietDonHang INT IDENTITY(1,1) PRIMARY KEY,
MaDonHang INT NOT NULL,
MaSanPham INT NOT NULL,
SoLuong INT NOT NULL,
GiaBan DECIMAL(18,2) NOT NULL,
FOREIGN KEY (MaDonHang) REFERENCES DON_HANG(MaDonHang) ON DELETE CASCADE,
FOREIGN KEY (MaSanPham) REFERENCES SAN_PHAM(MaSanPham)
);
GO

-- 10. Bảng THANH_TOAN
CREATE TABLE THANH_TOAN (
MaThanhToan INT IDENTITY(1,1) PRIMARY KEY,
MaDonHang INT NOT NULL UNIQUE,
MaGiaoDich VARCHAR(100),
PhuongThucThanhToan NVARCHAR(50) NOT NULL,
TrangThai NVARCHAR(50) DEFAULT N'Chưa thanh toán',
ThoiGianThanhToan DATETIME,
FOREIGN KEY (MaDonHang) REFERENCES DON_HANG(MaDonHang) ON DELETE CASCADE
);
GO

-- 11. Bảng DANH_GIA
CREATE TABLE DANH_GIA (
MaDanhGia INT IDENTITY(1,1) PRIMARY KEY,
MaNguoiDung INT NOT NULL,
MaSanPham INT NOT NULL,
SoDiemDanhGia INT CHECK(SoDiemDanhGia BETWEEN 1 AND 5),
BinhLuan NVARCHAR(MAX),
NgayGuiDanhGia DATETIME DEFAULT GETDATE(),
FOREIGN KEY (MaNguoiDung) REFERENCES NGUOI_DUNG(MaNguoiDung),
FOREIGN KEY (MaSanPham) REFERENCES SAN_PHAM(MaSanPham)
);
GO


-- 19. Bảng HOA_DON
CREATE TABLE HOA_DON (
MaHoaDon INT IDENTITY(1,1) PRIMARY KEY,
MaDonHang INT NOT NULL UNIQUE,
SoHoaDon VARCHAR(50) NOT NULL UNIQUE,
MauSo VARCHAR(20) NOT NULL DEFAULT '01GTKT0/001',
KyHieu VARCHAR(20) NOT NULL DEFAULT 'SM/26E',
MaTraCuu VARCHAR(50) NOT NULL UNIQUE,
MaNguoiDung INT NOT NULL,
-- Snapshot Người Bán
TenNguoiBan NVARCHAR(200) NOT NULL,
MaSoThueNguoiBan VARCHAR(50) NOT NULL,
DiaChiNguoiBan NVARCHAR(255) NOT NULL,
SoDienThoaiNguoiBan VARCHAR(20) NOT NULL,
EmailNguoiBan VARCHAR(100) NOT NULL,
-- Snapshot Người Mua (Khách hàng)
TenKhachHang NVARCHAR(100) NOT NULL,
MaKhachHang VARCHAR(20) NOT NULL,
SoDienThoaiKhachHang VARCHAR(20) NOT NULL,
EmailKhachHang VARCHAR(100),
DiaChiKhachHang NVARCHAR(255),
MaSoThueKhachHang VARCHAR(50),
CCCD VARCHAR(20),
-- Phương thức thanh toán & Tài chính
PhuongThucThanhToan NVARCHAR(50) NOT NULL,
TongTienHang DECIMAL(18,2) NOT NULL,
TienGiam DECIMAL(18,2) NOT NULL DEFAULT 0,
PhiVanChuyen DECIMAL(18,2) NOT NULL DEFAULT 0,
TongThanhToan DECIMAL(18,2) NOT NULL,
TrangThai NVARCHAR(50) DEFAULT N'Đã phát hành',
NgayLap DATETIME DEFAULT GETDATE(),
FOREIGN KEY (MaDonHang) REFERENCES DON_HANG(MaDonHang),
FOREIGN KEY (MaNguoiDung) REFERENCES NGUOI_DUNG(MaNguoiDung)
);
GO

-- 20. Bảng HOA_DON_CHI_TIET
CREATE TABLE HOA_DON_CHI_TIET (
MaHoaDonChiTiet INT IDENTITY(1,1) PRIMARY KEY,
MaHoaDon INT NOT NULL,
MaSanPham INT NOT NULL,
TenSanPhamSnapshot NVARCHAR(200) NOT NULL,
MaSanPhamSnapshot VARCHAR(50),
SoLuong INT NOT NULL CHECK(SoLuong > 0),
DonGia DECIMAL(18,2) NOT NULL CHECK(DonGia >= 0),
ThanhTien DECIMAL(18,2) NOT NULL CHECK(ThanhTien >= 0),
FOREIGN KEY (MaHoaDon) REFERENCES HOA_DON(MaHoaDon) ON DELETE CASCADE,
FOREIGN KEY (MaSanPham) REFERENCES SAN_PHAM(MaSanPham)
);
GO

-- 21. Bảng BAO_HANH_SAN_PHAM
CREATE TABLE BAO_HANH_SAN_PHAM (
MaBaoHanh INT IDENTITY(1,1) PRIMARY KEY,
SerialVot VARCHAR(100) NOT NULL UNIQUE,
MaDonHang INT NULL,
MaKhachHang INT NULL,
MaSanPham INT NULL,
TenSanPham NVARCHAR(200) NOT NULL,
NgayKichHoat DATETIME DEFAULT GETDATE(),
ThoiHanThang INT DEFAULT 12,
NgayHetHan DATETIME NULL,
TrangThai NVARCHAR(50) DEFAULT 'HIEU_LUC', -- 'HIEU_LUC', 'DANG_XU_LY', 'DUOC_BAO_HANH', 'TU_CHOI_BAO_HANH', 'HET_HAN'
LyDoBaoHanh NVARCHAR(500) NULL,
KetQuaThamDinh NVARCHAR(500) NULL,
MaDinhDanhDH NVARCHAR(200) NULL,
NgayHenTra DATETIME NULL,
MaPhieuBaoHanh VARCHAR(50) NULL,
FOREIGN KEY (MaKhachHang) REFERENCES NGUOI_DUNG(MaNguoiDung),
FOREIGN KEY (MaDonHang) REFERENCES DON_HANG(MaDonHang),
FOREIGN KEY (MaSanPham) REFERENCES SAN_PHAM(MaSanPham)
);
GO


-- 23. Bảng DICH_VU_DAN_CUOC
CREATE TABLE DICH_VU_DAN_CUOC (
MaPhieuDan INT IDENTITY(1,1) PRIMARY KEY,
MaKhachHang INT NULL,
MaSanPham INT NULL,
TenKhachHang NVARCHAR(150) NOT NULL,
SoDienThoai VARCHAR(20) NOT NULL,
TenVot NVARCHAR(200) NOT NULL,
LoaiCuoc NVARCHAR(100) NOT NULL,
SoKyCangKg DECIMAL(4,1) NOT NULL,
SoKyCangLbs DECIMAL(4,1) NOT NULL,
KieuDan NVARCHAR(50) DEFAULT '4 Nút',
KyThuatVien NVARCHAR(100) NULL,
GiaCuoc DECIMAL(18,2) DEFAULT 0,
TienCong DECIMAL(18,2) DEFAULT 0,
TongChiPhi DECIMAL(18,2) DEFAULT 0,
TrangThai NVARCHAR(50) DEFAULT 'TIEP_NHAN', -- 'CHO_BAO_GIA', 'CHO_THANH_TOAN', 'DA_THANH_TOAN', 'TIEP_NHAN', 'DANG_DAN', 'HOAN_THANH', 'DA_TRA_KHACH'
DaThanhToan BIT DEFAULT 0,
PhuongThucThanhToan NVARCHAR(50) NULL,
NgayTiepNhan DATETIME DEFAULT GETDATE(),
NgayHenTra DATETIME NULL,
GhiChu NVARCHAR(500) NULL,
FOREIGN KEY (MaKhachHang) REFERENCES NGUOI_DUNG(MaNguoiDung),
FOREIGN KEY (MaSanPham) REFERENCES SAN_PHAM(MaSanPham)
);
GO


CREATE TABLE NHA_CUNG_CAP (
MaNCC INT IDENTITY(1,1) PRIMARY KEY,
MaNhaCungCap NVARCHAR(50) NULL,
TenNCC NVARCHAR(255) NOT NULL,
NguoiLienHe NVARCHAR(100) NULL,
MaSoThue VARCHAR(30) NULL,
SoDienThoai VARCHAR(20) NULL,
Email VARCHAR(100) NULL,
DiaChi NVARCHAR(500) NULL,
HangPhanPhoi NVARCHAR(100) NULL,
TrangThai INT DEFAULT 1,
NgayTao DATETIME DEFAULT GETDATE()
);
GO

-- 26. Bảng PHIEU_NHAP_KHO
CREATE TABLE PHIEU_NHAP_KHO (
MaPhieuNhap INT IDENTITY(1,1) PRIMARY KEY,
MaNCC INT NOT NULL,
TenNCC NVARCHAR(255) NULL,
MaNguoiNhap INT NULL,
NgayNhap DATETIME DEFAULT GETDATE(),
TongTienNhap DECIMAL(18,2) DEFAULT 0,
TrangThaiThanhToan VARCHAR(50) DEFAULT 'CHUA_THANH_TOAN',
GhiChu NVARCHAR(500) NULL
);
GO

-- 27. Bảng CHI_TIET_PHIEU_NHAP
CREATE TABLE CHI_TIET_PHIEU_NHAP (
MaChiTiet INT IDENTITY(1,1) PRIMARY KEY,
MaPhieuNhap INT NOT NULL,
MaSanPham INT NOT NULL,
TenSanPham NVARCHAR(255) NULL,
SoLuongNhap INT NOT NULL,
DonGiaNhap DECIMAL(18,2) NOT NULL,
ThanhTien DECIMAL(18,2) NOT NULL,
SoLo VARCHAR(50) NULL,
NgaySanXuat DATE NULL
);
GO


-- PHẦN 3: CHỈ MỤC TỐI ƯU TRUY VẤN (INDEXES - 22 CHỈ MỤC HIỆU NĂNG CAO)
-- =========================================================================
-- 1. Chỉ mục IX_NGUOI_DUNG_Username
SET ANSI_NULLS ON;
GO
SET QUOTED_IDENTIFIER ON;
GO
CREATE UNIQUE NONCLUSTERED INDEX IX_NGUOI_DUNG_Username 
ON NGUOI_DUNG(Username) 
WHERE Username IS NOT NULL;
GO

-- 2. Chỉ mục IX_NGUOI_DUNG_Email
CREATE INDEX IX_NGUOI_DUNG_Email ON NGUOI_DUNG(Email);
GO

-- 3. Chỉ mục IX_SAN_PHAM_MaDanhMuc
CREATE INDEX IX_SAN_PHAM_MaDanhMuc ON SAN_PHAM(MaDanhMuc);
GO

-- 4. Chỉ mục IX_SAN_PHAM_TenSanPham
CREATE INDEX IX_SAN_PHAM_TenSanPham ON SAN_PHAM(TenSanPham);
GO

-- 5. Chỉ mục IX_SAN_PHAM_ThuongHieu
CREATE INDEX IX_SAN_PHAM_ThuongHieu ON SAN_PHAM(ThuongHieu);
GO

-- 6. Chỉ mục IX_SAN_PHAM_Gia
CREATE INDEX IX_SAN_PHAM_Gia ON SAN_PHAM(Gia);
GO

-- 7. Chỉ mục IX_DON_HANG_MaNguoiDung
CREATE INDEX IX_DON_HANG_MaNguoiDung ON DON_HANG(MaNguoiDung);
GO

-- 8. Chỉ mục IX_DON_HANG_NgayDat
CREATE INDEX IX_DON_HANG_NgayDat ON DON_HANG(NgayDat);
GO

-- 9. Chỉ mục IX_DON_HANG_TrangThai
CREATE INDEX IX_DON_HANG_TrangThai ON DON_HANG(TrangThaiDonHang);
GO

-- 10. Chỉ mục IX_DANH_GIA_MaSanPham
CREATE INDEX IX_DANH_GIA_MaSanPham ON DANH_GIA(MaSanPham);
GO

-- 11. Chỉ mục IX_THANH_TOAN_MaDonHang
CREATE INDEX IX_THANH_TOAN_MaDonHang ON THANH_TOAN(MaDonHang);
GO

-- 12. Chỉ mục IX_THONG_BAO_MaNguoiDung
CREATE INDEX IX_THONG_BAO_MaNguoiDung ON THONG_BAO(MaNguoiDung);
GO

-- 13. Chỉ mục IX_PASSWORD_RESET_TOKEN_Hash
CREATE INDEX IX_PASSWORD_RESET_TOKEN_Hash ON PASSWORD_RESET_TOKEN(TokenHash);
GO

-- 14. Chỉ mục IX_HOA_DON_MaTraCuu
CREATE INDEX IX_HOA_DON_MaTraCuu ON HOA_DON(MaTraCuu);
GO

-- 15. Chỉ mục IX_HOA_DON_SoHoaDon
CREATE INDEX IX_HOA_DON_SoHoaDon ON HOA_DON(SoHoaDon);
GO

-- 16. Chỉ mục IX_HOA_DON_MaDonHang
CREATE INDEX IX_HOA_DON_MaDonHang ON HOA_DON(MaDonHang);
GO

-- 17. Chỉ mục IX_HOA_DON_MaNguoiDung
CREATE INDEX IX_HOA_DON_MaNguoiDung ON HOA_DON(MaNguoiDung);
GO

-- 18. Chỉ mục IX_HOA_DON_CHI_TIET_MaHoaDon
CREATE INDEX IX_HOA_DON_CHI_TIET_MaHoaDon ON HOA_DON_CHI_TIET(MaHoaDon);
GO

-- 19. Chỉ mục IX_TIN_NHAN_MaLienHe
CREATE INDEX IX_TIN_NHAN_MaLienHe ON TIN_NHAN_ADMIN(MaLienHe);
GO

-- 20. Chỉ mục IX_TIN_NHAN_NgayGui
CREATE INDEX IX_TIN_NHAN_NgayGui  ON TIN_NHAN_ADMIN(NgayGui DESC);
GO

-- 21. Chỉ mục IX_PROFILE_MaNguoiDung
CREATE INDEX IX_PROFILE_MaNguoiDung ON NGUOI_DUNG_PROFILE(MaNguoiDung);
GO

-- 22. Chỉ mục IX_PROFILE_Username
CREATE INDEX IX_PROFILE_Username ON NGUOI_DUNG_PROFILE(Username);
GO

-- =========================================================================
-- PHẦN 4: TRIGGERS XỬ LÝ LOGIC TỰ ĐỘNG & AUDIT LOG
-- =========================================================================
CREATE OR ALTER TRIGGER TRG_SAN_PHAM_AUDIT
ON SAN_PHAM
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    INSERT INTO LOG_HE_THONG (HanhDong, BangTacDong)
    SELECT 
        N'Cập nhật sản phẩm: ' + i.TenSanPham + N' (Giá cũ: ' + CAST(d.Gia AS NVARCHAR) + N' -> Mới: ' + CAST(i.Gia AS NVARCHAR) + N')',
        'SAN_PHAM'
    FROM inserted i
    JOIN deleted d ON i.MaSanPham = d.MaSanPham;
END;
GO

CREATE OR ALTER TRIGGER TRG_DON_HANG_STATUS
ON DON_HANG
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    IF UPDATE(TrangThaiDonHang)
    BEGIN
        INSERT INTO LOG_HE_THONG (HanhDong, BangTacDong)
        SELECT 
            N'Đơn hàng #' + CAST(i.MaDonHang AS NVARCHAR) + N' đổi trạng thái: ' + d.TrangThaiDonHang + N' -> ' + i.TrangThaiDonHang,
            'DON_HANG'
        FROM inserted i
        JOIN deleted d ON i.MaDonHang = d.MaDonHang;
    END
END;
GO

-- =========================================================================
-- PHẦN 5: VIEWS BÁO CÁO & THỐNG KÊ KINH DOANH
-- =========================================================================
CREATE OR ALTER VIEW V_THONG_KE_TONG_QUAN AS
SELECT 
    (SELECT COUNT(*) FROM NGUOI_DUNG WHERE VaiTro = 'Customer') AS TongKhachHang,
    (SELECT COUNT(*) FROM SAN_PHAM WHERE TrangThai = 'Active') AS TongSanPham,
    (SELECT COUNT(*) FROM DON_HANG) AS TongDonHang,
    (SELECT ISNULL(SUM(TongTien), 0) FROM DON_HANG WHERE TrangThaiDonHang = N'Hoàn thành') AS TongDoanhThu,
    (SELECT COUNT(*) FROM DON_HANG WHERE TrangThaiDonHang = N'Chờ xác nhận') AS DonHangChoXuLy,
    (SELECT COUNT(*) FROM SAN_PHAM WHERE SoLuongTon <= 5 AND TrangThai = 'Active') AS SanPhamSapHetHang;
GO

CREATE OR ALTER VIEW V_SAN_PHAM_BAN_CHAY AS
SELECT TOP 10
    sp.MaSanPham,
    sp.TenSanPham,
    sp.Gia,
    sp.SoLuongTon,
    dm.TenDanhMuc,
    ISNULL(SUM(ct.SoLuong), 0) AS DaBan,
    ISNULL(SUM(ct.SoLuong * ct.GiaBan), 0) AS DoanhThu
FROM SAN_PHAM sp
JOIN DANH_MUC dm ON sp.MaDanhMuc = dm.MaDanhMuc
LEFT JOIN CHI_TIET_DON_HANG ct ON sp.MaSanPham = ct.MaSanPham
LEFT JOIN DON_HANG dh ON ct.MaDonHang = dh.MaDonHang AND dh.TrangThaiDonHang = N'Hoàn thành'
WHERE sp.TrangThai = 'Active'
GROUP BY sp.MaSanPham, sp.TenSanPham, sp.Gia, sp.SoLuongTon, dm.TenDanhMuc
ORDER BY DaBan DESC;
GO

-- =========================================================================
-- PHẦN 6: STORED PROCEDURES PHÂN TÍCH DOANH THU
-- =========================================================================
CREATE OR ALTER PROCEDURE SP_THONG_KE_DOANH_THU
    @TuNgay DATE,
    @DenNgay DATE
AS
BEGIN
    SET NOCOUNT ON;
    SELECT 
        CAST(NgayDat AS DATE) AS Ngay,
        COUNT(*) AS SoDonHang,
        SUM(TongTien) AS DoanhThu,
        AVG(TongTien) AS GiaTriTrungBinh
    FROM DON_HANG
    WHERE TrangThaiDonHang = N'Hoàn thành'
      AND CAST(NgayDat AS DATE) BETWEEN @TuNgay AND @DenNgay
    GROUP BY CAST(NgayDat AS DATE)
    ORDER BY Ngay ASC;
END;
GO

CREATE OR ALTER PROCEDURE SP_DOANH_THU_THEO_THANG
    @Nam INT
AS
BEGIN
    SET NOCOUNT ON;
    SELECT 
        MONTH(NgayDat) AS Thang,
        COUNT(*) AS SoDon,
        SUM(TongTien) AS DoanhThu
    FROM DON_HANG
    WHERE TrangThaiDonHang = N'Hoàn thành'
      AND YEAR(NgayDat) = @Nam
    GROUP BY MONTH(NgayDat)
    ORDER BY Thang;
END;
GO


-- PHẦN 7: DỮ LIỆU BAN ĐẦU HỆ THỐNG (CHỈ GIỮ NGUOI_DUNG, DANH_MUC, SAN_PHAM)
-- =========================================================================

-- 7.1. Tài khoản người dùng chính thức (Mật khẩu mặc định: admin123 | Chuẩn mã hóa PBKDF2)
SET IDENTITY_INSERT NGUOI_DUNG ON;
INSERT INTO NGUOI_DUNG (MaNguoiDung, HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, CCCD, MaSoThue, VaiTro, TrangThai, DiemThuong, NgaySinh, Username, HinhAnh, NgayTao) VALUES 
    (1, N'Quản Trị Viên (Admin Master)', 'admin@badminton.com', 'admin123', '8685fec9ac48a64b480f12964fca5641', '0914340309', N'498/6 Nguyễn Tri Phương, Phường Hòa Cường Bắc, Quận Hải Châu, Thành Phố Đà Nẵng', '048095000001', '0318999888', 'Admin', 'Active', 0, '1995-05-15', 'admin', NULL, '2026-01-01 08:00:00'),
    (2, N'Nguyễn Tiến Đạt', 'datnguyen632009@gmail.com', 'Datnguyen2009@', 'ee199affaa733875ce40367cf795334a', '0914340309', N'498/6 Nguyễn Tri Phương, Phường Hòa Cường Bắc, Quận Hải Châu, Thành Phố Đà Nẵng', '048209002281', '048209002281', 'Customer', 'Active', 400, '2000-08-20', 'datnguyen632009', 'assets/img/profile/2_datnguyen632009.jpg', '2026-01-01 08:00:00');
SET IDENTITY_INSERT NGUOI_DUNG OFF;
GO

-- 7.2. Danh mục sản phẩm (5 Thương hiệu cầu lông hàng đầu thế giới)
SET IDENTITY_INSERT DANH_MUC ON;
INSERT INTO DANH_MUC (MaDanhMuc, TenDanhMuc, MoTa) VALUES
    (1, N'Vợt Cầu Lông Yonex', N'Thương hiệu vợt cầu lông số 1 thế giới đến từ Nhật Bản, dẫn đầu về công nghệ trợ lực và độ chính xác.'),
    (2, N'Vợt Cầu Lông Victor', N'Thương hiệu vợt danh tiếng đến từ Đài Loan, nổi bật với tốc độ vung vợt và khả năng phản tạt chớp nhoáng.'),
    (3, N'Vợt Cầu Lông Li-Ning', N'Thương hiệu thể thao hàng đầu châu Á, nổi tiếng với thiết kế khí động học thoát gió và sức mạnh smash hủy diệt.'),
    (4, N'Vợt Cầu Lông Mizuno', N'Đỉnh cao cơ khí chính xác Nhật Bản, cảm giác chạm cầu đầm chắc và khả năng triệt tiêu rung chấn hoàn hảo.'),
    (5, N'Vợt Cầu Lông Apacs', N'Dòng vợt bền bỉ chịu lực căng siêu khủng, mang lại hiệu năng thi đấu đỉnh cao với mức giá thành tối ưu.');
SET IDENTITY_INSERT DANH_MUC OFF;
GO


SET IDENTITY_INSERT SAN_PHAM ON;
INSERT INTO SAN_PHAM (MaSanPham, MaDanhMuc, TenSanPham, MoTa, Gia, SoLuongTon, ThuongHieu, LoaiVot, DoCung, ChatLieu, TrongLuong, TrangThai, DacTinhThucChien) VALUES
(1, 5, N'Apacs Z Ziggler', N'Khung vợt vát cạnh Compact Quad Voltaic siêu mỏng kết hợp sợi Carbon Toray 40T Nhật Bản giúp gia tăng gia tốc vung vợt chớp nhoáng. Thiết kế nặng đầu chuyên biệt cho lối đánh tấn công dồn dập, bộc phát uy lực đập cầu smash búa bổ khiến đối thủ không kịp trở tay. Thân vợt trợ lực tối ưu với khả năng chịu cân lên tới 38 lbs, đem lại cảm giác đầm tay và độ phản hồi nhạy bén trong mọi pha cầu.', 1650000, 13, N'Apacs', N'Thiên thủ', N'Siêu cứng', N'Carbon Fiber', N'5U (75-79g)', 'Active', N'Khung vợt vát cạnh Compact Quad Voltaic siêu mỏng kết hợp sợi Carbon Toray 40T Nhật Bản giúp gia tăng gia tốc vung vợt chớp nhoáng. Thiết kế nặng đầu chuyên biệt cho lối đánh tấn công dồn dập, bộc phát uy lực đập cầu smash búa bổ khiến đối thủ không kịp trở tay. Thân vợt trợ lực tối ưu với khả năng chịu cân lên tới 38 lbs, đem lại cảm giác đầm tay và độ phản hồi nhạy bén trong mọi pha cầu.'),
(2, 3, N'Li-Ning Aeronaut 9000C', N'Công nghệ rãnh thoát khí Aeronaut độc quyền xẻ dọc khung vợt giúp triệt tiêu sức cản gió và duy trì tốc độ vung vợt mượt mà đỉnh cao. Thân vợt có độ cứng trung bình trợ lực hoàn hảo cho những pha gài cầu tinh tế, phản tạt đôi công chớp nhoáng và đập cầu gập cổ tay hiểm hóc. Hệ thống sợi carbon cấp độ quân sự cùng công nghệ hấp thụ xung chấn Wing Stabilizer mang lại cảm giác cầu chân thật và tiếng nổ đanh giòn mê hoặc.', 2070000, 90, N'Li-Ning', N'Cân bằng', N'Trung bình', N'Carbon Fiber', N'5U (75-79g)', 'Active', N'Công nghệ rãnh thoát khí Aeronaut độc quyền xẻ dọc khung vợt giúp triệt tiêu sức cản gió và duy trì tốc độ vung vợt mượt mà đỉnh cao. Thân vợt có độ cứng trung bình trợ lực hoàn hảo cho những pha gài cầu tinh tế, phản tạt đôi công chớp nhoáng và đập cầu gập cổ tay hiểm hóc. Hệ thống sợi carbon cấp độ quân sự cùng công nghệ hấp thụ xung chấn Wing Stabilizer mang lại cảm giác cầu chân thật và tiếng nổ đanh giòn mê hoặc.'),
(3, 2, N'Victor Auraspeed 90K II', N'Tích hợp cấu trúc khung vát Dynamic-Sword và công nghệ Nano Fortify TR+ cho khả năng tái tạo lực đánh thần tốc sau mỗi cú đánh. Cây vợt là vũ khí tối thượng cho các tay vợt ưa chuộng lối đánh đánh chặn trên lưới, tì đè phản tạt và bọc lót khu vực cuối sân linh hoạt. Trục vợt WES 2.0 đàn hồi vượt trội giúp giải phóng năng lượng smash nhanh như chớp và duy trì độ ổn định tuyệt đối suốt trận đấu.', 3060000, 92, N'Victor', N'Thiên công', N'Dẻo', N'Carbon Fiber', N'5U (75-79g)', 'Active', N'Tích hợp cấu trúc khung vát Dynamic-Sword và công nghệ Nano Fortify TR+ cho khả năng tái tạo lực đánh thần tốc sau mỗi cú đánh. Cây vợt là vũ khí tối thượng cho các tay vợt ưa chuộng lối đánh đánh chặn trên lưới, tì đè phản tạt và bọc lót khu vực cuối sân linh hoạt. Trục vợt WES 2.0 đàn hồi vượt trội giúp giải phóng năng lượng smash nhanh như chớp và duy trì độ ổn định tuyệt đối suốt trận đấu.'),
(4, 5, N'Apacs Lethal 10', N'Thiết kế khung Isometric tăng cường diện tích điểm ngọt tối đa kết hợp chất liệu Carbon Graphite chịu va đập cực tốt. Phù hợp hoàn hảo cho người chơi phong trào ưa chuộng lối đánh tấn công mạnh mẽ với những cú phông cầu cuối sân thanh thoát và đập cầu đầm tay. Độ cứng thân vợt vừa phải trợ lực êm ái, giảm thiểu tối đa áp lực lên khớp cổ tay và hỗ trợ mức căng cước an toàn lên đến 30 lbs.', 1540000, 85, N'Apacs', N'Thiên công', N'Trung bình', N'Carbon Fiber', N'5U (75-79g)', 'Active', N'Thiết kế khung Isometric tăng cường diện tích điểm ngọt tối đa kết hợp chất liệu Carbon Graphite chịu va đập cực tốt. Phù hợp hoàn hảo cho người chơi phong trào ưa chuộng lối đánh tấn công mạnh mẽ với những cú phông cầu cuối sân thanh thoát và đập cầu đầm tay. Độ cứng thân vợt vừa phải trợ lực êm ái, giảm thiểu tối đa áp lực lên khớp cổ tay và hỗ trợ mức căng cước an toàn lên đến 30 lbs.'),
(5, 5, N'Apacs EdgeSaber 10', N'Sở hữu khung vợt cân bằng công thủ toàn diện với công nghệ Slim Frame khí động học giúp tăng tốc độ xử lý cầu trong cự ly hẹp. Cây vợt đem đến khả năng điều cầu chính xác tuyệt đối, hỗ trợ xoay chuyển linh hoạt giữa các pha bỏ nhỏ tinh tế và phòng thủ phản tạt thoát cầu. Khung carbon dẻo dai chống rung chấn hiệu quả, mang lại độ bền cơ học ấn tượng cùng trải nghiệm cầm nắm thoải mái suốt thời gian thi đấu.', 4410000, 18, N'Apacs', N'Cân bằng', N'Cứng', N'Carbon Fiber', N'4U (80-84g)', 'Active', N'Sở hữu khung vợt cân bằng công thủ toàn diện với công nghệ Slim Frame khí động học giúp tăng tốc độ xử lý cầu trong cự ly hẹp. Cây vợt đem đến khả năng điều cầu chính xác tuyệt đối, hỗ trợ xoay chuyển linh hoạt giữa các pha bỏ nhỏ tinh tế và phòng thủ phản tạt thoát cầu. Khung carbon dẻo dai chống rung chấn hiệu quả, mang lại độ bền cơ học ấn tượng cùng trải nghiệm cầm nắm thoải mái suốt thời gian thi đấu.'),
(6, 4, N'Mizuno Fortius 10 Quick', N'Thiết kế khung Torque Technology T8 hạn chế tối đa độ xoắn vặn và nâng cao độ chuẩn xác tới từng milimet trong quỹ đạo bay của quả cầu. Độ cân bằng hoàn hảo giúp lông thủ chuyển đổi trạng thái từ phòng thủ sang tấn công phản công một cách chớp nhoáng và thanh thoát. Vật liệu than chì cao cấp đến từ Nhật Bản triệt tiêu xung lực thừa, mang lại cảm giác êm tay và bảo vệ cổ tay an toàn tối đa.', 3440000, 75, N'Mizuno', N'Thiên công', N'Trung bình', N'Carbon Fiber', N'5U (75-79g)', 'Active', N'Thiết kế khung Torque Technology T8 hạn chế tối đa độ xoắn vặn và nâng cao độ chuẩn xác tới từng milimet trong quỹ đạo bay của quả cầu. Độ cân bằng hoàn hảo giúp lông thủ chuyển đổi trạng thái từ phòng thủ sang tấn công phản công một cách chớp nhoáng và thanh thoát. Vật liệu than chì cao cấp đến từ Nhật Bản triệt tiêu xung lực thừa, mang lại cảm giác êm tay và bảo vệ cổ tay an toàn tối đa.'),
(7, 2, N'Victor Auraspeed 100X', N'Cấu trúc khung kết hợp công nghệ SRS và chất liệu Pyrofil siêu nhẹ mang lại tốc độ vung vợt phi thường cùng khả năng hồi phục khung thần tốc. Được thiết kế tối ưu cho lối đánh đôi tốc độ cao với các pha phản tạt bắt lưới nhạy bén và phòng thủ cài cầu sâu cuối sân cực kỳ chuẩn xác. Trục vợt chống rung Anti-Torsion System đem đến cảm giác cầu đầm chắc, triệt tiêu phản lực rung lắc khi tiếp xúc cầu uy lực.', 2450000, 47, N'Victor', N'Thiên thủ', N'Cứng', N'Carbon Fiber', N'5U (75-79g)', 'Active', N'Cấu trúc khung kết hợp công nghệ SRS và chất liệu Pyrofil siêu nhẹ mang lại tốc độ vung vợt phi thường cùng khả năng hồi phục khung thần tốc. Được thiết kế tối ưu cho lối đánh đôi tốc độ cao với các pha phản tạt bắt lưới nhạy bén và phòng thủ cài cầu sâu cuối sân cực kỳ chuẩn xác. Trục vợt chống rung Anti-Torsion System đem đến cảm giác cầu đầm chắc, triệt tiêu phản lực rung lắc khi tiếp xúc cầu uy lực.'),
(8, 4, N'Mizuno Caliber AF', N'Khung vợt hình lục giác khí động học Aero Hexagram tối ưu hóa tốc độ xé gió, gia tăng sức mạnh bộc phát cho từng pha vung vợt. Thân vợt cứng cáp hỗ trợ người chơi có lực cổ tay tốt phát huy tối đa các cú đập cầu chéo sân cắm vạch và cắt cầu hiểm hóc. Công nghệ Nano PEF siêu bền gia cố độ cứng vững cho khung, giúp vợt chịu được mức căng cao và giữ vững quỹ đạo cầu ổn định.', 3500000, 24, N'Mizuno', N'Thiên thủ', N'Cứng', N'Carbon Fiber', N'4U (80-84g)', 'Active', N'Khung vợt hình lục giác khí động học Aero Hexagram tối ưu hóa tốc độ xé gió, gia tăng sức mạnh bộc phát cho từng pha vung vợt. Thân vợt cứng cáp hỗ trợ người chơi có lực cổ tay tốt phát huy tối đa các cú đập cầu chéo sân cắm vạch và cắt cầu hiểm hóc. Công nghệ Nano PEF siêu bền gia cố độ cứng vững cho khung, giúp vợt chịu được mức căng cao và giữ vững quỹ đạo cầu ổn định.'),
(9, 5, N'Apacs Vanguard 11', N'Khung vợt chế tác từ Carbon Nano cao cấp kết hợp đũa vợt dẻo trợ lực vượt trội cho những pha phông cầu nhẹ nhàng không tốn sức. Lối chơi công thủ linh hoạt, rất thích hợp cho người mới bắt đầu và người chơi phong trào cần cây vợt dễ thuần và hỗ trợ cổ tay tối đa. Độ bền bỉ trứ danh của dòng Vanguard giúp bạn an tâm thi đấu cọ xát với mức căng cước linh hoạt từ 24 đến 28 lbs.', 3540000, 97, N'Apacs', N'Cân bằng', N'Dẻo', N'Carbon Fiber', N'4U (80-84g)', 'Active', N'Khung vợt chế tác từ Carbon Nano cao cấp kết hợp đũa vợt dẻo trợ lực vượt trội cho những pha phông cầu nhẹ nhàng không tốn sức. Lối chơi công thủ linh hoạt, rất thích hợp cho người mới bắt đầu và người chơi phong trào cần cây vợt dễ thuần và hỗ trợ cổ tay tối đa. Độ bền bỉ trứ danh của dòng Vanguard giúp bạn an tâm thi đấu cọ xát với mức căng cước linh hoạt từ 24 đến 28 lbs.'),
(10, 2, N'Victor Auraspeed 70K', N'Ứng dụng công nghệ Sword Frame tăng cường sức mạnh cắt gió và gia tốc vung vợt trong các pha đôi công áp đảo tốc độ cao. Cây vợt hỗ trợ đắc lực cho những pha bắt lưới nhanh như chớp và phản tạt sắc bén, đẩy đối phương vào thế bị động phòng thủ. Độ cứng đũa vợt cao tạo cảm giác chạm cầu đanh chắc và đường cầu đi cắm, thỏa mãn đam mê thi đấu bán chuyên đỉnh cao.', 4400000, 91, N'Victor', N'Thiên thủ', N'Siêu cứng', N'Carbon Fiber', N'5U (75-79g)', 'Active', N'Ứng dụng công nghệ Sword Frame tăng cường sức mạnh cắt gió và gia tốc vung vợt trong các pha đôi công áp đảo tốc độ cao. Cây vợt hỗ trợ đắc lực cho những pha bắt lưới nhanh như chớp và phản tạt sắc bén, đẩy đối phương vào thế bị động phòng thủ. Độ cứng đũa vợt cao tạo cảm giác chạm cầu đanh chắc và đường cầu đi cắm, thỏa mãn đam mê thi đấu bán chuyên đỉnh cao.');
SET IDENTITY_INSERT SAN_PHAM OFF;
GO
