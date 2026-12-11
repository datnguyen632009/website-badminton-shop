# -*- coding: utf-8 -*-
"""
Vẽ Sơ đồ Hoạt động Toàn hệ thống chuẩn UML 2.5 (Full-System Swimlane Activity Diagram)
Dự án: Website Bán Vợt Cầu Lông & Dịch vụ Kỹ thuật (Badminton Shop)
Xuất ảnh ra: docs/LAB3/activity_diagram_toan_bo_he_thong.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if os.path.exists(os.path.join(_REPO_ROOT, "pom.xml")):
    os.chdir(_REPO_ROOT)

W, H = 3600, 2900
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

f_title = get_font("arialbd.ttf", 40)
f_sub = get_font("arial.ttf", 22)
f_lane = get_font("arialbd.ttf", 22)
f_lane_sub = get_font("arial.ttf", 16)
f_act_b = get_font("arialbd.ttf", 17)
f_act = get_font("arial.ttf", 15)
f_guard = get_font("arialbd.ttf", 15)
f_dec = get_font("arialbd.ttf", 15)

# Background grid
for x in range(0, W, 30):
    draw.line([(x, 0), (x, H)], fill="#F4F6F9", width=1)
for y in range(0, H, 30):
    draw.line([(0, y), (W, y)], fill="#F4F6F9", width=1)

# Header Title
draw.text((W // 2, 52), "SƠ ĐỒ HOẠT ĐỘNG TOÀN HỆ THỐNG CHUẨN UML 2.5 (FULL SYSTEM ACTIVITY DIAGRAM)", fill="#1B365D", font=f_title, anchor="mm")
draw.text((W // 2, 98), "100% LUỒNG NGHIỆP VỤ BADMINTON SHOP (MUA ACID - ĐAN VỢT & KTV - BẢO HÀNH VAT - HỦY ĐƠN/ĐÁNH GIÁ - AI COPILOT - QUẢN TRỊ RBAC)", fill="#444444", font=f_sub, anchor="mm")

# Swimlane Geometries
TOP_Y = 140
HDR_H = 75
BOT_Y = 2830

lanes = [
    (60, 910, "#1B365D", "#F8FAFC", "SWIMLANE 1: KHÁCH HÀNG", "(Client Web Browser / JSP - HTML5/JS)"),
    (910, 1780, "#2E75B6", "#FFFFFF", "SWIMLANE 2: FILTER & CONTROLLER", "(Security Filters, RBAC & Jakarta Servlets)"),
    (1780, 2710, "#0F4C81", "#F8FAFC", "SWIMLANE 3: SERVICE, DAO & CSDL", "(HikariCP Pool - ACID Transaction - SQL Server)"),
    (2710, 3540, "#7B241C", "#FFFFFF", "SWIMLANE 4: QUẢN TRỊ & KỸ THUẬT", "(Admin Dashboard, Kho vận & KTV Workbench)")
]

for x1, x2, hcol, bgcol, title, sub in lanes:
    draw.rectangle([(x1, TOP_Y + HDR_H), (x2, BOT_Y)], fill=bgcol, outline="#94A3B8", width=2)
    draw.rectangle([(x1, TOP_Y), (x2, TOP_Y + HDR_H)], fill=hcol, outline="#1B365D", width=2)
    cx = (x1 + x2) // 2
    draw.text((cx, TOP_Y + 26), title, fill="#FFFFFF", font=f_lane, anchor="mm")
    draw.text((cx, TOP_Y + 54), sub, fill="#DCE6F1", font=f_lane_sub, anchor="mm")

# UML Helpers
def draw_initial_node(cx, cy, r=20):
    draw.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill="#0F172A", outline="#0F172A")

def draw_final_node(cx, cy, r=22):
    draw.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill="#FFFFFF", outline="#0F172A", width=3)
    draw.ellipse([(cx - r + 7, cy - r + 7), (cx + r - 7, cy + r - 7)], fill="#0F172A")

def draw_activity(cx, cy, w, h, title, lines, fill="#EBF5FB", outline="#1B365D"):
    x1, y1 = cx - w // 2, cy - h // 2
    x2, y2 = cx + w // 2, cy + h // 2
    draw.rounded_rectangle([(x1, y1), (x2, y2)], radius=18, fill=fill, outline=outline, width=2)
    if not lines:
        draw.text((cx, cy), title, fill="#0F172A", font=f_act_b, anchor="mm")
    else:
        draw.text((cx, y1 + 22), title, fill="#1B365D", font=f_act_b, anchor="mm")
        draw.line([(x1 + 16, y1 + 38), (x2 - 16, y1 + 38)], fill="#CBD5E1", width=1)
        for idx, ln in enumerate(lines):
            draw.text((cx, y1 + 58 + idx * 22), ln, fill="#1E293B", font=f_act, anchor="mm")
    return (x1, y1, x2, y2)

def draw_decision(cx, cy, hw, hh, label_lines):
    pts = [(cx, cy - hh), (cx + hw, cy), (cx, cy + hh), (cx - hw, cy)]
    draw.polygon(pts, fill="#FFF8E1", outline="#B45309", width=3)
    if len(label_lines) == 1:
        draw.text((cx, cy), label_lines[0], fill="#78350F", font=f_dec, anchor="mm")
    else:
        start_y = cy - (len(label_lines) - 1) * 10
        for idx, ln in enumerate(label_lines):
            draw.text((cx, start_y + idx * 20), ln, fill="#78350F", font=f_dec, anchor="mm")
    return (cx - hw, cy - hh, cx + hw, cy + hh)

def draw_fork_bar(cx, cy, w=680, h=14):
    draw.rectangle([(cx - w // 2, cy - h // 2), (cx + w // 2, cy + h // 2)], fill="#0F172A")

def arrow_head(x, y, direction="down", col="#0F172A"):
    sz = 11
    if direction == "down":
        pts = [(x, y), (x - 7, y - sz), (x + 7, y - sz)]
    elif direction == "up":
        pts = [(x, y), (x - 7, y + sz), (x + 7, y + sz)]
    elif direction == "right":
        pts = [(x, y), (x - sz, y - 7), (x - sz, y + 7)]
    else:
        pts = [(x, y), (x + sz, y - 7), (x + sz, y + 7)]
    draw.polygon(pts, fill=col)

def draw_arrow(points, direction="down", col="#0F172A", width=3, guard=None, guard_pos=None):
    draw.line(points, fill=col, width=width)
    ex, ey = points[-1]
    arrow_head(ex, ey, direction=direction, col=col)
    if guard and guard_pos:
        gx, gy = guard_pos
        bb = draw.textbbox((0, 0), guard, font=f_guard)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        draw.rectangle([(gx - tw // 2 - 6, gy - th // 2 - 4), (gx + tw // 2 + 6, gy + th // 2 + 4)], fill="#FFFFFF")
        draw.text((gx, gy), guard, fill="#990000" if "Không" in guard or "Sai" in guard or "Hủy" in guard else "#0F4C81", font=f_guard, anchor="mm")

# Lane centers
C1 = 485
C2 = 1345
C3 = 2245
C4 = 3110

# ==============================================================================
# GIAI ĐOẠN 1: TRUY CẬP, DUYỆT CATALOG & XÁC THỰC BẢO MẬT (y = 260..860)
# ==============================================================================
draw_initial_node(C1, 265, r=18)

a_visit = draw_activity(C1, 365, 450, 92, "1. Truy cập, So sánh & AI Tư vấn", [
    "Trang chủ, Danh mục, 100 vợt, So sánh (/compare)",
    "Yêu thích (/wishlist) & AI Copilot (/api/ai-copilot)"
])
draw_arrow([(C1, 283), (C1, 319)], direction="down")

a_filter = draw_activity(C2, 365, 520, 92, "2. Bộ lọc An ninh & Điều hướng", [
    "Encoding -> XSS -> CSRF -> RateLimit -> AuthFilter",
    "HomeServlet, ProductListServlet, AICopilotServlet"
], fill="#F0F7FF")
draw_arrow([(a_visit[2], 365), (a_filter[0], 365)], direction="right")

a_prod_dao = draw_activity(C3, 365, 540, 92, "3. Truy vấn Dữ liệu & AI Copilot", [
    "ProductDAO.getProductsWithFilter() (OUTER APPLY)",
    "ReviewDAO, SanPhamYeuThichDAO, AICopilotService"
], fill="#E8F4F8")
draw_arrow([(a_filter[2], 365), (a_prod_dao[0], 365)], direction="right")

# Decision: Đã đăng nhập?
d_auth = draw_decision(C2, 535, 165, 60, ["Đã đăng nhập", "Session hợp lệ?"])
draw_arrow([(C3, 411), (C3, 445), (C2, 445), (C2, 475)], direction="down")

# Branch [Chưa đăng nhập]
a_login_ui = draw_activity(C1, 535, 410, 92, "4. Đăng nhập / Đăng ký / Quên MK", [
    "Login, Register (/register) hoặc /forgot-password",
    "Đặt lại mật khẩu bằng Token (/reset-password)"
], fill="#FEF9E7", outline="#B7950B")
draw_arrow([(d_auth[0], 535), (a_login_ui[2], 535)], direction="left", guard="[Chưa]", guard_pos=(1040, 512))

a_login_ctrl = draw_activity(C2, 695, 520, 96, "5. Kiểm tra Login & Khôi phục MK", [
    "LoginSecurityManager (Khóa Brute-force 5 lần)",
    "Tuổi >= 18, PasswordResetService & CSRFToken"
], fill="#F0F7FF")
draw_arrow([(C1, 581), (C1, 695), (a_login_ctrl[0], 695)], direction="right")

a_user_dao = draw_activity(C3, 695, 540, 96, "6. UserDAO (Salted Hash PBKDF2)", [
    "loginDual(), register(), updatePassword() & Token",
    "Tạo Session mới (Anti-Fixation) & Giữ Giỏ hàng"
], fill="#E8F4F8")
draw_arrow([(a_login_ctrl[2], 695), (a_user_dao[0], 695)], direction="right")

# Decision: Vai trò tài khoản RBAC
d_role = draw_decision(C3, 860, 175, 56, ["Vai trò RBAC", "hợp lệ?"])
draw_arrow([(C3, 743), (C3, 804)], direction="down")
draw_arrow([(d_auth[2], 535), (1680, 535), (1680, 860), (d_role[0], 860)], direction="right", guard="[Đã ĐN]", guard_pos=(1600, 512))

# Fork bar for Customer 4 core operations (y = 985)
FORK_Y = 985
draw_fork_bar(745, FORK_Y, w=1320, h=14)
draw_arrow([(C3, 916), (C3, 985), (1405, 985)], direction="left", guard="[Customer]", guard_pos=(1920, 962))

# ==============================================================================
# LUỒNG A: MUA SẮM, GIỎ HÀNG & THANH TOÁN ACID (y = 1040..1645)
# ==============================================================================
a_cart = draw_activity(C1, 1085, 420, 90, "7A. Quản lý Giỏ hàng & Đặt hàng", [
    "Thêm vợt vào Giỏ (CartServlet)",
    "Nhập địa chỉ 34 tỉnh/thành, Voucher, PT TT"
])
draw_arrow([(C1, 992), (C1, 1040)], direction="down")

a_chk_ctrl = draw_activity(C2, 1085, 520, 96, "8A. CheckoutServlet & Validate", [
    "Check CSRF + Idempotency checkoutToken",
    "Validate SĐT, Giá BigDecimal & Flash Sale"
], fill="#F0F7FF")
draw_arrow([(a_cart[2], 1085), (a_chk_ctrl[0], 1085)], direction="right")

d_stock = draw_decision(C2, 1255, 175, 58, ["Kho & Voucher", "đủ điều kiện?"])
draw_arrow([(C2, 1133), (C2, 1197)], direction="down")
draw_arrow([(d_stock[0], 1255), (C1, 1255), (C1, 1130)], direction="up", guard="[Không đủ / Lỗi]", guard_pos=(980, 1232))

a_acid = draw_activity(C3, 1255, 560, 120, "9A. OrderDAO.placeOrder() [ACID Transaction]", [
    "1. Trừ tồn kho (SoLuongTon >= ?) & Voucher",
    "2. INSERT DON_HANG + Batch CHI_TIET_DON_HANG",
    "3. INSERT THANH_TOAN + Cấp Mã Bảo hành Laser"
], fill="#EAFAF1", outline="#1E8449")
draw_arrow([(d_stock[2], 1255), (a_acid[0], 1255)], direction="right", guard="[Hợp lệ]", guard_pos=(1720, 1232))

d_pay = draw_decision(C2, 1445, 180, 58, ["Phương thức", "Thanh toán?"])
draw_arrow([(C3, 1315), (C3, 1375), (C2, 1375), (C2, 1387)], direction="down")

# Branch [BANKING QR]
a_qr = draw_activity(C1, 1445, 420, 90, "10A. Quét mã VietQR (/customer/debt)", [
    "Hiển thị QR chuyển khoản động",
    "Khách thanh toán & chờ Admin đối soát"
], fill="#FEF9E7", outline="#B7950B")
draw_arrow([(d_pay[0], 1445), (a_qr[2], 1445)], direction="left", guard="[BANKING]", guard_pos=(1010, 1422))

# Branch [COD] -> checkout_success
a_cod = draw_activity(C1, 1600, 420, 82, "11A. Xác nhận Đơn COD Thành công", [
    "Hiển thị checkout_success.jsp + Hóa đơn"
], fill="#EAFAF1", outline="#1E8449")
draw_arrow([(C2, 1503), (C2, 1600), (a_cod[2], 1600)], direction="left", guard="[COD]", guard_pos=(1040, 1578))

# ==============================================================================
# LUỒNG B: ĐẶT LỊCH CĂNG CƯỚC VỢT LBS (y = 1730..1830)
# ==============================================================================
a_str_ui = draw_activity(C1, 1775, 420, 90, "7B. Đặt lịch Căng cước Vợt (/stringing)", [
    "Chọn vợt, dây cước (BG65/BG80), lực căng lbs",
    "Chọn kiểu đan 2/4 nút -> Gửi phiếu"
])
draw_arrow([(220, 992), (220, 1775), (a_str_ui[0], 1775)], direction="right")

a_str_ctrl = draw_activity(C2, 1775, 500, 90, "8B. CustomerStringingServlet", [
    "Validate thông số kg/lbs (20-32 lbs)",
    "Tính tiền công + dây & Báo Admin"
], fill="#F0F7FF")
draw_arrow([(a_str_ui[2], 1775), (a_str_ctrl[0], 1775)], direction="right")

a_str_dao = draw_activity(C3, 1775, 530, 90, "9B. DichVuDanCuocDAO & OrderDAO", [
    "INSERT DICH_VU_DAN_CUOC (TIEP_NHAN)",
    "Khởi tạo Công nợ DON_HANG & Thông báo"
], fill="#E8F4F8")
draw_arrow([(a_str_ctrl[2], 1775), (a_str_dao[0], 1775)], direction="right")

# ==============================================================================
# LUỒNG C: TRA CỨU BẢO HÀNH LASER & HÓA ĐƠN VAT FRS (y = 1960..2050)
# ==============================================================================
a_warr_ui = draw_activity(C1, 2005, 420, 88, "7C. Tra cứu Bảo hành & Hóa đơn VAT", [
    "Nhập Serial Laser nón vợt hoặc Mã FRS",
    "Xuất hóa đơn GTGT Word (.DOCX)"
])
draw_arrow([(155, 992), (155, 2005), (a_warr_ui[0], 2005)], direction="right")

a_warr_ctrl = draw_activity(C2, 2005, 500, 88, "8C. Warranty & Invoice Servlets", [
    "CustomerWarrantyServlet & InvoiceServlet",
    "InvoiceLookupServlet, InvoiceDocxExportServlet"
], fill="#F0F7FF")
draw_arrow([(a_warr_ui[2], 2005), (a_warr_ctrl[0], 2005)], direction="right")

a_warr_dao = draw_activity(C3, 2005, 540, 88, "9C. BaoHanhSanPhamDAO & HoaDonDAO", [
    "Kiểm tra thời hạn bảo hành 12 tháng",
    "Truy xuất CHI_TIET_HOA_DON & Mã tra cứu"
], fill="#E8F4F8")
draw_arrow([(a_warr_ctrl[2], 2005), (a_warr_dao[0], 2005)], direction="right")

# ==============================================================================
# LUỒNG D: HỒ SƠ CÁ NHÂN, HỦY ĐƠN KHÁCH, ĐÁNH GIÁ & LIÊN HỆ CSKH (y = 2170..2265)
# ==============================================================================
a_self_ui = draw_activity(C1, 2215, 420, 94, "7D. Hồ sơ, Hủy đơn, Đánh giá & CSKH", [
    "Cập nhật Profile / Đổi MK (/profile, /change-password)",
    "Hủy đơn chờ, Đánh giá sao (1-5*) & Liên hệ"
])
draw_arrow([(95, 992), (95, 2215), (a_self_ui[0], 2215)], direction="right")

a_self_ctrl = draw_activity(C2, 2215, 510, 94, "8D. Controller Self-Service & CSKH", [
    "ProfileServlet, ChangePasswordServlet, ContactServlet",
    "UserOrderDetailServlet (Hủy) & ReviewServlet (XSS)"
], fill="#F0F7FF")
draw_arrow([(a_self_ui[2], 2215), (a_self_ctrl[0], 2215)], direction="right")

a_self_dao = draw_activity(C3, 2215, 550, 94, "9D. Cập nhật Hồ sơ, Đánh giá & Hoàn đơn", [
    "OrderDAO.cancelOrderByCustomer() -> Hoàn kho",
    "UserDAO, ReviewDAO, ContactDAO, ThongBaoDAO"
], fill="#E8F4F8")
draw_arrow([(a_self_ctrl[2], 2215), (a_self_dao[0], 2215)], direction="right")

# ==============================================================================
# SWIMLANE 4: QUẢN TRỊ VIÊN & KỸ THUẬT VIÊN (y = 1030..2550)
# ==============================================================================
a_adm_crud = draw_activity(C4, 1085, 580, 110, "11B. Quản trị Danh mục, Sản phẩm, Voucher & User", [
    "AdminProductServlet, AdminCategoryServlet, AdminDiscountServlet",
    "AdminUserServlet (Vai trò Admin/Customer) & SystemConfig",
    "Validate dữ liệu -> Lưu CSDL & Ghi LOG_HE_THONG"
], fill="#FDEDEC", outline="#7B241C")
draw_arrow([(d_role[2], 860), (C4, 860), (C4, 1030)], direction="down", guard="[Admin / KTV]", guard_pos=(2725, 838))

a_adm_pay = draw_activity(C4, 1445, 580, 96, "12. Đối soát Thanh toán & Duyệt đơn", [
    "AdminPaymentServlet -> ThanhToanDAO",
    "Duyệt chuyển khoản VietQR -> Đang xử lý"
], fill="#FDEDEC", outline="#7B241C")
draw_arrow([(C1, 1490), (C1, 1525), (1715, 1525), (1715, 1445), (a_adm_pay[0], 1445)], direction="right")

a_adm_str = draw_activity(C4, 1775, 580, 96, "13. Bàn làm việc Đan cước & Giám định BH", [
    "TechnicianServlet (/technician) & AdminStringingServlet",
    "Lên máy kg (DANG_DAN->HOAN_THANH) & Thẩm định BH"
], fill="#FDEDEC", outline="#7B241C")
draw_arrow([(a_str_dao[2], 1775), (a_adm_str[0], 1775)], direction="right")

a_adm_ord = draw_activity(C4, 1995, 590, 116, "14. Vận hành Kho, Bảo hành, CSKH & PnL", [
    "OrderStatus State Machine: Đang giao -> Hoàn thành",
    "AdminGoodsReceipt, AdminInventory (Cảnh báo tồn)",
    "AdminWarranty/Review/Contact & FinancialPnl (PnL)"
], fill="#FDEDEC", outline="#7B241C")

# Outer right corridor x=3485 from 11B directly into 14["right"] (never crosses 12 or 13)
draw_arrow([(a_adm_crud[2], 1085), (3485, 1085), (3485, 1970), (a_adm_ord[2], 1970)], direction="left")
# Inner right corridor x=3440 from 12 directly into 14["right"]
draw_arrow([(a_adm_pay[2], 1445), (3440, 1445), (3440, 2015), (a_adm_ord[2], 2015)], direction="left")
# 13 -> 14 straight down
draw_arrow([(C4, 1823), (C4, 1937)], direction="down")

# Decision: Hủy đơn hàng?
d_cancel = draw_decision(C4, 2390, 175, 56, ["Yêu cầu Hủy đơn", "hoặc Từ chối?"])
draw_arrow([(C4, 2053), (C4, 2334)], direction="down")

a_rollback = draw_activity(C3, 2390, 560, 92, "15. Hoàn tồn kho & Rollback Coupon", [
    "OrderDAO.executeCancelOrderTransaction()",
    "Cộng lại SoLuongTon + SoLuongDung Voucher"
], fill="#FDEDEC", outline="#922B21")
draw_arrow([(d_cancel[0], 2390), (a_rollback[2], 2390)], direction="left", guard="[Hủy đơn]", guard_pos=(2640, 2366))

a_complete = draw_activity(C3, 2535, 560, 92, "16. Hoàn tất Giao dịch & Cộng điểm VIP", [
    "UserDAO.updateUserPoints() + LogHeThongDAO",
    "Ghi nhận Doanh thu & Lưu vết Audit Log"
], fill="#EAFAF1", outline="#1E8449")
draw_arrow([(C4, 2446), (C4, 2535), (a_complete[2], 2535)], direction="left", guard="[Hoàn thành]", guard_pos=(2880, 2510))

# Join Bar -> Final Node (y = 2665)
JOIN_Y = 2665
draw_fork_bar(C3, JOIN_Y, w=1160, h=14)

# Route 11A (COD) -> x=1795 corridor down to Join Bar
draw_arrow([(C1, 1641), (C1, 1680), (1795, 1680), (1795, JOIN_Y - 7)], direction="down")
# Route 9C (Warranty/VAT) -> x=1840 corridor down to Join Bar
draw_arrow([(C3, 2049), (C3, 2085), (1840, 2085), (1840, JOIN_Y - 7)], direction="down")
# Route 9D (Self-Service/Review/Cancel) -> x=1885 corridor down to Join Bar
draw_arrow([(C3, 2262), (C3, 2295), (1885, 2295), (1885, JOIN_Y - 7)], direction="down")
# Route 15 (Admin Rollback) -> x=1930 corridor down to Join Bar
draw_arrow([(C3, 2436), (C3, 2465), (1930, 2465), (1930, JOIN_Y - 7)], direction="down")
# Route 16 (Complete) -> straight to Join Bar
draw_arrow([(C3, 2581), (C3, JOIN_Y - 7)], direction="down")

draw_final_node(C3, 2740, r=22)
draw_arrow([(C3, JOIN_Y + 7), (C3, 2718)], direction="down")

os.makedirs("docs/LAB3", exist_ok=True)
out_path = "docs/LAB3/activity_diagram_toan_bo_he_thong.png"
img.save(out_path, dpi=(300, 300))
print(f"Created Clean Full-System Activity Diagram: {out_path}")
