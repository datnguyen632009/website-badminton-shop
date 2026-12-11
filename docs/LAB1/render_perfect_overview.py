# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import math

# Kích thước siêu nét chuẩn in ấn 300 DPI (2800 x 1900 px)
WIDTH = 2800
HEIGHT = 1900

img = Image.new('RGB', (WIDTH, HEIGHT), color='#FFFFFF')
draw = ImageDraw.Draw(img)

# Load font Windows
try:
    font_title = ImageFont.truetype("arialbd.ttf", 42)
    font_section = ImageFont.truetype("arialbd.ttf", 25)
    font_actor_name = ImageFont.truetype("arialbd.ttf", 26)
    font_actor_sub = ImageFont.truetype("ariali.ttf", 20)
    font_uc = ImageFont.truetype("arialbd.ttf", 19)
    font_auth = ImageFont.truetype("arialbd.ttf", 23)
    font_tag = ImageFont.truetype("arialbd.ttf", 15)
except:
    font_title = font_section = font_actor_name = font_actor_sub = font_uc = font_auth = font_tag = ImageFont.load_default()

# Màu sắc chuyên nghiệp chuẩn Enterprise UML 2.5
COLOR_SYSTEM_BG = "#FFFFFF"
COLOR_SYSTEM_BORDER = "#0F172A"
COLOR_BOX_BG = "#F8FAFC"
COLOR_BOX_BORDER = "#475569"
COLOR_ACTOR = "#0F172A"
COLOR_UC_FILL = "#FFFFFF"
COLOR_UC_BORDER = "#1D4ED8"
COLOR_AUTH_BORDER = "#0284C7"
COLOR_AUTH_FILL = "#F0F9FF"
COLOR_LINE = "#334155"
COLOR_TEXT = "#0F172A"
COLOR_REL_INCLUDE = "#DC2626"
COLOR_REL_EXTEND = "#7C3AED"

# 1. Khung Hệ thống lớn (System Boundary)
SYS_L = 360
SYS_R = 2440
SYS_T = 65
SYS_B = 1820

draw.rectangle([SYS_L, SYS_T, SYS_R, SYS_B], fill=COLOR_SYSTEM_BG, outline=COLOR_SYSTEM_BORDER, width=4)

# Tiêu đề hệ thống
title_text = "HỆ THỐNG WEBSITE BÁN VỢT CẦU LÔNG BADMINTON SHOP"
bbox = draw.textbbox((0, 0), title_text, font=font_title)
tw = bbox[2] - bbox[0]
draw.text(((WIDTH - tw) / 2, SYS_T + 22), title_text, fill=COLOR_TEXT, font=font_title)

# 2. Hai phân khu chức năng (Box Packages)
BOX_Y1 = 150
BOX_Y2 = 1770

# Khối Khách hàng (Bên trái)
BOX1_L = 390
BOX1_R = 1200
draw.rectangle([BOX1_L, BOX_Y1, BOX1_R, BOX_Y2], fill=COLOR_BOX_BG, outline=COLOR_BOX_BORDER, width=2)
box1_title = "Nhóm Chức năng Chung & Khách hàng (Customer Portal)"
draw.text((BOX1_L + 25, BOX_Y1 + 18), box1_title, fill=COLOR_TEXT, font=font_section)

# Khối Quản trị (Bên phải)
BOX2_L = 1600
BOX2_R = 2410
draw.rectangle([BOX2_L, BOX_Y1, BOX2_R, BOX_Y2], fill=COLOR_BOX_BG, outline=COLOR_BOX_BORDER, width=2)
box2_title = "Nhóm Chức năng Vận hành & Quản trị (Admin Dashboard)"
draw.text((BOX2_L + 25, BOX_Y1 + 18), box2_title, fill=COLOR_TEXT, font=font_section)

# 3. TRỤC XÁC THỰC TRUNG TÂM (CENTER AUTHENTICATION HUB - CHỈ GHI "Đăng nhập hệ thống")
CENTER_X = 1400
AUTH_Y = 250
AUTH_W = 340
AUTH_H = 82

# Vẽ Elip Đăng nhập hệ thống ở chính giữa trục trung tâm
draw.ellipse([CENTER_X - AUTH_W/2, AUTH_Y - AUTH_H/2, CENTER_X + AUTH_W/2, AUTH_Y + AUTH_H/2],
             fill=COLOR_AUTH_FILL, outline=COLOR_AUTH_BORDER, width=3)
auth_text = "Đăng nhập hệ thống"
b_a = draw.textbbox((0, 0), auth_text, font=font_auth)
draw.text((CENTER_X - (b_a[2]-b_a[0])/2, AUTH_Y - 14), auth_text, fill="#0369A1", font=font_auth)

# Vẽ Elip Quên mật khẩu & OTP nằm ngay dưới Đăng nhập hệ thống
FORGOT_Y = 375
FORGOT_W = 280
FORGOT_H = 68
draw.ellipse([CENTER_X - FORGOT_W/2, FORGOT_Y - FORGOT_H/2, CENTER_X + FORGOT_W/2, FORGOT_Y + FORGOT_H/2],
             fill="#FAF5FF", outline=COLOR_REL_EXTEND, width=2)
f_line1 = "Quên mật khẩu & Nhận OTP"
b_f1 = draw.textbbox((0, 0), f_line1, font=font_tag)
draw.text((CENTER_X - (b_f1[2]-b_f1[0])/2, FORGOT_Y - 9), f_line1, fill="#6B21A8", font=font_tag)

# 4. DANH SÁCH USE CASES ĐƯỢC BỐ TRÍ DỊCH CHUYỂN XUỐNG DƯỚI ĐỂ TẠO KHOẢNG HỞ THOÁNG TRÊN CÙNG
uc_customer = [
    "UC01: Đăng ký tài khoản mới",
    "UC02: Tìm kiếm, lọc & Xem sản phẩm",
    "UC03: Tra cứu bảo hành Laser nón vợt (FRS)",
    "UC04: Xem chính sách & Hướng dẫn kỹ thuật",
    "UC05: Quản lý Giỏ hàng & Đặt hàng online",
    "UC06: Đặt lịch Dịch vụ Kỹ thuật Căng cước (lbs)",
    "UC07: Gửi yêu cầu Bảo hành Laser & Đánh giá",
    "UC08: Theo dõi đơn hàng & Xuất hóa đơn DOCX",
    "UC09: Quản lý Hồ sơ cá nhân & Ví công nợ",
    "UC10: Quản lý Yêu thích & AI Copilot tư vấn"
]

uc_admin = [
    "UC11: Quản lý Danh mục & Thương hiệu",
    "UC12: Quản lý sản phẩm & Thông số thực chiến",
    "UC13: Quản lý Kho hàng & Nhập kho Nhà cung cấp",
    "UC14: Quản lý & Cập nhật Trạng thái Đơn hàng",
    "UC15: Quản lý Người dùng & Phân quyền hệ thống",
    "UC16: Thẩm định Kỹ thuật & Xử lý Bảo hành Laser",
    "UC17: Tiếp nhận & Cập nhật Tiến độ Căng cước Vợt",
    "UC18: Quản lý Khách hàng 360 & Cấp hạn mức Công nợ",
    "UC19: Quản lý Voucher & Chương trình Khuyến mãi",
    "UC20: Báo cáo Tài chính PnL (Doanh thu, COGS, Lãi gộp)",
    "UC21: Giám sát Chỉ huy Cockpit & Nhật ký Kiểm toán"
]

UC_W = 600
UC_H = 68

START_Y_CUST = 550
STEP_Y_CUST = 128

cust_coords = []
for i, name in enumerate(uc_customer):
    cx = (BOX1_L + BOX1_R) / 2
    cy = START_Y_CUST + i * STEP_Y_CUST
    x1, y1 = cx - UC_W / 2, cy - UC_H / 2
    x2, y2 = cx + UC_W / 2, cy + UC_H / 2
    draw.ellipse([x1, y1, x2, y2], fill=COLOR_UC_FILL, outline=COLOR_UC_BORDER, width=2)
    b = draw.textbbox((0, 0), name, font=font_uc)
    tw, th = b[2] - b[0], b[3] - b[1]
    draw.text((cx - tw / 2, cy - th / 2 - 2), name, fill=COLOR_TEXT, font=font_uc)
    cust_coords.append((cx, cy, x1, y1, x2, y2))

START_Y_ADMIN = 550
STEP_Y_ADMIN = 115

admin_coords = []
for i, name in enumerate(uc_admin):
    cx = (BOX2_L + BOX2_R) / 2
    cy = START_Y_ADMIN + i * STEP_Y_ADMIN
    x1, y1 = cx - UC_W / 2, cy - UC_H / 2
    x2, y2 = cx + UC_W / 2, cy + UC_H / 2
    draw.ellipse([x1, y1, x2, y2], fill=COLOR_UC_FILL, outline=COLOR_UC_BORDER, width=2)
    b = draw.textbbox((0, 0), name, font=font_uc)
    tw, th = b[2] - b[0], b[3] - b[1]
    draw.text((cx - tw / 2, cy - th / 2 - 2), name, fill=COLOR_TEXT, font=font_uc)
    admin_coords.append((cx, cy, x1, y1, x2, y2))

# ==============================================================
# 5. HÀM VẼ ĐƯỜNG NÉT ĐỨT VÀ MŨI TÊN CHUẨN UML
# ==============================================================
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

def draw_corridor_arrow(draw, start_pt, corridor_x, end_pt, color, label=""):
    sx, sy = start_pt
    ex, ey = end_pt
    draw_dashed_segment(draw, (sx, sy), (corridor_x, sy), color)
    draw_dashed_segment(draw, (corridor_x, sy), (corridor_x, ey), color)
    dx = 1 if ex > corridor_x else -1
    draw_dashed_segment(draw, (corridor_x, ey), (ex - dx * 12, ey), color)
    draw_arrow_head(draw, ex, ey, dx, 0, color)
    if label:
        mid_y = (sy + ey) / 2
        draw_label_box(draw, corridor_x, mid_y, label, color)

# ==============================================================
# 6. VẼ ĐẦY ĐỦ CÁC QUAN HỆ <<INCLUDE>> VÀ <<EXTEND>> CỦA HỆ THỐNG
# ==============================================================

# A. Quản trị: UC13 (Kho hàng) --<<include>>--> UC12 (Sản phẩm)
target_12 = admin_coords[1]
source_13 = admin_coords[2]
draw_straight_dashed_arrow(draw, source_13[0] - 140, source_13[3], target_12[0] - 140, target_12[5], COLOR_REL_INCLUDE, "<<include>>")

# B. Quản trị: UC20 (Báo cáo PnL) --<<extend>>--> UC21 (Cockpit)
source_20 = admin_coords[9]
target_21 = admin_coords[10]
draw_straight_dashed_arrow(draw, source_20[0] - 140, source_20[5], target_21[0] - 140, target_21[3], COLOR_REL_EXTEND, "<<extend>>")

# C. Trung tâm: Quên mật khẩu --<<extend>>--> Đăng nhập hệ thống
draw_straight_dashed_arrow(draw, CENTER_X, FORGOT_Y - FORGOT_H/2, CENTER_X, AUTH_Y + AUTH_H/2, COLOR_REL_EXTEND, "<<extend>>")

# D. Khách hàng: UC01 (Đăng ký mới) --<<extend>>--> Đăng nhập hệ thống
target_01 = cust_coords[0]
draw_straight_dashed_arrow(draw, target_01[4], target_01[1], CENTER_X - AUTH_W/2, AUTH_Y + 20, COLOR_REL_EXTEND, "<<extend>>")

# E. Khách hàng: UC05 (Đặt hàng online) --<<include>>--> Đăng nhập hệ thống
target_05 = cust_coords[4]
draw_corridor_arrow(draw, (target_05[4], target_05[1]), 1260, (CENTER_X - AUTH_W/2 + 25, AUTH_Y + AUTH_H/2), COLOR_REL_INCLUDE, "<<include>>")

# F. Khách hàng: UC06 (Căng cước lbs) --<<include>>--> Đăng nhập hệ thống
target_06 = cust_coords[5]
draw_corridor_arrow(draw, (target_06[4], target_06[1]), 1290, (CENTER_X - AUTH_W/2 + 45, AUTH_Y + AUTH_H/2), COLOR_REL_INCLUDE, "<<include>>")

# G. Khách hàng: UC09 (Hồ sơ cá nhân & Ví công nợ) --<<include>>--> Đăng nhập hệ thống
target_09 = cust_coords[8]
draw_corridor_arrow(draw, (target_09[4], target_09[1]), 1320, (CENTER_X - AUTH_W/2 + 65, AUTH_Y + AUTH_H/2), COLOR_REL_INCLUDE, "<<include>>")

# H. Khách hàng: UC07 (Gửi khiếu nại BH) --<<extend>>--> UC03 (Tra cứu bảo hành Laser)
target_07 = cust_coords[6]
target_03 = cust_coords[2]
draw_corridor_arrow(draw, (target_07[2], target_07[1]), 440, (target_03[2], target_03[1]), COLOR_REL_EXTEND, "<<extend>>")

# I. Khách hàng: UC08 (Theo dõi đơn hàng & DOCX) --<<extend>>--> UC05 (Đặt hàng online)
target_08 = cust_coords[7]
draw_corridor_arrow(draw, (target_08[2], target_08[1]), 460, (target_05[2], target_05[1]), COLOR_REL_EXTEND, "<<extend>>")

# J. Khách hàng: UC10 (AI Copilot & Yêu thích) --<<extend>>--> UC02 (Tìm kiếm sản phẩm)
target_10 = cust_coords[9]
target_02 = cust_coords[1]
draw_corridor_arrow(draw, (target_10[2], target_10[1]), 420, (target_02[2], target_02[1]), COLOR_REL_EXTEND, "<<extend>>")

# ==============================================================
# 7. VẼ CÁC ACTORS
# ==============================================================
def draw_actor(draw, x, y, name, subname=""):
    r = 34
    draw.ellipse([x - r, y - r, x + r, y + r], outline=COLOR_ACTOR, width=3)
    bt = y + r
    bb = bt + 70
    draw.line([x, bt, x, bb], fill=COLOR_ACTOR, width=3)
    ay = bt + 25
    draw.line([x - 50, ay + 20, x, ay], fill=COLOR_ACTOR, width=3)
    draw.line([x, ay, x + 50, ay + 20], fill=COLOR_ACTOR, width=3)
    draw.line([x, bb, x - 40, bb + 65], fill=COLOR_ACTOR, width=3)
    draw.line([x, bb, x + 40, bb + 65], fill=COLOR_ACTOR, width=3)
    
    bn = draw.textbbox((0, 0), name, font=font_actor_name)
    wn = bn[2] - bn[0]
    draw.text((x - wn / 2, bb + 75), name, fill=COLOR_ACTOR, font=font_actor_name)
    if subname:
        bs = draw.textbbox((0, 0), subname, font=font_actor_sub)
        ws = bs[2] - bs[0]
        draw.text((x - ws / 2, bb + 108), subname, fill="#475569", font=font_actor_sub)
    return (x, ay)

GUEST_X = 185
GUEST_Y = 580
GUEST_PT = draw_actor(draw, GUEST_X, GUEST_Y, "Khách vãng lai", "(Guest)")

CUST_X = 185
CUST_Y = 1320
CUST_PT = draw_actor(draw, CUST_X, CUST_Y, "Khách hàng", "(Customer)")

ADMIN_X = 2620
ADMIN_Y = 460
ADMIN_PT = draw_actor(draw, ADMIN_X, ADMIN_Y, "Quản trị viên", "(Admin)")

# Quan hệ kế thừa Customer --|> Guest (mũi tên tam giác rỗng)
draw.line([CUST_X, 1270, GUEST_X, 755], fill=COLOR_ACTOR, width=3)
draw.polygon([(GUEST_X, 735), (GUEST_X - 14, 765), (GUEST_X + 14, 765)], fill="#FFFFFF", outline=COLOR_ACTOR)

# ==============================================================
# 8. NỐI ĐƯỜNG NÉT THẲNG TỪ ACTORS TỚI USE CASES (TUYỆT ĐỐI KHÔNG ĐI QUA UC11)
# ==============================================================

# A. Guest nối các chức năng công khai (UC01..UC04)
for i in range(0, 4):
    target = cust_coords[i]
    draw.line([GUEST_PT[0] + 55, GUEST_PT[1], target[2], target[1]], fill=COLOR_LINE, width=2)

# B. GUEST NỐI THẲNG SANG ĐĂNG NHẬP Ở GIỮA
draw.line([GUEST_PT[0] + 55, GUEST_PT[1] - 40, CENTER_X - AUTH_W/2, AUTH_Y - 15], fill=COLOR_LINE, width=2)

# C. Customer nối các chức năng thành viên (UC05..UC10)
for i in range(4, 10):
    target = cust_coords[i]
    draw.line([CUST_PT[0] + 55, CUST_PT[1], target[2], target[1]], fill=COLOR_LINE, width=2)

# D. Admin nối toàn bộ 11 chức năng quản trị bên phải (từ Y = 550 đến Y = 1700)
for i in range(0, 11):
    target = admin_coords[i]
    draw.line([ADMIN_PT[0] - 55, ADMIN_PT[1], target[4], target[1]], fill=COLOR_LINE, width=2)

# E. ADMIN NỐI MỘT ĐƯỜNG THẲNG TẮP VÀO ĐĂNG NHẬP Ở GIỮA (CÁCH MÉP TRÊN UC11 TẬN 87PX)
draw.line([ADMIN_PT[0] - 55, ADMIN_PT[1] - 25, CENTER_X + AUTH_W/2, AUTH_Y], fill=COLOR_LINE, width=2)

# Lưu ảnh chính thức ghi đè
OUT_FILE = "d:/website badminton/docs/so_do_usecase_render.png"
img.save(OUT_FILE, "PNG", dpi=(300, 300))
print(f"Đã lưu thành công {OUT_FILE}!")
