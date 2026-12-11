# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import math
import os

# Cấu hình Font chữ hệ thống Windows siêu nét
try:
    font_title = ImageFont.truetype("arialbd.ttf", 34)
    font_actor_name = ImageFont.truetype("arialbd.ttf", 22)
    font_actor_sub = ImageFont.truetype("ariali.ttf", 18)
    font_uc = ImageFont.truetype("arialbd.ttf", 18)
    font_tag = ImageFont.truetype("arialbd.ttf", 15)
except:
    font_title = font_actor_name = font_actor_sub = font_uc = font_tag = ImageFont.load_default()

# Bảng màu Enterprise chuẩn UML 2.5
COLOR_SYSTEM_BG = "#FFFFFF"
COLOR_SYSTEM_BORDER = "#0F172A"
COLOR_ACTOR = "#0F172A"
COLOR_UC_FILL = "#FFFFFF"
COLOR_UC_BORDER = "#1D4ED8"
COLOR_LINE = "#334155"
COLOR_TEXT = "#0F172A"
COLOR_REL_INCLUDE = "#DC2626"
COLOR_REL_EXTEND = "#7C3AED"

def draw_actor(draw, x, y, name, subname=""):
    r = 28
    draw.ellipse([x - r, y - r, x + r, y + r], outline=COLOR_ACTOR, width=3)
    bt = y + r
    bb = bt + 55
    draw.line([x, bt, x, bb], fill=COLOR_ACTOR, width=3)
    ay = bt + 20
    draw.line([x - 38, ay + 15, x, ay], fill=COLOR_ACTOR, width=3)
    draw.line([x, ay, x + 38, ay + 15], fill=COLOR_ACTOR, width=3)
    draw.line([x, bb, x - 30, bb + 50], fill=COLOR_ACTOR, width=3)
    draw.line([x, bb, x + 30, bb + 50], fill=COLOR_ACTOR, width=3)
    
    bn = draw.textbbox((0, 0), name, font=font_actor_name)
    wn = bn[2] - bn[0]
    draw.text((x - wn / 2, bb + 60), name, fill=COLOR_ACTOR, font=font_actor_name)
    if subname:
        bs = draw.textbbox((0, 0), subname, font=font_actor_sub)
        ws = bs[2] - bs[0]
        draw.text((x - ws / 2, bb + 88), subname, fill="#475569", font=font_actor_sub)
    return (x, ay)

def draw_dashed_segment(draw, p1, p2, color, dash=7, space=5):
    x1, y1 = p1
    x2, y2 = p2
    dist = math.hypot(x2 - x1, y2 - y1)
    if dist == 0: return
    dx = (x2 - x1) / dist
    dy = (y2 - y1) / dist
    cur = 0
    while cur < dist:
        nxt = min(cur + dash, dist)
        draw.line([x1 + dx * cur, y1 + dy * cur, x1 + dx * nxt, y1 + dy * nxt], fill=color, width=2)
        cur += dash + space

def draw_arrow_head(draw, x, y, dx, dy, color, size=13):
    angle = math.atan2(dy, dx)
    spread = math.pi / 6
    p1 = (x - size * math.cos(angle - spread), y - size * math.sin(angle - spread))
    p2 = (x - size * math.cos(angle + spread), y - size * math.sin(angle + spread))
    draw.polygon([(x, y), p1, p2], fill=color)

def draw_label_box(draw, x, y, label, color):
    b = draw.textbbox((0, 0), label, font=font_tag)
    bw = b[2] - b[0]
    bh = b[3] - b[1]
    draw.rectangle([x - bw/2 - 5, y - bh/2 - 2, x + bw/2 + 5, y + bh/2 + 2], fill="#FFFFFF", outline=color, width=1)
    draw.text((x - bw/2, y - bh/2 - 1), label, fill=color, font=font_tag)

def draw_straight_dashed_arrow(draw, x1, y1, x2, y2, color, label=""):
    dist = math.hypot(x2 - x1, y2 - y1)
    if dist == 0: return
    dx = (x2 - x1) / dist
    dy = (y2 - y1) / dist
    draw_dashed_segment(draw, (x1, y1), (x2 - dx * 12, y2 - dy * 12), color)
    draw_arrow_head(draw, x2, y2, dx, dy, color)
    if label:
        draw_label_box(draw, (x1 + x2)/2, (y1 + y2)/2, label, color)

def draw_uc_ellipse(draw, cx, cy, w, h, text, fill=COLOR_UC_FILL, border=COLOR_UC_BORDER):
    x1, y1 = cx - w/2, cy - h/2
    x2, y2 = cx + w/2, cy + h/2
    draw.ellipse([x1, y1, x2, y2], fill=fill, outline=border, width=2)
    b = draw.textbbox((0, 0), text, font=font_uc)
    tw, th = b[2] - b[0], b[3] - b[1]
    draw.text((cx - tw / 2, cy - th / 2 - 2), text, fill=COLOR_TEXT, font=font_uc)
    return (cx, cy, x1, y1, x2, y2)

# ==============================================================================
# HÌNH 6: QUẢN TRỊ HỆ THỐNG (ADMIN DASHBOARD)
# ==============================================================================
def render_hinh_6():
    W, H = 2300, 1450
    im = Image.new('RGB', (W, H), '#FFFFFF')
    d = ImageDraw.Draw(im)
    
    d.rectangle([250, 50, 2200, 1370], outline=COLOR_SYSTEM_BORDER, width=4)
    t = "Quản trị Hệ thống (Admin Dashboard)"
    b = d.textbbox((0, 0), t, font=font_title)
    d.text(((250 + 2200 - (b[2]-b[0]))/2, 85), t, fill=COLOR_TEXT, font=font_title)
    
    pt_admin = draw_actor(d, 130, 720, "Quản trị viên", "(Admin)")
    
    admin_ucs = [
        "UC11: Quản lý Danh mục & Thương hiệu",
        "UC12: Quản lý 100 Sản phẩm & Thông số thực chiến",
        "UC13: Quản lý Kho hàng & Nhập kho Nhà cung cấp",
        "UC14: Quản lý & Cập nhật Trạng thái Đơn hàng",
        "UC15: Quản lý Người dùng & Phân quyền hệ thống",
        "UC16: Thẩm định Kỹ thuật & Xử lý Bảo hành Laser",
        "UC18: Quản lý Khách hàng 360 & Cấp hạn mức",
        "UC20: Báo cáo Tài chính PnL (Doanh thu, COGS)",
        "UC21: Giám sát Chỉ huy Cockpit & Kiểm toán"
    ]
    
    coords = []
    y_start = 220
    step_y = 125
    for i, name in enumerate(admin_ucs):
        cy = y_start + i * step_y
        c = draw_uc_ellipse(d, 1450, cy, 660, 76, name)
        coords.append(c)
        d.line([pt_admin[0] + 45, pt_admin[1], c[2], c[1]], fill=COLOR_LINE, width=2)
        
    # include Kho hàng -> Sản phẩm
    draw_straight_dashed_arrow(d, coords[2][0] - 150, coords[2][3], coords[1][0] - 150, coords[1][5], COLOR_REL_INCLUDE, "<<include>>")
    # extend PnL -> Cockpit
    draw_straight_dashed_arrow(d, coords[7][0] - 150, coords[7][5], coords[8][0] - 150, coords[8][3], COLOR_REL_EXTEND, "<<extend>>")
    
    out = "d:/website badminton/docs/hinh_6_usecase_quan_tri.png"
    im.save(out, "PNG", dpi=(300, 300))
    print(f"Saved {out}")

# ==============================================================================
# HÌNH 7: MUA HÀNG & GIỎ HÀNG TRỰC TUYẾN (CUSTOMER PORTAL)
# ==============================================================================
def render_hinh_7():
    W, H = 2500, 1350
    im = Image.new('RGB', (W, H), '#FFFFFF')
    d = ImageDraw.Draw(im)
    
    d.rectangle([250, 50, 2400, 1270], outline=COLOR_SYSTEM_BORDER, width=4)
    t = "Mua hàng & Giỏ hàng Trực tuyến"
    b = d.textbbox((0, 0), t, font=font_title)
    d.text(((250 + 2400 - (b[2]-b[0]))/2, 85), t, fill=COLOR_TEXT, font=font_title)
    
    pt = draw_actor(d, 130, 700, "Khách hàng", "(Customer)")
    
    base_coord = draw_uc_ellipse(d, 1280, 700, 420, 80, "Mua hàng online", fill="#EFF6FF", border="#0284C7")
    d.line([pt[0] + 45, pt[1], base_coord[2], base_coord[1]], fill=COLOR_LINE, width=2)
    
    # Extend (Cột trái)
    ext1 = draw_uc_ellipse(d, 620, 500, 480, 80, "Đánh giá & Chấm sao sản phẩm")
    ext2 = draw_uc_ellipse(d, 620, 720, 480, 80, "Áp dụng Voucher giảm giá")
    
    # Customer nối vào Đánh giá
    d.line([pt[0] + 45, pt[1] - 40, ext1[2], ext1[1]], fill=COLOR_LINE, width=2)
    
    draw_straight_dashed_arrow(d, ext1[4], ext1[1], base_coord[2], base_coord[1] - 15, COLOR_REL_EXTEND, "<<extend>>")
    draw_straight_dashed_arrow(d, ext2[4], ext2[1], base_coord[2], base_coord[1] + 15, COLOR_REL_EXTEND, "<<extend>>")
    
    # Include (Cột phải)
    inc_list = [
        "Tự động cấp mã Bảo hành Laser FRS",
        "Thanh toán (COD / VietQR / Công nợ)",
        "Nhập thông tin giao hàng",
        "Chọn vợt & thông số thực chiến",
        "Đăng nhập tài khoản"
    ]
    y_starts = [260, 480, 700, 920, 1140]
    for i, name in enumerate(inc_list):
        c = draw_uc_ellipse(d, 1980, y_starts[i], 580, 80, name)
        draw_straight_dashed_arrow(d, base_coord[4], base_coord[1], c[2], c[1], COLOR_REL_INCLUDE, "<<include>>")
        
    out = "d:/website badminton/docs/hinh_7_usecase_mua_hang.png"
    im.save(out, "PNG", dpi=(300, 300))
    print(f"Saved {out}")

# ==============================================================================
# HÌNH 8: DỊCH VỤ CĂNG CƯỚC VỢT THEO LBS
# ==============================================================================
def render_hinh_8():
    W, H = 2500, 1250
    im = Image.new('RGB', (W, H), '#FFFFFF')
    d = ImageDraw.Draw(im)
    
    d.rectangle([250, 50, 2400, 1170], outline=COLOR_SYSTEM_BORDER, width=4)
    t = "Dịch vụ Kỹ thuật Căng cước Vợt theo lbs"
    b = d.textbbox((0, 0), t, font=font_title)
    d.text(((250 + 2400 - (b[2]-b[0]))/2, 85), t, fill=COLOR_TEXT, font=font_title)
    
    pt_cust = draw_actor(d, 130, 440, "Khách hàng", "(Customer)")
    pt_admin = draw_actor(d, 130, 880, "Quản trị viên", "(Admin)")
    
    base_cust = draw_uc_ellipse(d, 780, 480, 520, 84, "Đặt lịch Dịch vụ Căng cước Vợt", fill="#EFF6FF", border="#0284C7")
    base_admin = draw_uc_ellipse(d, 780, 880, 520, 84, "Tiếp nhận & Cập nhật tiến độ đan vợt", fill="#EFF6FF", border="#0284C7")
    
    d.line([pt_cust[0] + 45, pt_cust[1], base_cust[2], base_cust[1]], fill=COLOR_LINE, width=2)
    d.line([pt_admin[0] + 45, pt_admin[1], base_admin[2], base_admin[1]], fill=COLOR_LINE, width=2)
    
    # 4 Includes
    inc_list = [
        "Chọn khung giờ hẹn bàn giao",
        "Chọn kiểu đan 4 nút Yonex",
        "Chọn lực căng lbs (20 - 30 lbs)",
        "Chọn loại dây cước (BG65 / BG80)"
    ]
    y_starts = [260, 480, 700, 920]
    for i, name in enumerate(inc_list):
        c = draw_uc_ellipse(d, 1920, y_starts[i], 580, 80, name)
        draw_straight_dashed_arrow(d, base_cust[4], base_cust[1], c[2], c[1], COLOR_REL_INCLUDE, "<<include>>")
        
    out = "d:/website badminton/docs/hinh_8_usecase_cang_cuoc.png"
    im.save(out, "PNG", dpi=(300, 300))
    print(f"Saved {out}")

# ==============================================================================
# HÌNH 9: BẢO HÀNH LASER & HÓA ĐƠN FRS (ĐÃ NÂNG CẤP CHUẨN ĐẸP 100% Y HỆT HÌNH 7)
# ==============================================================================
def render_hinh_9():
    W, H = 2500, 1350
    im = Image.new('RGB', (W, H), '#FFFFFF')
    d = ImageDraw.Draw(im)
    
    d.rectangle([250, 50, 2400, 1270], outline=COLOR_SYSTEM_BORDER, width=4)
    t = "Bảo hành Laser & Hóa đơn Điện tử FRS"
    b = d.textbbox((0, 0), t, font=font_title)
    d.text(((250 + 2400 - (b[2]-b[0]))/2, 85), t, fill=COLOR_TEXT, font=font_title)
    
    # 2 Actors: Customer ở trên, Admin ở dưới (đường nét thẳng tắp)
    pt_cust = draw_actor(d, 130, 580, "Khách hàng", "(Customer)")
    pt_admin = draw_actor(d, 130, 1080, "Quản trị viên", "(Admin)")
    
    # Base Use Case nằm ở chính giữa (Center-Hub)
    base_coord = draw_uc_ellipse(d, 1280, 620, 500, 84, "Tra cứu bảo hành Laser nón vợt", fill="#EFF6FF", border="#0284C7")
    
    # Customer nối thẳng sang Base Use Case
    d.line([pt_cust[0] + 45, pt_cust[1] + 15, base_coord[2], base_coord[1]], fill=COLOR_LINE, width=2)
    
    # Cánh trái: 2 Extend UCs
    ext1 = draw_uc_ellipse(d, 620, 460, 480, 80, "Gửi khiếu nại bảo hành online")
    ext2 = draw_uc_ellipse(d, 620, 700, 480, 80, "Xuất hóa đơn DOCX chuẩn FRS")
    
    # Customer nối thẳng lên Gửi khiếu nại
    d.line([pt_cust[0] + 45, pt_cust[1] - 35, ext1[2], ext1[1]], fill=COLOR_LINE, width=2)
    
    # Extend arrows chĩa sang Base UC
    draw_straight_dashed_arrow(d, ext1[4], ext1[1], base_coord[2], base_coord[1] - 15, COLOR_REL_EXTEND, "<<extend>>")
    draw_straight_dashed_arrow(d, ext2[4], ext2[1], base_coord[2], base_coord[1] + 15, COLOR_REL_EXTEND, "<<extend>>")
    
    # Cánh phải: 3 Include UCs xếp dọc đối xứng
    inc_list = [
        "Xem chính sách bảo hành chính hãng",
        "Kiểm tra Serial Laser & Ngày xuất kho",
        "Xác thực nguồn gốc đại lý ủy quyền"
    ]
    y_starts = [380, 620, 860]
    for i, name in enumerate(inc_list):
        c = draw_uc_ellipse(d, 1980, y_starts[i], 580, 80, name)
        draw_straight_dashed_arrow(d, base_coord[4], base_coord[1], c[2], c[1], COLOR_REL_INCLUDE, "<<include>>")
        
    # Phía dưới: Quản trị viên nối thẳng sang Thẩm định kỹ thuật
    uc_admin = draw_uc_ellipse(d, 700, 1080, 560, 80, "Thẩm định Kỹ thuật & Xử lý Bảo hành")
    d.line([pt_admin[0] + 45, pt_admin[1], uc_admin[2], uc_admin[1]], fill=COLOR_LINE, width=2)
    
    out = "d:/website badminton/docs/hinh_9_usecase_bao_hanh_laser.png"
    im.save(out, "PNG", dpi=(300, 300))
    print(f"Saved {out}")

# ==============================================================================
# HÌNH 10: XÁC THỰC & ĐĂNG NHẬP
# ==============================================================================
def render_hinh_10():
    W, H = 2400, 1200
    im = Image.new('RGB', (W, H), '#FFFFFF')
    d = ImageDraw.Draw(im)
    
    d.rectangle([250, 50, 2300, 1120], outline=COLOR_SYSTEM_BORDER, width=4)
    t = "Xác thực & Bảo mật (Authentication)"
    b = d.textbbox((0, 0), t, font=font_title)
    d.text(((250 + 2300 - (b[2]-b[0]))/2, 85), t, fill=COLOR_TEXT, font=font_title)
    
    pt_user = draw_actor(d, 130, 620, "Người dùng", "(User / Khách)")
    
    base_login = draw_uc_ellipse(d, 1850, 620, 480, 86, "Đăng nhập hệ thống", fill="#EFF6FF", border="#0284C7")
    
    # 2 Extends
    ext_forgot = draw_uc_ellipse(d, 700, 300, 500, 80, "Quên mật khẩu & Nhận OTP")
    ext_reg = draw_uc_ellipse(d, 700, 550, 500, 80, "Đăng ký tài khoản mới")
    
    draw_straight_dashed_arrow(d, ext_forgot[4], ext_forgot[1], base_login[2], base_login[1] - 20, COLOR_REL_EXTEND, "<<extend>>")
    draw_straight_dashed_arrow(d, ext_reg[4], ext_reg[1], base_login[2], base_login[1] - 5, COLOR_REL_EXTEND, "<<extend>>")
    
    # 1 Include: Đăng xuất
    inc_logout = draw_uc_ellipse(d, 700, 840, 500, 80, "Đăng xuất tài khoản")
    draw_straight_dashed_arrow(d, base_login[2], base_login[1] + 20, inc_logout[4], inc_logout[1], COLOR_REL_INCLUDE, "<<include>>")
    
    # User nối thẳng ngang sang Đăng nhập hệ thống
    d.line([pt_user[0] + 45, pt_user[1], base_login[2], base_login[1]], fill=COLOR_LINE, width=2)
    # User nối xiên xuống Đăng xuất tài khoản
    d.line([pt_user[0] + 45, pt_user[1] + 30, inc_logout[2], inc_logout[1]], fill=COLOR_LINE, width=2)
    
    out = "d:/website badminton/docs/hinh_10_usecase_dang_nhap.png"
    im.save(out, "PNG", dpi=(300, 300))
    print(f"Saved {out}")

# ==============================================================================
# HÌNH 11: ĐĂNG KÝ THÀNH VIÊN
# ==============================================================================
def render_hinh_11():
    W, H = 2200, 1100
    im = Image.new('RGB', (W, H), '#FFFFFF')
    d = ImageDraw.Draw(im)
    
    d.rectangle([250, 50, 2100, 1020], outline=COLOR_SYSTEM_BORDER, width=4)
    t = "Đăng ký Thành viên (Registration)"
    b = d.textbbox((0, 0), t, font=font_title)
    d.text(((250 + 2100 - (b[2]-b[0]))/2, 85), t, fill=COLOR_TEXT, font=font_title)
    
    pt = draw_actor(d, 130, 480, "Khách vãng lai", "(Guest)")
    
    base_coord = draw_uc_ellipse(d, 650, 520, 460, 80, "Đăng ký tài khoản", fill="#EFF6FF", border="#0284C7")
    d.line([pt[0] + 45, pt[1], base_coord[2], base_coord[1]], fill=COLOR_LINE, width=2)
    
    inc_list = [
        "Kích hoạt & Phân quyền Customer",
        "Kiểm thực mật khẩu BCrypt & Regex Email",
        "Nhập thông tin cá nhân (Họ tên, SĐT, Email)"
    ]
    y_starts = [260, 520, 780]
    for i, name in enumerate(inc_list):
        c = draw_uc_ellipse(d, 1600, y_starts[i], 620, 80, name)
        draw_straight_dashed_arrow(d, base_coord[4], base_coord[1], c[2], c[1], COLOR_REL_INCLUDE, "<<include>>")
        
    out = "d:/website badminton/docs/hinh_11_usecase_dang_ky.png"
    im.save(out, "PNG", dpi=(300, 300))
    print(f"Saved {out}")

if __name__ == "__main__":
    render_hinh_6()
    render_hinh_7()
    render_hinh_8()
    render_hinh_9()
    render_hinh_10()
    render_hinh_11()
    print("HOÀN TẤT KẾT XUẤT 100% TRỌN BỘ 6 SƠ ĐỒ USE CASE PHÂN RÃ!")
