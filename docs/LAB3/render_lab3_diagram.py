# -*- coding: utf-8 -*-
"""
Vẽ sơ đồ Kiến trúc Kết nối JDBC, HikariCP Connection Pool & Tầng DAO (Lab 3)
Hệ thống: Website Bán Vợt Cầu Lông & Dịch vụ Kỹ thuật (Badminton Shop)
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 2400, 1340
img = Image.new("RGB", (W, H), "#FFFFFF")
draw = ImageDraw.Draw(img)

WINDIR = os.environ.get("WINDIR", "C:\\Windows")
FONT_DIR = os.path.join(WINDIR, "Fonts")

def get_font(name, size):
    p = os.path.join(FONT_DIR, name)
    if os.path.exists(p):
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()

f_title = get_font("arialbd.ttf", 34)
f_sub = get_font("arial.ttf", 20)
f_box_hdr = get_font("arialbd.ttf", 21)
f_box_sub = get_font("arialbd.ttf", 17)
f_item_b = get_font("arialbd.ttf", 16)
f_item = get_font("arial.ttf", 15)
f_code = get_font("consola.ttf", 15)
f_arrow = get_font("arialbd.ttf", 15)

# Subtle grid
for x in range(0, W, 30):
    draw.line([(x, 0), (x, H)], fill="#F2F4F7", width=1)
for y in range(0, H, 30):
    draw.line([(0, y), (W, y)], fill="#F2F4F7", width=1)

# Title
draw.text((W // 2, 55), "KIẾN TRÚC TRUY CẬP DỮ LIỆU JDBC - HIKARICP POOL & DAO PATTERN", fill="#003366", font=f_title, anchor="mm")
draw.text((W // 2, 100), "HỆ THỐNG WEBSITE BÁN VỢT CẦU LÔNG BADMINTON SHOP (JAVA 21 / JAKARTA EE 10 / SQL SERVER 2022)", fill="#444444", font=f_sub, anchor="mm")
draw.line([(80, 130), (W - 80, 130)], fill="#003366", width=2)

def draw_card(x1, y1, x2, y2, hdr_color, title, subtitle):
    draw.rectangle([(x1, y1), (x2, y2)], fill="#FFFFFF", outline="#1B365D", width=3)
    draw.rectangle([(x1, y1), (x2, y1 + 72)], fill=hdr_color, outline="#1B365D", width=2)
    draw.text(((x1 + x2) // 2, y1 + 25), title, fill="#FFFFFF", font=f_box_hdr, anchor="mm")
    draw.text(((x1 + x2) // 2, y1 + 52), subtitle, fill="#DCE6F1", font=f_item, anchor="mm")

def draw_sub_card(x1, y1, x2, y2, border_col, bg_col, title, lines):
    draw.rectangle([(x1, y1), (x2, y2)], fill=bg_col, outline=border_col, width=2)
    draw.text((x1 + 16, y1 + 20), title, fill="#003366", font=f_box_sub, anchor="lm")
    draw.line([(x1 + 12, y1 + 36), (x2 - 12, y1 + 36)], fill=border_col, width=1)
    for idx, line in enumerate(lines):
        draw.text((x1 + 16, y1 + 54 + idx * 24), line, fill="#222222", font=f_code, anchor="lm")

def draw_arrow_right(x1, y, x2, label1, label2):
    draw.line([(x1, y), (x2 - 14, y)], fill="#003366", width=3)
    draw.polygon([(x2, y), (x2 - 18, y - 9), (x2 - 18, y + 9)], fill="#003366")
    mid = (x1 + x2) // 2
    draw.rectangle([(mid - 70, y - 34), (mid + 70, y - 8)], fill="#FFFFFF")
    draw.text((mid, y - 21), label1, fill="#990000", font=f_arrow, anchor="mm")
    draw.rectangle([(mid - 70, y + 8), (mid + 70, y + 32)], fill="#FFFFFF")
    draw.text((mid, y + 20), label2, fill="#003366", font=f_item, anchor="mm")

# Col 1: MODEL & SERVLET (x=70..520)
draw_card(70, 170, 520, 1280, "#1B365D", "1. ENTITY & CONTROLLER", "com.javaweb.model / servlet")
draw_sub_card(95, 265, 495, 420, "#2E75B6", "#F8FAFC", "DanhMuc.java (DANH_MUC)", [
    "- maDanhMuc: int (PK)",
    "- tenDanhMuc: String",
    "- moTa: String",
    "+ getters() / setters()"
])
draw_sub_card(95, 440, 495, 620, "#2E75B6", "#F8FAFC", "SanPham.java (SAN_PHAM)", [
    "- maSanPham, maDanhMuc: int",
    "- tenSanPham, thuongHieu: String",
    "- gia: BigDecimal, soLuongTon: int",
    "- trongLuong, doCung, loaiVot",
    "+ getGiaFormatted()"
])
draw_sub_card(95, 640, 495, 820, "#2E75B6", "#F8FAFC", "NguoiDung.java (NGUOI_DUNG)", [
    "- maNguoiDung: int (PK)",
    "- email, matKhau, salt: String",
    "- vaiTro, trangThai, cccd",
    "- diemThuong: int, ngaySinh: Date",
    "+ isAdmin() / isDu18Tuoi()"
])
draw_sub_card(95, 840, 495, 1020, "#2E75B6", "#F8FAFC", "DonHang.java (DON_HANG)", [
    "- maDonHang, maNguoiDung: int",
    "- maGiamGia: Integer",
    "- tongTien: BigDecimal",
    "- trangThaiDonHang, ngayDat",
    "+ getNgayDatFormatted()"
])
draw_sub_card(95, 1040, 495, 1245, "#2E75B6", "#F8FAFC", "ChiTietDonHang & ThanhToan", [
    "- maChiTietDonHang, maDonHang",
    "- maSanPham, soLuong: int",
    "- giaBan: BigDecimal (Snapshot)",
    "+ getThanhTien()",
    "+ ThanhToan, GioHang, HoaDon"
])

# Col 2: DAO LAYER (x=640..1180)
draw_card(640, 170, 1180, 1280, "#2E75B6", "2. TẦNG DATA ACCESS (DAO)", "com.javaweb.dao (23 Lớp DAO)")
draw_sub_card(665, 265, 1155, 435, "#1B365D", "#F0F7FF", "CategoryDAO.java (5 CRUD)", [
    "+ getAllCategories() : List<DanhMuc>",
    "+ getCategoryById(id) : DanhMuc",
    "+ insertCategory(dm) : boolean",
    "+ updateCategory(dm) : boolean",
    "+ deleteCategory(id) : boolean"
])
draw_sub_card(665, 455, 1155, 645, "#1B365D", "#F0F7FF", "ProductDAO.java (15 CRUD & Filter)", [
    "+ getAllProducts() (LEFT JOIN + OUTER APPLY)",
    "+ getProductsWithFilter(...) (OFFSET/FETCH)",
    "+ getProductById(id) : SanPham",
    "+ insertProduct(sp) : int (RETURN_KEYS)",
    "+ updateProduct(sp) / deleteProduct(id)"
])
draw_sub_card(665, 665, 1155, 855, "#1B365D", "#F0F7FF", "UserDAO.java (32 CRUD & Security)", [
    "+ register(user) (Salted Hash + MST)",
    "+ findById(id) / getUserById(id)",
    "+ getAllUsers() / getAllCustomers()",
    "+ updateProfile(user) : boolean",
    "+ deleteUser(id) / loginDual(...)"
])
draw_sub_card(665, 875, 1155, 1075, "#1B365D", "#F0F7FF", "OrderDAO.java (ACID Transaction)", [
    "+ placeOrder(...) (Atomic Checkout)",
    "  -> Batch CHI_TIET_DON_HANG + Stock",
    "+ getAllOrders() / getOrderById(id)",
    "+ getOrderDetails(orderId)",
    "+ updateOrderStatus() / cancelOrder()"
])
draw_sub_card(665, 1095, 1155, 1245, "#1B365D", "#F0F7FF", "CartDAO & DAO Nghiệp vụ", [
    "+ CartDAO: getCartByUserId, createCart",
    "+ ThanhToanDAO, HoaDonDAO (1-1 Order)",
    "+ BaoHanhSanPhamDAO, DichVuDanCuocDAO"
])

# Col 3: DB CONNECTION (x=1300..1780)
draw_card(1300, 170, 1780, 1280, "#0F4C81", "3. KẾT NỐI JDBC & POOL", "com.javaweb.connect.DBConnection")
draw_sub_card(1325, 280, 1755, 590, "#0F4C81", "#EBF5FB", "HikariCP 5.1.0 Connection Pool", [
    "Driver: SQLServerDriver (JDBC 13.4)",
    "URL: jdbc:sqlserver://localhost:51173",
    "     databaseName=BadmintonShopDB",
    "MinimumIdle = 3 | MaxPoolSize = 15",
    "ConnectionTimeout = 10,000 ms",
    "LeakDetectionThreshold = 60,000 ms",
    "CachePrepStmts = true (500 stmts)",
    "UseServerPrepStmts = true",
    "TestQuery: SELECT 1"
])
draw_sub_card(1325, 620, 1755, 920, "#0F4C81", "#EBF5FB", "Quản lý & Vòng đời Kết nối", [
    "+ getDataSource() : HikariDataSource",
    "  -> Thread-safe Double-Check Lock",
    "+ getConnection() : Connection",
    "  -> Lấy từ Pool (hoặc DriverManager",
    "     Fallback khi Pool chưa sẵn sàng)",
    "+ closePool() : void",
    "  -> Gọi bởi DBConnectionPoolListener",
    "     khi Tomcat undeploy/shutdown"
])
draw_sub_card(1325, 950, 1755, 1230, "#1E8449", "#EAFAF1", "An toàn & Tối ưu SQL (Prepared)", [
    "• Try-with-resources tự đóng Connection",
    "• 100% dùng PreparedStatement tham số ?",
    "• Chống tấn công SQL Injection tuyệt đối",
    "• Transaction setAutoCommit(false) &",
    "  rollback() nguyên tử khi gặp lỗi",
    "• Hỗ trợ Batch Processing tốc độ cao",
    "• Tách biệt kết nối khỏi tầng DAO"
])

# Col 4: SQL SERVER DATABASE (x=1900..2330)
draw_card(1900, 170, 2330, 1280, "#7B241C", "4. SQL SERVER 2022 DB", "BadmintonShopDB (Port 1433 / 51173)")
draw_sub_card(1925, 265, 2305, 480, "#922B21", "#FDEDEC", "5 Bảng Giao dịch Trọng yếu", [
    "1. DANH_MUC (5 Thương hiệu)",
    "2. SAN_PHAM (100 Vợt cầu lông)",
    "3. NGUOI_DUNG (PBKDF2 Salt)",
    "4. DON_HANG (Đơn mua hàng)",
    "5. CHI_TIET_DON_HANG (Snapshot)"
])
draw_sub_card(1925, 505, 2305, 815, "#922B21", "#FDEDEC", "11 Bảng Nghiệp vụ Mở Rộng", [
    "6. GIO_HANG & CHI_TIET_GIO_HANG",
    "7. THANH_TOAN (VietQR / COD)",
    "8. HOA_DON (Hóa đơn VAT FRS)",
    "9. BAO_HANH_SAN_PHAM (Laser FRS)",
    "10. DICH_VU_DAN_CUOC (Theo lbs)",
    "11. MA_GIAM_GIA & DANH_GIA",
    "12. NHA_CUNG_CAP & NHAP_KHO"
])
draw_sub_card(1925, 840, 2305, 1245, "#922B21", "#FDEDEC", "Ràng buộc, Index & Thủ tục", [
    "• PRIMARY KEY IDENTITY(1,1)",
    "• FOREIGN KEY + ON DELETE CASCADE",
    "• CHECK (VaiTro, SoDiemDanhGia 1..5)",
    "• UNIQUE (Email, SerialVot, MaCode)",
    "• 22 Non-Clustered Indexes",
    "• 2 Triggers & 2 Stored Procedures",
    "  (SP_THONG_KE_DOANH_THU)",
    "• Tổng cộng: 33 Bảng Production"
])

# Arrows connecting columns
draw_arrow_right(520, 480, 640, "Model DTO", "Entity Map")
draw_arrow_right(520, 960, 640, "CRUD Call", "Result List")
draw_arrow_right(1180, 480, 1300, "getConnection()", "Borrow Conn")
draw_arrow_right(1180, 960, 1300, "close()", "Return Pool")
draw_arrow_right(1780, 480, 1900, "JDBC TCP", "SQL / Batch")
draw_arrow_right(1780, 960, 1900, "ResultSet", "GeneratedKey")

os.makedirs("docs/LAB3", exist_ok=True)
out_file = "docs/LAB3/so_do_ket_noi_jdbc_dao.png"
img.save(out_file, dpi=(300, 300))
print(f"Created pure BadmintonShop diagram: {out_file}")
