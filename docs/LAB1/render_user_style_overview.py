# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import math

# Kích thước siêu nét chuẩn in ấn đồ án 300 DPI (3200 x 2150 px)
WIDTH = 3200
HEIGHT = 2150

img = Image.new('RGB', (WIDTH, HEIGHT), color='#FFFFFF')
draw = ImageDraw.Draw(img)

# Load font Windows
try:
    font_main_title = ImageFont.truetype("arialbd.ttf", 36)
    font_section = ImageFont.truetype("arialbd.ttf", 25)
    font_actor = ImageFont.truetype("arialbd.ttf", 24)
    font_uc = ImageFont.truetype("arial.ttf", 18)
    font_uc_bold = ImageFont.truetype("arialbd.ttf", 19)
    font_tag = ImageFont.truetype("ariali.ttf", 16)
except:
    font_main_title = font_section = font_actor = font_uc = font_uc_bold = font_tag = ImageFont.load_default()

# Toàn bộ đường nét màu đen theo chuẩn đồ án của user
COLOR_BLACK = "#000000"
COLOR_LINE = "#000000"
COLOR_BG = "#FFFFFF"

# 1. KHUNG HỆ THỐNG CHÍNH (SYSTEM BOUNDARY)
SYS_L = 240
SYS_R = 2960
SYS_T = 60
SYS_B = 2080

draw.rectangle([SYS_L, SYS_T, SYS_R, SYS_B], fill=COLOR_BG, outline=COLOR_BLACK, width=3)

# Tiêu đề hệ thống trên cùng
title_text = "WEBSITE BÁN VỢT CẦU LÔNG BADMINTON SHOP"
b_title = draw.textbbox((0, 0), title_text, font=font_main_title)
tw = b_title[2] - b_title[0]
draw.text(((WIDTH - tw) / 2, SYS_T + 22), title_text, fill=COLOR_BLACK, font=font_main_title)

# Tiêu đề 2 phân khu chức năng
draw.text((SYS_L + 100, SYS_T + 80), "Nhóm chức năng chung và khách hàng", fill=COLOR_BLACK, font=font_section)
draw.text((SYS_R - 980, SYS_T + 80), "Nhóm Chức năng vận hành và Quản trị viên (Admin Dashboard)", fill=COLOR_BLACK, font=font_section)

# ==============================================================
# HÀM HỖ TRỢ VẼ ACTOR, USE CASE VÀ MŨI TÊN CHUẨN ĐEN TRẮNG
# ==============================================================
def draw_actor(draw, x, y, name):
    r = 30
    # Đầu tròn
    draw.ellipse([x - r, y - r, x + r, y + r], fill=COLOR_BG, outline=COLOR_BLACK, width=2)
    # Thân
    draw.line([x, y + r, x, y + r + 70], fill=COLOR_BLACK, width=2)
    # Tay
    ay = y + r + 25
    draw.line([x - 45, ay + 20, x, ay], fill=COLOR_BLACK, width=2)
    draw.line([x, ay, x + 45, ay + 20], fill=COLOR_BLACK, width=2)
    # Chân
    by = y + r + 70
    draw.line([x, by, x - 35, by + 65], fill=COLOR_BLACK, width=2)
    draw.line([x, by, x + 35, by + 65], fill=COLOR_BLACK, width=2)
    # Tên
    b = draw.textbbox((0, 0), name, font=font_actor)
    nw = b[2] - b[0]
    draw.text((x - nw / 2, by + 75), name, fill=COLOR_BLACK, font=font_actor)
    return (x, ay, y - r, by + 65)

def draw_ellipse_uc(draw, cx, cy, w, h, text, is_bold=False):
    x1, y1 = cx - w/2, cy - h/2
    x2, y2 = cx + w/2, cy + h/2
    draw.ellipse([x1, y1, x2, y2], fill=COLOR_BG, outline=COLOR_BLACK, width=2)
    f = font_uc_bold if is_bold else font_uc
    
    lines = text.split("\n")
    line_h = 24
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
        
    # Mũi tên chữ V hở chuẩn UML
    angle = math.atan2(dy, dx)
    spread = math.pi / 6
    size = 14
    p_a = (x2 - size * math.cos(angle - spread), y2 - size * math.sin(angle - spread))
    p_b = (x2 - size * math.cos(angle + spread), y2 - size * math.sin(angle + spread))
    draw.line([p_a[0], p_a[1], x2, y2], fill=COLOR_BLACK, width=2)
    draw.line([p_b[0], p_b[1], x2, y2], fill=COLOR_BLACK, width=2)
    
    # Nhãn text
    if label:
        mx = (x1 + x2) / 2
        my = (y1 + y2) / 2
        b = draw.textbbox((0, 0), label, font=font_tag)
        bw = b[2] - b[0]
        bh = b[3] - b[1]
        draw.rectangle([mx - bw/2 - 5, my - bh/2 - 2, mx + bw/2 + 5, my + bh/2 + 2], fill="#FFFFFF")
        draw.text((mx - bw/2, my - bh/2 - 1), label, fill=COLOR_BLACK, font=font_tag)

# ==============================================================
# 2. VẼ 3 TÁC NHÂN (ACTORS)
# ==============================================================
GUEST_PT = draw_actor(draw, 100, 310, "Guest")
CUST_PT = draw_actor(draw, 100, 1260, "Customer")
ADMIN_PT = draw_actor(draw, 3100, 772, "Admin") # Tay tại y = 827

# Quan hệ kế thừa Customer --|> Guest (Mũi tên tam giác rỗng không có chữ Extends)
# Guest feet tại 310 + 30 + 70 + 65 = 475. Text "Guest" tại 485 - 515.
# Customer head top tại 1260 - 30 = 1230.
draw.line([100, 1230, 100, 555], fill=COLOR_BLACK, width=2)
draw.polygon([(100, 530), (100 - 12, 555), (100 + 12, 555)], fill="#FFFFFF", outline=COLOR_BLACK)

# ==============================================================
# 3. TRỤC TRUNG TÂM (CENTER AUTHENTICATION HUB)
# ==============================================================
# UC2: Đăng nhập xác thực hệ thống (Tâm cy = 827 để đường nối từ Admin thẳng tắp)
UC2 = draw_ellipse_uc(draw, 1420, 827, 460, 96, "UC2 : Đăng nhập xác thực\nhệ thống", is_bold=True)

# UC23: Quên mật khẩu
UC23 = draw_ellipse_uc(draw, 1420, 1260, 330, 80, "UC 23 : Quên mật khẩu")

# UC23 ..> UC2 : <<extend>> (Mũi tên nét đứt màu đen chĩa thẳng đứng lên UC2)
draw_dashed_arrow(draw, (UC23[0], UC23[3]), (UC2[0], UC2[5]), "<<extend>>")

# ==============================================================
# 4. DANH SÁCH USE CASE CỦA GUEST VÀ CUSTOMER (BÊN TRÁI)
# ==============================================================
UC1 = draw_ellipse_uc(draw, 760, 200, 340, 80, "UC1 : Đăng ký tài khoản\nmới")
UC3 = draw_ellipse_uc(draw, 740, 370, 360, 80, "UC3 : Tìm kiếm, lọc và\nxem sản phẩm")
UC4 = draw_ellipse_uc(draw, 950, 600, 370, 80, "UC 4 : Tra cứu bảo hành\nlaser nón vợt")
UC5 = draw_ellipse_uc(draw, 520, 720, 350, 80, "UC5 : Xem chính sách và\nHướng dẫn kỹ thuật")
UC6 = draw_ellipse_uc(draw, 680, 930, 350, 80, "UC6 : Quản lý giỏ hàng\nvà Đặt hàng online")
UC7 = draw_ellipse_uc(draw, 920, 1120, 350, 80, "UC07 : Đặt lịch dịch vụ\ncăng cước vợt")
UC8 = draw_ellipse_uc(draw, 800, 1315, 350, 80, "UC8 : Gửi yêu cầu bảo hành\nvà đánh giá")
UC9 = draw_ellipse_uc(draw, 740, 1500, 360, 80, "UC9 : Theo dõi đơn hàng\nvà xuất hóa đơn DOCX")
UC10 = draw_ellipse_uc(draw, 680, 1690, 350, 80, "UC 10 : Quản lý hồ sơ\ncá nhân và ví công nợ")
UC11 = draw_ellipse_uc(draw, 600, 1880, 360, 80, "UC 11 : Quản lý Yêu thích\nvà AI Copilot tư vấn")

# Đường nối từ Guest sang các chức năng
draw.line([GUEST_PT[0] + 45, GUEST_PT[1] - 40, UC1[2], UC1[1]], fill=COLOR_LINE, width=2)
draw.line([GUEST_PT[0] + 45, GUEST_PT[1], UC3[2], UC3[1]], fill=COLOR_LINE, width=2)
draw.line([GUEST_PT[0] + 45, GUEST_PT[1] + 15, UC4[2], UC4[1]], fill=COLOR_LINE, width=2)
draw.line([GUEST_PT[0] + 45, GUEST_PT[1] + 35, UC5[2], UC5[1]], fill=COLOR_LINE, width=2)

# Đường nối từ Customer sang các chức năng
draw.line([CUST_PT[0] + 45, CUST_PT[1] - 50, UC6[2], UC6[1]], fill=COLOR_LINE, width=2)
draw.line([CUST_PT[0] + 45, CUST_PT[1] - 25, UC7[2], UC7[1]], fill=COLOR_LINE, width=2)
draw.line([CUST_PT[0] + 45, CUST_PT[1], UC8[2], UC8[1]], fill=COLOR_LINE, width=2)
draw.line([CUST_PT[0] + 45, CUST_PT[1] + 25, UC9[2], UC9[1]], fill=COLOR_LINE, width=2)
draw.line([CUST_PT[0] + 45, CUST_PT[1] + 50, UC10[2], UC10[1]], fill=COLOR_LINE, width=2)
draw.line([CUST_PT[0] + 45, CUST_PT[1] + 75, UC11[2], UC11[1]], fill=COLOR_LINE, width=2)

# Mũi tên nét đứt <<extend>> và <<include>> từ phía khách hàng vào UC2
# UC1 ..> UC2 : <<extend>>
draw_dashed_arrow(draw, (UC1[4], UC1[1]), (UC2[2] + 40, UC2[3]), "<<extend>>")
# UC6 ..> UC2 : <<include>>
draw_dashed_arrow(draw, (UC6[4], UC6[1]), (UC2[2], UC2[1] + 15), "<<include>>")
# UC07 ..> UC2 : <<include>>
draw_dashed_arrow(draw, (UC7[4], UC7[1]), (UC2[2] + 40, UC2[5]), "<<include>>")

# ==============================================================
# 5. DANH SÁCH USE CASE CỦA ADMIN (BÊN PHẢI)
# ==============================================================
admin_ucs_data = [
    ("UC12 : Quản lý danh mục\nvà thương hiệu", 2300, 210, 400, 80),
    ("UC 13 : Quản lý sản phẩm\nvà thông số thực chiến", 2280, 360, 430, 80),
    ("UC 14 : Quản lý kho hàng và\nnhập kho nhà cung cấp", 2180, 520, 430, 80),
    ("UC 15 : Quản lý và cập\nnhật đơn hàng", 2080, 680, 400, 80),
    ("UC 16 : Quản lý người dùng\nvà phân quyền hệ thống", 2020, 980, 430, 80),
    ("UC17 : Thẩm định kỹ thuật và\nxử lý bảo hành Laser", 1960, 1150, 430, 80),
    ("UC 18 : Tiếp nhận và cập\nnhật tiến độ căng cước vợt", 2000, 1320, 430, 80),
    ("UC 19 : Quản lý khách hàng 360\nvà cấp hạn mức công nợ", 2060, 1490, 430, 80),
    ("UC 20 : Quản lý voucher và\nChương trình khuyến mãi", 2150, 1660, 430, 80),
    ("UC 21 : Quản lý Tài chính\n(Doanh thu, Lãi gộp)", 2250, 1830, 400, 80),
    ("UC 22 : Giám sát chỉ huy Cockpit\nvà nhật ký kiểm toán", 2360, 1990, 430, 80)
]

admin_boxes = []
for text, cx, cy, w, h in admin_ucs_data:
    box = draw_ellipse_uc(draw, cx, cy, w, h, text)
    admin_boxes.append(box)
    # Nối từ Admin sang Use Case
    draw.line([ADMIN_PT[0] - 45, ADMIN_PT[1], box[4], box[1]], fill=COLOR_LINE, width=2)

# UC14 ..> UC13 : <<include>> (Nét đứt màu đen từ kho hàng lên sản phẩm)
box14 = admin_boxes[2]
box13 = admin_boxes[1]
draw_dashed_arrow(draw, (box14[0] + 40, box14[3]), (box13[0] + 40, box13[5]), "<<include>>")

# ĐƯỜNG NỐI TỪ ADMIN SANG UC2 (ĐĂNG NHẬP XÁC THỰC HỆ THỐNG Ở TÂM)
# Đi thẳng tắp ngang hoàn toàn qua hành lang an toàn giữa UC15 và UC16
draw.line([ADMIN_PT[0] - 45, ADMIN_PT[1], UC2[4], UC2[1]], fill=COLOR_LINE, width=2)

# Lưu ảnh chính thức ghi đè
OUT_FILE = "d:/website badminton/docs/so_do_usecase_render.png"
img.save(OUT_FILE, "PNG", dpi=(300, 300))
print(f"Đã lưu thành công {OUT_FILE} chuẩn monochrome black lines!")
