# -*- coding: utf-8 -*-
import math
import os
import sys
from PIL import Image, ImageDraw, ImageFont

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# ==============================================================
# BỘ CÔNG CỤ ĐỒ HỌA TOÁN HỌC PIL CHUẨN MONOCHROME IN ẤN 300 DPI
# ==============================================================
try:
    font_main_title = ImageFont.truetype("arialbd.ttf", 36)
    font_section = ImageFont.truetype("arialbd.ttf", 25)
    font_actor = ImageFont.truetype("arialbd.ttf", 22)
    font_uc = ImageFont.truetype("arial.ttf", 17)
    font_uc_bold = ImageFont.truetype("arialbd.ttf", 18)
    font_tag = ImageFont.truetype("ariali.ttf", 15)
except:
    font_main_title = font_section = font_actor = font_uc = font_uc_bold = font_tag = ImageFont.load_default()

COLOR_BLACK = "#000000"
COLOR_LINE = "#000000"
COLOR_BG = "#FFFFFF"

def draw_actor(draw, x, y, name, label_pos="bottom"):
    r = 28
    # Đầu tròn
    draw.ellipse([x - r, y - r, x + r, y + r], fill=COLOR_BG, outline=COLOR_BLACK, width=2)
    # Thân
    draw.line([x, y + r, x, y + r + 65], fill=COLOR_BLACK, width=2)
    # Tay (ay = y + r + 24 = y + 52) — vẽ ngang chuẩn UML để tia nối khớp đầu tay
    ay = y + r + 24
    draw.line([x - 40, ay, x + 40, ay], fill=COLOR_BLACK, width=2)
    # Chân
    by = y + r + 65
    draw.line([x, by, x - 32, by + 60], fill=COLOR_BLACK, width=2)
    draw.line([x, by, x + 32, by + 60], fill=COLOR_BLACK, width=2)
    
    lines = name.split("\n")
    if label_pos == "bottom":
        cur_y = by + 68
        for l in lines:
            b = draw.textbbox((0, 0), l, font=font_actor)
            nw = b[2] - b[0]
            draw.text((x - nw / 2, cur_y), l, fill=COLOR_BLACK, font=font_actor)
            cur_y += 24
        bottom_most = cur_y
    elif label_pos == "left":
        cur_y = y - len(lines) * 12
        for l in lines:
            b = draw.textbbox((0, 0), l, font=font_actor)
            nw = b[2] - b[0]
            draw.text((x - 55 - nw, cur_y), l, fill=COLOR_BLACK, font=font_actor)
            cur_y += 24
        bottom_most = by + 60
    return (x, ay, y - r, by + 60, bottom_most)

def draw_ellipse_uc(draw, cx, cy, w, h, text, is_bold=False):
    x1, y1 = cx - w/2, cy - h/2
    x2, y2 = cx + w/2, cy + h/2
    draw.ellipse([x1, y1, x2, y2], fill=COLOR_BG, outline=COLOR_BLACK, width=2)
    f = font_uc_bold if is_bold else font_uc
    
    lines = text.split("\n")
    line_h = 23
    total_h = len(lines) * line_h
    start_y = cy - total_h / 2 + 2
    for idx, l in enumerate(lines):
        b = draw.textbbox((0, 0), l, font=f)
        tw = b[2] - b[0]
        draw.text((cx - tw / 2, start_y + idx * line_h), l, fill=COLOR_BLACK, font=f)
    return (cx, cy, x1, y1, x2, y2)

def draw_dashed_arrow(draw, p1, p2, label=""):
    x1, y1 = p1
    x2, y2 = p2
    dist = math.hypot(x2 - x1, y2 - y1)
    if dist == 0: return
    dx = (x2 - x1) / dist
    dy = (y2 - y1) / dist
    
    dash, space = 8, 6
    cur = 0
    while cur < dist - 12:
        nxt = min(cur + dash, dist - 12)
        draw.line([x1 + dx * cur, y1 + dy * cur, x1 + dx * nxt, y1 + dy * nxt], fill=COLOR_BLACK, width=2)
        cur += dash + space
        
    angle = math.atan2(dy, dx)
    spread = math.pi / 6
    size = 14
    p_a = (x2 - size * math.cos(angle - spread), y2 - size * math.sin(angle - spread))
    p_b = (x2 - size * math.cos(angle + spread), y2 - size * math.sin(angle + spread))
    draw.line([p_a[0], p_a[1], x2, y2], fill=COLOR_BLACK, width=2)
    draw.line([p_b[0], p_b[1], x2, y2], fill=COLOR_BLACK, width=2)
    
    if label:
        mx = (x1 + x2) / 2
        my = (y1 + y2) / 2
        b = draw.textbbox((0, 0), label, font=font_tag)
        bw = b[2] - b[0]
        bh = b[3] - b[1]
        draw.rectangle([mx - bw/2 - 4, my - bh/2 - 2, mx + bw/2 + 4, my + bh/2 + 2], fill="#FFFFFF")
        draw.text((mx - bw/2, my - bh/2 - 1), label, fill=COLOR_BLACK, font=font_tag)

def draw_generalization(draw, child_top, parent_bottom):
    cx = child_top[0]
    y_child = child_top[1]
    y_parent = parent_bottom[1]
    
    tri_h = 22
    tri_w = 12
    draw.line([cx, y_child, cx, y_parent + tri_h], fill=COLOR_BLACK, width=2)
    draw.polygon([(cx, y_parent), (cx - tri_w, y_parent + tri_h), (cx + tri_w, y_parent + tri_h)], fill="#FFFFFF", outline=COLOR_BLACK)

# ==============================================================
# 1. HÌNH 5: SƠ ĐỒ USE CASE TỔNG QUÁT HỆ THỐNG (delegated to single source of truth)
# ==============================================================
def render_overview():
    from render_so_do_usecase_perfect import render_overview as render_perfect
    render_perfect()

# ==============================================================
# 2. HÌNH 6: QUẢN TRỊ HỆ THỐNG ADMIN OPERATIONS (docs/LAB1/hinh_6_usecase_quan_tri.png)
# ==============================================================
def render_hinh_6():
    W, H = 1680, 2120
    img = Image.new('RGB', (W, H), color='#FFFFFF')
    draw = ImageDraw.Draw(img)

    SYS_L, SYS_R, SYS_T, SYS_B = 340, 1600, 60, 2060
    draw.rectangle([SYS_L, SYS_T, SYS_R, SYS_B], fill=COLOR_BG, outline=COLOR_BLACK, width=3)

    title = "Quản trị Hệ thống (Admin Operations)"
    b = draw.textbbox((0, 0), title, font=font_main_title)
    draw.text(((W - (b[2] - b[0])) / 2, SYS_T + 25), title, fill=COLOR_BLACK, font=font_main_title)

    ADMIN = draw_actor(draw, 160, 990, "Quản trị viên\n(Admin)")

    ucs = [
        ("UC13: Quản lý Danh mục Sản phẩm", 1020, 175, 520, 78),
        ("UC14: Quản lý Sản phẩm & Thông số Kỹ thuật Vợt", 1020, 330, 620, 78),
        ("UC15: Quản lý Tồn kho & Cảnh báo Sắp hết hàng", 1020, 485, 600, 78),
        ("UC16: Quản lý Đơn hàng & Duyệt Thanh toán VietQR", 1020, 640, 620, 78),
        ("UC17: Quản lý & Phát hành Hóa đơn Điện tử (VAT)", 1020, 795, 620, 78),
        ("UC18: Quản lý Tài khoản & Phân quyền Người dùng", 1020, 950, 620, 78),
        ("UC19: Tiếp nhận, Thẩm định & Xử lý Bảo hành Vợt", 1020, 1105, 620, 78),
        ("UC20: Tiếp nhận & Cập nhật Tiến độ Căng cước Vợt", 1020, 1260, 620, 78),
        ("UC21: Quản lý Hồ sơ Khách hàng & Điểm thưởng", 1020, 1415, 600, 78),
        ("UC22: Quản lý Mã giảm giá, Flash Sale, Banner & Tin tức", 1020, 1570, 680, 78),
        ("UC23: Kiểm duyệt Đánh giá & Xử lý Liên hệ Khách hàng", 1020, 1725, 660, 78),
        ("UC24: Thống kê Doanh thu - Lợi nhuận, Xuất Báo cáo & Nhật ký", 1020, 1880, 730, 78),
    ]

    for text, cx, cy, w, h in ucs:
        box = draw_ellipse_uc(draw, cx, cy, w, h, text)
        draw.line([ADMIN[0] + 40, ADMIN[1], box[2], box[1]], fill=COLOR_LINE, width=2)

    out_path = os.path.join(_SCRIPT_DIR, "hinh_6_usecase_quan_tri.png")
    img.save(out_path, "PNG", dpi=(300, 300))
    print(f"SUCCESS: {out_path}")

# ==============================================================
# 3. HÌNH 7: MUA HÀNG & GIỎ HÀNG TRỰC TUYẾN (docs/hinh_7_usecase_mua_hang.png)
# ==============================================================
def render_hinh_7():
    W, H = 2400, 1380
    img = Image.new('RGB', (W, H), color='#FFFFFF')
    draw = ImageDraw.Draw(img)
    
    SYS_L, SYS_R, SYS_T, SYS_B = 340, 2340, 60, 1320
    draw.rectangle([SYS_L, SYS_T, SYS_R, SYS_B], fill=COLOR_BG, outline=COLOR_BLACK, width=3)
    
    title = "Mua hàng & Giỏ hàng Trực tuyến"
    b = draw.textbbox((0, 0), title, font=font_main_title)
    draw.text(((W - (b[2] - b[0])) / 2, SYS_T + 20), title, fill=COLOR_BLACK, font=font_main_title)
    
    # y = 628 -> tay ay = 628 + 52 = 680 (ngang hoàn toàn với Mua hàng online!)
    CUST = draw_actor(draw, 150, 628, "Khách hàng\n(Customer)")
    
    UC_Review = draw_ellipse_uc(draw, 720, 420, 460, 90, "Đánh giá & Chấm sao sản phẩm")
    UC_Voucher = draw_ellipse_uc(draw, 720, 890, 440, 90, "Áp dụng Voucher giảm giá")
    
    UC_Buy = draw_ellipse_uc(draw, 1340, 680, 440, 100, "Mua hàng online", is_bold=True)
    
    UC_Laser = draw_ellipse_uc(draw, 1980, 200, 460, 84, "Tự động cấp mã Bảo hành Laser FRS")
    UC_Pay = draw_ellipse_uc(draw, 1980, 390, 460, 84, "Thanh toán (COD / VietQR / Công nợ ĐH)")
    UC_Shipping = draw_ellipse_uc(draw, 1980, 580, 440, 84, "Nhập thông tin giao hàng")
    UC_Cart = draw_ellipse_uc(draw, 1980, 770, 440, 84, "Quản lý Giỏ hàng & Số lượng")
    UC_Select = draw_ellipse_uc(draw, 1980, 960, 460, 84, "Chọn vợt & thông số thực chiến")
    UC_Login = draw_ellipse_uc(draw, 1980, 1150, 440, 84, "Đăng nhập tài khoản")
    
    draw.line([CUST[0] + 40, CUST[1] - 40, UC_Review[2], UC_Review[1]], fill=COLOR_LINE, width=2)
    draw.line([CUST[0] + 40, CUST[1], UC_Buy[2], UC_Buy[1]], fill=COLOR_LINE, width=2)
    
    draw_dashed_arrow(draw, (UC_Review[4], UC_Review[1]), (UC_Buy[2] + 40, UC_Buy[3]), "<<extend>>")
    draw_dashed_arrow(draw, (UC_Voucher[4], UC_Voucher[1]), (UC_Buy[2] + 40, UC_Buy[5]), "<<extend>>")
    
    draw_dashed_arrow(draw, (UC_Buy[4], UC_Buy[1] - 30), (UC_Laser[2], UC_Laser[1]), "<<include>>")
    draw_dashed_arrow(draw, (UC_Buy[4], UC_Buy[1] - 15), (UC_Pay[2], UC_Pay[1]), "<<include>>")
    draw_dashed_arrow(draw, (UC_Buy[4], UC_Buy[1]), (UC_Shipping[2], UC_Shipping[1]), "<<include>>")
    draw_dashed_arrow(draw, (UC_Buy[4], UC_Buy[1] + 15), (UC_Cart[2], UC_Cart[1]), "<<include>>")
    draw_dashed_arrow(draw, (UC_Buy[4], UC_Buy[1] + 30), (UC_Select[2], UC_Select[1]), "<<include>>")
    draw_dashed_arrow(draw, (UC_Buy[4], UC_Buy[1] + 45), (UC_Login[2], UC_Login[1]), "<<include>>")
    
    out_path = os.path.join(_SCRIPT_DIR, "hinh_7_usecase_mua_hang.png")
    img.save(out_path, "PNG", dpi=(300, 300))
    print(f"SUCCESS: {out_path}")

# ==============================================================
# 4. HÌNH 8: DỊCH VỤ CĂNG CƯỚC VỢT THEO LBS (docs/hinh_8_usecase_cang_cuoc.png)
# ==============================================================
def render_hinh_8():
    W, H = 2200, 1200
    img = Image.new('RGB', (W, H), color='#FFFFFF')
    draw = ImageDraw.Draw(img)
    
    SYS_L, SYS_R, SYS_T, SYS_B = 340, 2140, 60, 1140
    draw.rectangle([SYS_L, SYS_T, SYS_R, SYS_B], fill=COLOR_BG, outline=COLOR_BLACK, width=3)
    
    title = "Dịch vụ Kỹ thuật Căng cước Vợt theo lbs"
    b = draw.textbbox((0, 0), title, font=font_main_title)
    draw.text(((W - (b[2] - b[0])) / 2, SYS_T + 20), title, fill=COLOR_BLACK, font=font_main_title)
    
    # CUST y = 398 -> tay ay = 450 (ngang với UC_Book)
    # ADMIN y = 898 -> tay ay = 950 (ngang với UC_Process)
    CUST = draw_actor(draw, 150, 398, "Khách hàng\n(Customer)")
    ADMIN = draw_actor(draw, 150, 898, "Quản trị viên\n(Admin)")
    
    UC_Book = draw_ellipse_uc(draw, 780, 450, 460, 96, "Đặt lịch Dịch vụ Căng cước Vợt", is_bold=True)
    UC_Process = draw_ellipse_uc(draw, 780, 950, 480, 96, "Tiếp nhận & Cập nhật tiến độ đan vợt", is_bold=True)
    
    UC_Time = draw_ellipse_uc(draw, 1650, 180, 460, 84, "Chọn khung giờ hẹn bàn giao")
    UC_4Knot = draw_ellipse_uc(draw, 1650, 360, 460, 84, "Chọn kiểu đan 4 nút Yonex")
    UC_Lbs = draw_ellipse_uc(draw, 1650, 540, 460, 84, "Chọn lực căng lbs (20 - 30 lbs)")
    UC_String = draw_ellipse_uc(draw, 1650, 720, 460, 84, "Chọn loại dây cước (BG65 / BG80)")
    UC_Check = draw_ellipse_uc(draw, 1650, 950, 480, 84, "Kiểm tra lực căng máy điện tử & Bàn giao")
    
    draw.line([CUST[0] + 40, CUST[1], UC_Book[2], UC_Book[1]], fill=COLOR_LINE, width=2)
    draw.line([ADMIN[0] + 40, ADMIN[1], UC_Process[2], UC_Process[1]], fill=COLOR_LINE, width=2)
    
    draw_dashed_arrow(draw, (UC_Book[4], UC_Book[1] - 30), (UC_Time[2], UC_Time[1]), "<<include>>")
    draw_dashed_arrow(draw, (UC_Book[4], UC_Book[1] - 10), (UC_4Knot[2], UC_4Knot[1]), "<<include>>")
    draw_dashed_arrow(draw, (UC_Book[4], UC_Book[1] + 10), (UC_Lbs[2], UC_Lbs[1]), "<<include>>")
    draw_dashed_arrow(draw, (UC_Book[4], UC_Book[1] + 30), (UC_String[2], UC_String[1]), "<<include>>")
    
    draw_dashed_arrow(draw, (UC_Process[4], UC_Process[1]), (UC_Check[2], UC_Check[1]), "<<include>>")
    
    out_path = os.path.join(_SCRIPT_DIR, "hinh_8_usecase_cang_cuoc.png")
    img.save(out_path, "PNG", dpi=(300, 300))
    print(f"SUCCESS: {out_path}")

# ==============================================================
# 5. HÌNH 9: BẢO HÀNH LASER & HÓA ĐƠN FRS (docs/hinh_9_usecase_bao_hanh_laser.png)
# ==============================================================
def render_hinh_9():
    W, H = 2300, 1380
    img = Image.new('RGB', (W, H), color='#FFFFFF')
    draw = ImageDraw.Draw(img)
    
    SYS_L, SYS_R, SYS_T, SYS_B = 340, 2240, 60, 1320
    draw.rectangle([SYS_L, SYS_T, SYS_R, SYS_B], fill=COLOR_BG, outline=COLOR_BLACK, width=3)
    
    title = "Bảo hành Laser & Hóa đơn Điện tử FRS"
    b = draw.textbbox((0, 0), title, font=font_main_title)
    draw.text(((W - (b[2] - b[0])) / 2, SYS_T + 20), title, fill=COLOR_BLACK, font=font_main_title)
    
    # Guest và Customer canh x = 170 để nhãn text không bị tràn biên trái
    GUEST = draw_actor(draw, 170, 230, "Khách vãng lai\n(Guest)")
    CUST = draw_actor(draw, 170, 710, "Khách hàng\n(Customer)")
    ADMIN = draw_actor(draw, 170, 1088, "Quản trị viên\n(Admin)")
    
    # Kế thừa Customer --|> Guest: nối từ đỉnh đầu Customer lên dưới chân/nhãn Guest
    draw_generalization(draw, (170, CUST[2]), (170, GUEST[4] + 15))
    
    UC_Policy = draw_ellipse_uc(draw, 780, 240, 460, 84, "Xem chính sách bảo hành chính hãng")
    UC_Claim = draw_ellipse_uc(draw, 780, 560, 460, 84, "Gửi khiếu nại bảo hành online")
    UC_Docx = draw_ellipse_uc(draw, 780, 780, 460, 84, "Xuất hóa đơn DOCX chuẩn FRS")
    
    UC_Lookup = draw_ellipse_uc(draw, 1680, 500, 480, 96, "Tra cứu Serial Laser nón vợt\n(Công khai)", is_bold=True)
    UC_Serial = draw_ellipse_uc(draw, 1680, 240, 480, 84, "Kiểm tra Serial Laser & Đại lý ủy quyền")
    
    UC_Approve = draw_ellipse_uc(draw, 780, 1140, 480, 84, "Thẩm định Kỹ thuật & Xử lý Bảo hành", is_bold=True)
    UC_Status = draw_ellipse_uc(draw, 1680, 1140, 480, 84, "Cập nhật tiến độ thẩm định Laser FRS")
    
    draw.line([GUEST[0] + 40, GUEST[1], UC_Policy[2], UC_Policy[1]], fill=COLOR_LINE, width=2)
    draw.line([GUEST[0] + 40, GUEST[1] + 25, UC_Lookup[2], UC_Lookup[1] - 25], fill=COLOR_LINE, width=2)
    
    draw.line([CUST[0] + 40, CUST[1] - 30, UC_Claim[2], UC_Claim[1]], fill=COLOR_LINE, width=2)
    draw.line([CUST[0] + 40, CUST[1] + 15, UC_Docx[2], UC_Docx[1]], fill=COLOR_LINE, width=2)
    
    draw_dashed_arrow(draw, (UC_Claim[4], UC_Claim[1]), (UC_Lookup[2], UC_Lookup[1] + 10), "<<extend>>")
    draw_dashed_arrow(draw, (UC_Docx[4], UC_Docx[1]), (UC_Lookup[2] + 40, UC_Lookup[5]), "<<extend>>")
    draw_dashed_arrow(draw, (UC_Lookup[0], UC_Lookup[3]), (UC_Serial[0], UC_Serial[5]), "<<include>>")
    
    draw.line([ADMIN[0] + 40, ADMIN[1], UC_Approve[2], UC_Approve[1]], fill=COLOR_LINE, width=2)
    draw_dashed_arrow(draw, (UC_Approve[4], UC_Approve[1]), (UC_Status[2], UC_Status[1]), "<<include>>")
    
    out_path = os.path.join(_SCRIPT_DIR, "hinh_9_usecase_bao_hanh_laser.png")
    img.save(out_path, "PNG", dpi=(300, 300))
    print(f"SUCCESS: {out_path}")

# ==============================================================
# 6. HÌNH 10: XÁC THỰC & BẢO MẬT (docs/hinh_10_usecase_dang_nhap.png)
# ==============================================================
def render_hinh_10():
    W, H = 2100, 1200
    img = Image.new('RGB', (W, H), color='#FFFFFF')
    draw = ImageDraw.Draw(img)
    
    SYS_L, SYS_R, SYS_T, SYS_B = 340, 2040, 60, 1140
    draw.rectangle([SYS_L, SYS_T, SYS_R, SYS_B], fill=COLOR_BG, outline=COLOR_BLACK, width=3)
    
    title = "Xác thực & Bảo mật (Authentication)"
    b = draw.textbbox((0, 0), title, font=font_main_title)
    draw.text(((W - (b[2] - b[0])) / 2, SYS_T + 20), title, fill=COLOR_BLACK, font=font_main_title)
    
    # USER y = 548 -> tay ay = 600 (ngang hoàn toàn với Đăng nhập hệ thống!)
    USER = draw_actor(draw, 140, 548, "Người dùng\n(User / Khách)")
    
    UC_Forgot = draw_ellipse_uc(draw, 780, 220, 460, 84, "Quên mật khẩu & Nhận OTP")
    UC_Register = draw_ellipse_uc(draw, 780, 440, 460, 84, "Đăng ký tài khoản mới")
    UC_Logout = draw_ellipse_uc(draw, 780, 780, 460, 84, "Đăng xuất tài khoản")
    UC_Security = draw_ellipse_uc(draw, 780, 980, 480, 84, "Xác thực PBKDF2 & Khóa Brute-force")
    
    UC_Login = draw_ellipse_uc(draw, 1580, 600, 460, 96, "Đăng nhập hệ thống", is_bold=True)
    
    draw.line([USER[0] + 40, USER[1], UC_Login[2], UC_Login[1]], fill=COLOR_LINE, width=2)
    draw.line([USER[0] + 40, USER[1] + 30, UC_Logout[2], UC_Logout[1]], fill=COLOR_LINE, width=2)
    
    draw_dashed_arrow(draw, (UC_Forgot[4], UC_Forgot[1]), (UC_Login[2] + 40, UC_Login[3]), "<<extend>>")
    draw_dashed_arrow(draw, (UC_Register[4], UC_Register[1]), (UC_Login[2], UC_Login[1] - 15), "<<extend>>")
    draw_dashed_arrow(draw, (UC_Logout[4], UC_Logout[1]), (UC_Login[2], UC_Login[1] + 15), "<<include>>")
    draw_dashed_arrow(draw, (UC_Login[2] + 40, UC_Login[5]), (UC_Security[4], UC_Security[1]), "<<include>>")
    
    out_path = os.path.join(_SCRIPT_DIR, "hinh_10_usecase_dang_nhap.png")
    img.save(out_path, "PNG", dpi=(300, 300))
    print(f"SUCCESS: {out_path}")

# ==============================================================
# 7. HÌNH 11: ĐĂNG KÝ THÀNH VIÊN (docs/hinh_11_usecase_dang_ky.png)
# ==============================================================
def render_hinh_11():
    W, H = 2100, 1150
    img = Image.new('RGB', (W, H), color='#FFFFFF')
    draw = ImageDraw.Draw(img)
    
    SYS_L, SYS_R, SYS_T, SYS_B = 340, 2040, 60, 1090
    draw.rectangle([SYS_L, SYS_T, SYS_R, SYS_B], fill=COLOR_BG, outline=COLOR_BLACK, width=3)
    
    title = "Đăng ký Thành viên (Registration)"
    b = draw.textbbox((0, 0), title, font=font_main_title)
    draw.text(((W - (b[2] - b[0])) / 2, SYS_T + 20), title, fill=COLOR_BLACK, font=font_main_title)
    
    # GUEST y = 528 -> tay ay = 580 (ngang hoàn toàn với Đăng ký tài khoản!)
    GUEST = draw_actor(draw, 140, 528, "Khách vãng lai\n(Guest)")
    
    UC_Reg = draw_ellipse_uc(draw, 780, 580, 440, 96, "Đăng ký tài khoản", is_bold=True)
    
    UC_Info = draw_ellipse_uc(draw, 1580, 200, 480, 84, "Nhập thông tin cá nhân (Họ tên, SĐT, Email)")
    UC_Validate = draw_ellipse_uc(draw, 1580, 440, 480, 84, "Xác thực PBKDF2, Tuổi >=18 & Email")
    UC_Activate = draw_ellipse_uc(draw, 1580, 680, 480, 84, "Kích hoạt & Phân quyền Customer")
    UC_Wallet = draw_ellipse_uc(draw, 1580, 920, 480, 84, "Khởi tạo Giỏ hàng & Điểm VIP (0đ)")
    
    draw.line([GUEST[0] + 40, GUEST[1], UC_Reg[2], UC_Reg[1]], fill=COLOR_LINE, width=2)
    
    draw_dashed_arrow(draw, (UC_Reg[4], UC_Reg[1] - 30), (UC_Info[2], UC_Info[1]), "<<include>>")
    draw_dashed_arrow(draw, (UC_Reg[4], UC_Reg[1] - 10), (UC_Validate[2], UC_Validate[1]), "<<include>>")
    draw_dashed_arrow(draw, (UC_Reg[4], UC_Reg[1] + 10), (UC_Activate[2], UC_Activate[1]), "<<include>>")
    draw_dashed_arrow(draw, (UC_Reg[4], UC_Reg[1] + 30), (UC_Wallet[2], UC_Wallet[1]), "<<include>>")
    
    out_path = os.path.join(_SCRIPT_DIR, "hinh_11_usecase_dang_ky.png")
    img.save(out_path, "PNG", dpi=(300, 300))
    print(f"SUCCESS: {out_path}")

if __name__ == '__main__':
    if "--only-hinh7" in sys.argv:
        render_hinh_7()
    else:
        render_overview()
        render_hinh_6()
        render_hinh_7()
        render_hinh_8()
        render_hinh_9()
        render_hinh_10()
        render_hinh_11()
        print("HOÀN TẤT KẾT XUẤT 100% TRỌN BỘ 7 SƠ ĐỒ USE CASE CHUẨN MONOCHROME IN ẤN 300 DPI!")
