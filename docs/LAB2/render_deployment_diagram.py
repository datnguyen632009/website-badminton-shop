# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import math

W, H = 2400, 1400
img = Image.new('RGB', (W, H), color='#FFFFFF')
draw = ImageDraw.Draw(img)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 34)
    font_tier_title = ImageFont.truetype("arialbd.ttf", 22)
    font_sub_title = ImageFont.truetype("arialbd.ttf", 17)
    font_item = ImageFont.truetype("arial.ttf", 15)
    font_item_bold = ImageFont.truetype("arialbd.ttf", 15)
    font_proto = ImageFont.truetype("arialbd.ttf", 16)
    font_note = ImageFont.truetype("ariali.ttf", 14)
except:
    font_title = font_tier_title = font_sub_title = font_item = font_item_bold = font_proto = font_note = ImageFont.load_default()

COLOR_BLACK = "#000000"
COLOR_BG = "#FFFFFF"

# 1. TIÊU ĐỀ CHÍNH SƠ ĐỒ
title = "MÔ HÌNH KIẾN TRÚC TRIỂN KHAI 3 TẦNG (3-TIER ARCHITECTURE)"
sub = "DỰ ÁN: WEBSITE BÁN VỢT CẦU LÔNG BADMINTON SHOP (SERVLET / JSP / TOMCAT / SQL SERVER)"
b1 = draw.textbbox((0, 0), title, font=font_title)
b2 = draw.textbbox((0, 0), sub, font=font_sub_title)
draw.text(((W - (b1[2] - b1[0])) / 2, 45), title, fill=COLOR_BLACK, font=font_title)
draw.text(((W - (b2[2] - b2[0])) / 2, 95), sub, fill=COLOR_BLACK, font=font_sub_title)

# Đường kẻ phân cách đầu trang
draw.line([80, 135, W - 80, 135], fill=COLOR_BLACK, width=2)

# 2. TOẠ ĐỘ 3 KHỐI CHÍNH (TIER 1 - TIER 2 - TIER 3)
BOX_Y1 = 170
BOX_Y2 = 1260

# Tier 1: Client
T1_X1, T1_X2 = 80, 680
# Tier 2: Web Server
T2_X1, T2_X2 = 860, 1540
# Tier 3: Database Server
T3_X1, T3_X2 = 1720, 2320

def draw_tier_box(x1, y1, x2, y2, tier_num, tier_name, tier_subtitle):
    draw.rectangle([x1, y1, x2, y2], fill=COLOR_BG, outline=COLOR_BLACK, width=3)
    # Header box
    draw.rectangle([x1, y1, x2, y1 + 75], fill=COLOR_BG, outline=COLOR_BLACK, width=2)
    b_t = draw.textbbox((0, 0), f"TẦNG {tier_num}: {tier_name}", font=font_tier_title)
    draw.text((x1 + (x2 - x1 - (b_t[2] - b_t[0])) / 2, y1 + 14), f"TẦNG {tier_num}: {tier_name}", fill=COLOR_BLACK, font=font_tier_title)
    b_s = draw.textbbox((0, 0), tier_subtitle, font=font_note)
    draw.text((x1 + (x2 - x1 - (b_s[2] - b_s[0])) / 2, y1 + 44), tier_subtitle, fill=COLOR_BLACK, font=font_note)

draw_tier_box(T1_X1, BOX_Y1, T1_X2, BOX_Y2, "1", "CLIENT TIER", "Giao diện Người dùng & Trình duyệt Web")
draw_tier_box(T2_X1, BOX_Y1, T2_X2, BOX_Y2, "2", "APPLICATION / WEB SERVER", "Apache Tomcat 10.1+ (Java 21 / Jakarta EE 10)")
draw_tier_box(T3_X1, BOX_Y1, T3_X2, BOX_Y2, "3", "DATABASE TIER", "Microsoft SQL Server 2022 DBMS (TCP 1433 / 51173)")

# 3. NỘI DUNG TẦNG 1: CLIENT TIER
def draw_card(x1, y1, x2, y2, header_text, items):
    draw.rectangle([x1, y1, x2, y2], fill=COLOR_BG, outline=COLOR_BLACK, width=2)
    draw.rectangle([x1, y1, x2, y1 + 35], fill=COLOR_BG, outline=COLOR_BLACK, width=1)
    b = draw.textbbox((0, 0), header_text, font=font_sub_title)
    draw.text((x1 + (x2 - x1 - (b[2] - b[0])) / 2, y1 + 7), header_text, fill=COLOR_BLACK, font=font_sub_title)
    cur_y = y1 + 45
    for item in items:
        draw.text((x1 + 18, cur_y), f"•  {item}", fill=COLOR_BLACK, font=font_item)
        cur_y += 26

# Tầng 1 - Card 1: Thiết bị & Trình duyệt
draw_card(T1_X1 + 25, 270, T1_X2 - 25, 450, "1. Thiết bị & Trình duyệt Web", [
    "Thiết bị: PC, Laptop, Smartphone, Tablet",
    "Trình duyệt: Google Chrome, Edge, Firefox, Safari",
    "Giao diện chuẩn Responsive (Màn hình 320px - 4K)"
])

# Tầng 1 - Card 2: Công nghệ Frontend
draw_card(T1_X1 + 25, 475, T1_X2 - 25, 730, "2. Công nghệ Frontend Phía Client", [
    "HTML5 Semantic, CSS3 Modular & Animations",
    "Bootstrap 5 Grid System & FontAwesome Icons",
    "Vanilla ES6 JavaScript (cart-manager.js)",
    "Xử lý Client-Side Error (app-error.js) + 143 trang JSP",
    "AJAX Fetch API: Trao đổi JSON UTF-8 thuần không cần tải lại",
    "VietQR NAPAS 24/7 & Cổng công nợ (/customer/debt)",
    "Giao diện AI Copilot Chat tư vấn chọn vợt cầu lông"
])

# Tầng 1 - Card 3: Đối tượng người dùng
draw_card(T1_X1 + 25, 755, T1_X2 - 25, 1220, "3. Nhóm Người dùng (Actors)", [
    "Khách vãng lai (Guest):",
    "   - Xem 100 vợt, so sánh 4 vợt, tra cứu Laser FRS, Đăng ký",
    "Khách hàng thành viên (Customer):",
    "   - Giỏ hàng 1-1, Đặt hàng ACID, Lịch căng cước lbs",
    "   - Công nợ ĐH/Đan vợt VietQR, Đánh giá, AI Copilot",
    "Quản trị viên (Admin - kiêm Kỹ thuật viên):",
    "   - Quản lý 100 sản phẩm, 5 hãng, Kho NCC, PnL & Cockpit",
    "   - Vận hành /technician, Thẩm định Laser, Đối soát QR"
])

# 4. NỘI DUNG TẦNG 2: WEB SERVER (APACHE TOMCAT)
# Tầng 2 - Card 1: Security Filters
draw_card(T2_X1 + 25, 270, T2_X2 - 25, 480, "1. Chuỗi 8 Security Filter + XSSRequestWrapper", [
    "EncodingFilter & SecurityFilter: UTF-8 & HTTP Headers",
    "CSRFFilter & RateLimitFilter: Chống giả mạo & DoS",
    "XSSFilter + XSSRequestWrapper: Lọc mã độc Script đầu vào",
    "AuthFilter: RBAC (Admin/Customer) & isTechnicianOrAdmin()",
    "RequestTracingFilter & VersionRoutingFilter (v1/v2)"
])

# Tầng 2 - Card 2: Controllers / Servlets
draw_card(T2_X1 + 25, 505, T2_X2 - 25, 870, "2. Bộ Điều khiển Controllers (64 Servlets)", [
    "Xác thực: LoginServlet, RegisterServlet, ForgotPasswordServlet",
    "Bán hàng: ProductListServlet, CartServlet, CheckoutServlet",
    "Kỹ thuật & Công nợ: CustomerStringingServlet, CustomerDebtServlet",
    "FRS & Hóa đơn: CustomerWarrantyServlet, InvoiceLookupServlet",
    "Tương tác: WishlistServlet(s), NewsServlet, ProfileServlet",
    "Tiện ích & AI: ProvinceApiServlet (34 tỉnh), AICopilotServlet",
    "Phân hệ Quản trị Admin Dashboard (26 Servlets):",
    "   - AdminProductServlet, AdminInventoryServlet, AdminOrderServlet",
    "   - AdminStringingServlet, AdminWarrantyServlet, AdminFinancialPnlServlet"
])

# Tầng 2 - Card 3: Business Services & Views
draw_card(T2_X1 + 25, 895, T2_X2 - 25, 1220, "3. Tầng Dịch vụ (11 Services) & View JSP", [
    "PasswordUtil: PBKDF2WithHmacSHA256 (210k) & Salt 16B",
    "LoginSecurityManager: Khóa tạm 5 phút sau 5 lần sai",
    "DocxInvoiceService: Xuất .DOCX qua ZipOutputStream & OpenXML",
    "ProvinceService (34 tỉnh/thành), OrderService, AICopilotService",
    "JSP 3.1 + JSTL 3.0.1 (143 trang v1/v2) & Session Timeout",
    "HikariCP 5.1.0 Connection Pool (DBConnectionPoolListener)"
])

# 5. NỘI DUNG TẦNG 3: DATABASE TIER (SQL SERVER)
# Tầng 3 - Card 1: Hệ Quản trị CSDL
draw_card(T3_X1 + 25, 270, T3_X2 - 25, 460, "1. Hệ Quản trị CSDL Quan hệ (DBMS)", [
    "Hệ thống: Microsoft SQL Server 2022 (BadmintonShopDB)",
    "Cơ chế: ACID Transactions, Khóa ngoại, 2 Triggers, 2 Views",
    "Bảng mã: NVARCHAR chuẩn Unicode UTF-8 + 22 Indexes",
    "Driver & Pool: mssql-jdbc 13.4.0 + HikariCP 5.1.0"
])

# Tầng 3 - Card 2: Các Bảng Dữ liệu Chính
draw_card(T3_X1 + 25, 485, T3_X2 - 25, 960, "2. Cấu trúc Thực thể (33 Bảng Vật lý 3NF)", [
    "NGUOI_DUNG & PROFILE: PBKDF2 + Salt, CHECK Admin/Customer",
    "SAN_PHAM: 100 Mẫu Vợt, Thông số 3U/4U, Carbon Graphite",
    "DANH_MUC: 5 Hãng (Yonex, Victor, Li-Ning, Mizuno, Apacs)",
    "DON_HANG & CHI_TIET_DON_HANG: ACID Order, Giá Snapshot",
    "DICH_VU_DAN_CUOC: Căng cước kg/lbs, 4 nút Yonex, Trạng thái",
    "BAO_HANH_SAN_PHAM: Mã Laser nón vợt FRS (SerialVot UNIQUE)",
    "HOA_DON, HOA_DON_CHI_TIET & THANH_TOAN: VietQR / COD / FRS",
    "PHIEU_NHAP_KHO, CHI_TIET & NHA_CUNG_CAP: Nhập hàng NCC",
    "MA_GIAM_GIA & SAN_PHAM_YEU_THICH: Flash Sale & Wishlist",
    "CA_LAM_VIEC, TIN_NHAN_ADMIN & SYSTEM_CONFIG: Điều hành",
    "LOG_HE_THONG & ADMIN_REACT_AUDIT_LOG: Giám sát kiểm toán"
])

# Tầng 3 - Card 3: Tầng Truy cập Dữ liệu DAO
draw_card(T3_X1 + 25, 985, T3_X2 - 25, 1220, "3. Tầng Truy cập Dữ liệu (23 Lớp DAO)", [
    "ProductDAO, CategoryDAO, OrderDAO, CartDAO, UserDAO",
    "DichVuDanCuocDAO, BaoHanhSanPhamDAO, HoaDonDAO",
    "ThanhToanDAO, PhieuNhapKhoDAO, NhaCungCapDAO, DiscountDAO",
    "DashboardDAO, LogHeThongDAO, CaLamViecDAO, SystemConfigDAO",
    "Tối ưu câu lệnh: PreparedStatement & OUTER APPLY chống N+1"
])

# 6. VẼ ĐƯỜNG MŨI TÊN KẾT NỐI GIỮA CÁC TẦNG (PROTOCOLS & DATA FLOWS)
def draw_double_arrow(x1, y1, x2, y2, proto_text, sub_text1, sub_text2):
    # Đường chính
    draw.line([x1, y1, x2, y2], fill=COLOR_BLACK, width=3)
    # Mũi tên 2 đầu
    size = 14
    draw.polygon([(x1, y1), (x1 + size, y1 - size/2), (x1 + size, y1 + size/2)], fill=COLOR_BLACK)
    draw.polygon([(x2, y2), (x2 - size, y2 - size/2), (x2 - size, y2 + size/2)], fill=COLOR_BLACK)
    # Khối văn bản giao thức
    mid_x = (x1 + x2) / 2
    mid_y = (y1 + y2) / 2
    box_w, box_h = 175, 84
    draw.rectangle([mid_x - box_w/2, mid_y - box_h/2, mid_x + box_w/2, mid_y + box_h/2], fill=COLOR_BG, outline=COLOR_BLACK, width=2)
    b_p = draw.textbbox((0, 0), proto_text, font=font_proto)
    tx = mid_x - (b_p[2] - b_p[0]) / 2
    draw.text((tx, mid_y - 30), proto_text, fill=COLOR_BLACK, font=font_proto)
    b_s1 = draw.textbbox((0, 0), sub_text1, font=font_note)
    tx1 = mid_x - (b_s1[2] - b_s1[0]) / 2
    draw.text((tx1, mid_y - 6), sub_text1, fill=COLOR_BLACK, font=font_note)
    b_s2 = draw.textbbox((0, 0), sub_text2, font=font_note)
    tx2 = mid_x - (b_s2[2] - b_s2[0]) / 2
    draw.text((tx2, mid_y + 16), sub_text2, fill=COLOR_BLACK, font=font_note)

# Mũi tên giữa Tier 1 và Tier 2: HTTP / HTTPS
draw_double_arrow(T1_X2, 680, T2_X1, 680, "HTTP / HTTPS", "Request: GET / POST", "Response: HTML / JSON")

# Mũi tên giữa Tier 2 và Tier 3: JDBC
draw_double_arrow(T2_X2, 680, T3_X1, 680, "JDBC DRIVER", "SQL Queries / Prepare", "ResultSets / Mapping")

# Lưu ảnh ra đúng 3 thư mục: LAB1, LAB2 và AISOF309 (mỗi thư mục đúng 1 sơ đồ)
import os
OUT_PATHS = [
    "docs/LAB1/mo_hinh_trien_khai_3_tier.png",
    "docs/LAB2/mo_hinh_trien_khai_3_tier.png",
    "AISOF309/mo_hinh_trien_khai_3_tier.png"
]

for out_p in OUT_PATHS:
    os.makedirs(os.path.dirname(out_p), exist_ok=True)
    img.save(out_p, "PNG", dpi=(300, 300))
    print(f"Đã tạo thành công mô hình triển khai 3 tầng: {out_p}")
