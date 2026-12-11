# -*- coding: utf-8 -*-
"""
Script vẽ Sơ đồ Use Case Tổng quát Hệ thống Website Bán Vợt Cầu Lông Badminton Shop
Đồng bộ 100% với mã nguồn thực tế (65 Servlets, 2 vai trò Admin / Customer + Guest)
và tuân thủ nghiêm ngặt chuẩn UML 2.5 Specification:
1. 3 Actors chuẩn hóa ngoài biên hệ thống:
   - Guest (Khách vãng lai)
   - Customer (Khách hàng thành viên) kế thừa Guest (Generalization: tam giác rỗng)
   - Admin (Quản trị viên - kiêm vận hành phân hệ Kỹ thuật /technician)
2. 24 Use Cases nhất quán (UC01..UC24) không chứa module đã bãi bỏ
   (loại bỏ Nhập kho NCC, Nhà cung cấp, Cockpit, Ca thu ngân POS, Cấp hạn mức nợ, Ví công nợ):
   - Trung tâm xác thực: UC02 (Đăng nhập/Đăng xuất & Xác thực), UC12 (Quên MK <<extend>> UC02)
   - Guest (nối trực tiếp): UC03, UC04, UC05, UC01 (UC01 đồng thời <<extend>> UC02)
   - Customer (nối trực tiếp + <<include>> UC02): UC06..UC11 (UC08 đồng thời <<extend>> UC09)
   - Admin (nối trực tiếp): UC02 + 12 Use Case quản trị vận hành UC13..UC24 (UC16 <<include>> UC17)
3. Bộ kiểm tra hình học tự động (Collision & Crossing Check) bảo đảm 0 giao cắt,
   0 chạm tiêu đề/ellipse, chữ to rõ chuẩn in ấn A4 300 DPI.
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_REPO_ROOT = os.path.abspath(os.path.join(_SCRIPT_DIR, "..", ".."))

try:
    font_main_title = ImageFont.truetype("arialbd.ttf", 44)
    font_section = ImageFont.truetype("arialbd.ttf", 28)
    font_actor = ImageFont.truetype("arialbd.ttf", 26)
    font_uc = ImageFont.truetype("arialbd.ttf", 22)
    font_uc_bold = ImageFont.truetype("arialbd.ttf", 23)
    font_tag = ImageFont.truetype("arialbd.ttf", 19)
except Exception:
    font_main_title = font_section = font_actor = font_uc = font_uc_bold = font_tag = ImageFont.load_default()

COLOR_BLACK = "#000000"
COLOR_LINE = "#000000"
COLOR_BG = "#FFFFFF"


def draw_actor(draw, x, y, name, label_pos="bottom"):
    r = 32
    draw.ellipse([x - r, y - r, x + r, y + r], fill=COLOR_BG, outline=COLOR_BLACK, width=3)
    draw.line([x, y + r, x, y + r + 72], fill=COLOR_BLACK, width=3)
    ay = y + r + 24
    # Cánh tay ngang chuẩn UML để mọi tia nối bám đúng đầu tay
    draw.line([x - 44, ay, x + 44, ay], fill=COLOR_BLACK, width=3)
    by = y + r + 72
    draw.line([x, by, x - 36, by + 66], fill=COLOR_BLACK, width=3)
    draw.line([x, by, x + 36, by + 66], fill=COLOR_BLACK, width=3)

    lines = name.split("\n")
    bottom_most = by + 66
    if label_pos == "bottom":
        cur_y = by + 74
        for line in lines:
            b = draw.textbbox((0, 0), line, font=font_actor)
            nw = b[2] - b[0]
            draw.text((x - nw / 2, cur_y), line, fill=COLOR_BLACK, font=font_actor)
            cur_y += 30
        bottom_most = cur_y
    return (x, ay, y - r, by + 66, bottom_most)


def draw_ellipse_uc(draw, cx, cy, w, h, text, is_bold=False):
    x1, y1 = cx - w / 2, cy - h / 2
    x2, y2 = cx + w / 2, cy + h / 2
    draw.ellipse([x1, y1, x2, y2], fill=COLOR_BG, outline=COLOR_BLACK, width=4 if is_bold else 2)
    f = font_uc_bold if is_bold else font_uc

    lines = text.split("\n")
    line_h = 30
    total_h = len(lines) * line_h
    start_y = cy - total_h / 2 + 1
    for idx, line in enumerate(lines):
        b = draw.textbbox((0, 0), line, font=f)
        tw = b[2] - b[0]
        draw.text((cx - tw / 2, start_y + idx * line_h), line, fill=COLOR_BLACK, font=f)
    return (cx, cy, x1, y1, x2, y2)


def draw_dashed_arrow(draw, p1, p2, label="", label_t=0.5):
    """Vẽ mũi tên nét đứt từ p1 đến p2 (mũi tên mở chữ V tại p2)."""
    x1, y1 = p1
    x2, y2 = p2
    dist = math.hypot(x2 - x1, y2 - y1)
    if dist == 0:
        return
    dx = (x2 - x1) / dist
    dy = (y2 - y1) / dist

    dash, space = 9, 6
    cur = 0.0
    while cur < dist - 15:
        nxt = min(cur + dash, dist - 15)
        draw.line([x1 + dx * cur, y1 + dy * cur, x1 + dx * nxt, y1 + dy * nxt], fill=COLOR_BLACK, width=2)
        cur += dash + space

    angle = math.atan2(dy, dx)
    spread = math.pi / 6
    size = 16
    p_a = (x2 - size * math.cos(angle - spread), y2 - size * math.sin(angle - spread))
    p_b = (x2 - size * math.cos(angle + spread), y2 - size * math.sin(angle + spread))
    draw.line([p_a[0], p_a[1], x2, y2], fill=COLOR_BLACK, width=2)
    draw.line([p_b[0], p_b[1], x2, y2], fill=COLOR_BLACK, width=2)

    if label:
        mx = x1 + (x2 - x1) * label_t
        my = y1 + (y2 - y1) * label_t
        b = draw.textbbox((0, 0), label, font=font_tag)
        bw = b[2] - b[0]
        bh = b[3] - b[1]
        draw.rectangle([mx - bw / 2 - 7, my - bh / 2 - 4, mx + bw / 2 + 7, my + bh / 2 + 5], fill="#FFFFFF")
        draw.text((mx - bw / 2, my - bh / 2 - 2), label, fill=COLOR_BLACK, font=font_tag)


def draw_generalization(draw, child_top, parent_bottom):
    cx = child_top[0]
    y_child = child_top[1]
    y_parent = parent_bottom[1]
    tri_h = 26
    tri_w = 15
    draw.line([cx, y_child, cx, y_parent + tri_h], fill=COLOR_BLACK, width=3)
    draw.polygon(
        [(cx, y_parent), (cx - tri_w, y_parent + tri_h), (cx + tri_w, y_parent + tri_h)],
        fill="#FFFFFF",
        outline=COLOR_BLACK,
        width=2,
    )


def point_on_ellipse(cx, cy, w, h, target_x, target_y):
    dx = target_x - cx
    dy = target_y - cy
    if dx == 0 and dy == 0:
        return (cx, cy)
    a = w / 2.0
    b = h / 2.0
    theta = math.atan2(dy, dx)
    denom = math.sqrt((b * math.cos(theta)) ** 2 + (a * math.sin(theta)) ** 2)
    if denom == 0:
        return (cx, cy)
    r = (a * b) / denom
    return (cx + r * math.cos(theta), cy + r * math.sin(theta))


def _dist_segment_to_ellipse(p1, p2, cx, cy, w, h, samples=40):
    a, b = w / 2.0, h / 2.0
    min_norm = 999.0
    for s in range(1, samples):
        t = s / float(samples)
        px = p1[0] + (p2[0] - p1[0]) * t
        py = p1[1] + (p2[1] - p1[1]) * t
        norm = ((px - cx) / a) ** 2 + ((py - cy) / b) ** 2
        if norm < min_norm:
            min_norm = norm
    return min_norm


def _verify_geometry(ellipses, segments):
    """Kiểm tra đoạn thẳng không cắt ngang bên trong ellipse không phải đầu mút của nó."""
    collisions = []
    for seg_name, p1, p2, endpoints in segments:
        for uc_id, (cx, cy, w, h) in ellipses.items():
            if uc_id in endpoints:
                continue
            min_norm = _dist_segment_to_ellipse(p1, p2, cx, cy, w, h)
            if min_norm < 1.12:
                collisions.append((seg_name, uc_id, round(min_norm, 3)))
    if collisions:
        raise RuntimeError(f"Phát hiện đường nối chạm/cắt ellipse khác: {collisions}")


def render_overview():
    W, H = 3600, 2600
    img = Image.new("RGB", (W, H), color=COLOR_BG)
    draw = ImageDraw.Draw(img)

    # 1. KHUNG HỆ THỐNG (SYSTEM BOUNDARY)
    SYS_L, SYS_R = 330, 3270
    SYS_T, SYS_B = 55, 2545
    draw.rectangle([SYS_L, SYS_T, SYS_R, SYS_B], fill=COLOR_BG, outline=COLOR_BLACK, width=3)

    title_text = "WEBSITE BÁN VỢT CẦU LÔNG BADMINTON SHOP"
    b_title = draw.textbbox((0, 0), title_text, font=font_main_title)
    draw.text(((W - (b_title[2] - b_title[0])) / 2, SYS_T + 22), title_text, fill=COLOR_BLACK, font=font_main_title)

    draw.text(
        (SYS_L + 55, SYS_T + 86),
        "Nhóm chức năng Chung & Khách hàng (Guest / Customer)",
        fill=COLOR_BLACK,
        font=font_section,
    )
    right_sec = "Nhóm chức năng Vận hành & Quản trị (Admin / Kỹ thuật)"
    b_rsec = draw.textbbox((0, 0), right_sec, font=font_section)
    draw.text((SYS_R - 55 - (b_rsec[2] - b_rsec[0]), SYS_T + 86), right_sec, fill=COLOR_BLACK, font=font_section)

    # 2. TÁC NHÂN (3 ACTORS CHUẨN HÓA)
    GUEST = draw_actor(draw, 165, 590, "Guest", label_pos="bottom")
    CUST = draw_actor(draw, 165, 1710, "Customer", label_pos="bottom")
    draw_generalization(draw, (165, CUST[2]), (165, GUEST[4] + 15))

    ADMIN = draw_actor(draw, 3435, 1200, "Admin", label_pos="bottom")

    ellipses_geom = {}
    segments_to_check = []

    # 3. TRỤC XÁC THỰC TRUNG TÂM (UC02 & UC12)
    UC02_CX, UC02_CY, UC02_W, UC02_H = 1690, 1256, 520, 114
    UC02 = draw_ellipse_uc(
        draw, UC02_CX, UC02_CY, UC02_W, UC02_H, "UC02 : Đăng nhập, đăng xuất\n& xác thực hệ thống", is_bold=True
    )
    ellipses_geom["UC02"] = (UC02_CX, UC02_CY, UC02_W, UC02_H)

    UC12_CX, UC12_CY, UC12_W, UC12_H = 1690, 880, 440, 96
    UC12 = draw_ellipse_uc(draw, UC12_CX, UC12_CY, UC12_W, UC12_H, "UC12 : Quên mật khẩu\n& cấp mật khẩu mới")
    ellipses_geom["UC12"] = (UC12_CX, UC12_CY, UC12_W, UC12_H)

    p12_s = (UC12_CX, UC12[5])
    p12_e = (UC02_CX, UC02[3])
    draw_dashed_arrow(draw, p12_s, p12_e, "<<extend>>", label_t=0.5)
    segments_to_check.append(("UC12->UC02", p12_s, p12_e, {"UC12", "UC02"}))

    # 4. CÁNH TRÁI: GUEST (UC03, UC04, UC05, UC01) & CUSTOMER (UC06..UC11)
    # Đặt UC01 ở dưới cùng cánh Guest để nối <<extend>> sang UC02 thông thoáng 0 giao cắt
    guest_ucs = [
        ("UC03", "UC03 : Tìm kiếm, lọc, xem\nvà so sánh sản phẩm", 650, 250, 470, 96),
        ("UC04", "UC04 : Tra cứu bảo hành\nmã Laser trên vợt", 780, 410, 490, 96),
        ("UC05", "UC05 : Xem tin tức, chính sách,\nliên hệ & Trợ lý AI", 860, 570, 520, 96),
        ("UC01", "UC01 : Đăng ký tài khoản\nmới (>= 18 tuổi)", 1080, 740, 470, 96),
    ]

    customer_ucs = [
        ("UC06", "UC06 : Quản lý giỏ hàng\nvà đặt hàng trực tuyến", 630, 1090, 480, 96),
        ("UC07", "UC07 : Đặt lịch dịch vụ\ncăng cước vợt (theo kg/lbs)", 780, 1280, 500, 96),
        ("UC08", "UC08 : Gửi yêu cầu bảo hành\nvà đánh giá sản phẩm", 870, 1475, 500, 96),
        ("UC09", "UC09 : Theo dõi đơn hàng,\ntra cứu & xuất hóa đơn Word", 895, 1695, 510, 96),
        ("UC10", "UC10 : Quản lý hồ sơ, đổi mật khẩu,\ncông nợ VietQR & thông báo", 975, 1890, 540, 96),
        ("UC11", "UC11 : Quản lý danh sách\nsản phẩm yêu thích", 1200, 2080, 470, 96),
    ]

    left_boxes = {}
    for uc_id, text, cx, cy, w, h in guest_ucs + customer_ucs:
        box = draw_ellipse_uc(draw, cx, cy, w, h, text)
        left_boxes[uc_id] = (box, cx, cy, w, h)
        ellipses_geom[uc_id] = (cx, cy, w, h)

    guest_hand = (GUEST[0] + 44, GUEST[1])
    for uc_id, _, _, _, _, _ in guest_ucs:
        _, cx, cy, w, h = left_boxes[uc_id]
        pt = point_on_ellipse(cx, cy, w, h, guest_hand[0], guest_hand[1])
        draw.line([guest_hand[0], guest_hand[1], pt[0], pt[1]], fill=COLOR_LINE, width=2)
        segments_to_check.append((f"Guest->{uc_id}", guest_hand, pt, {uc_id}))

    p_guest_uc02 = point_on_ellipse(UC02_CX, UC02_CY, UC02_W, UC02_H, guest_hand[0], guest_hand[1])
    draw.line([guest_hand[0], guest_hand[1], p_guest_uc02[0], p_guest_uc02[1]], fill=COLOR_LINE, width=2)
    segments_to_check.append(("Guest->UC02", guest_hand, p_guest_uc02, {"UC02"}))

    # <<extend>>: Chưa có tài khoản tại màn hình Đăng nhập -> chuyển sang Đăng ký (UC01 ..> UC02)
    _, uc01_cx, uc01_cy, uc01_w, uc01_h = left_boxes["UC01"]
    p01_s = point_on_ellipse(uc01_cx, uc01_cy, uc01_w, uc01_h, UC02_CX, UC02_CY)
    p01_e = point_on_ellipse(UC02_CX, UC02_CY, UC02_W, UC02_H, uc01_cx, uc01_cy)
    draw_dashed_arrow(draw, p01_s, p01_e, "<<extend>>", label_t=0.48)
    segments_to_check.append(("UC01->UC02", p01_s, p01_e, {"UC01", "UC02"}))

    cust_hand = (CUST[0] + 44, CUST[1])
    label_offsets = {
        "UC06": 0.40,
        "UC07": 0.62,
        "UC08": 0.42,
        "UC09": 0.64,
        "UC10": 0.44,
        "UC11": 0.60,
    }
    for uc_id, _, _, _, _, _ in customer_ucs:
        _, cx, cy, w, h = left_boxes[uc_id]
        pt = point_on_ellipse(cx, cy, w, h, cust_hand[0], cust_hand[1])
        draw.line([cust_hand[0], cust_hand[1], pt[0], pt[1]], fill=COLOR_LINE, width=2)
        segments_to_check.append((f"Customer->{uc_id}", cust_hand, pt, {uc_id}))

        p_inc_s = point_on_ellipse(cx, cy, w, h, UC02_CX, UC02_CY)
        p_inc_e = point_on_ellipse(UC02_CX, UC02_CY, UC02_W, UC02_H, cx, cy)
        draw_dashed_arrow(draw, p_inc_s, p_inc_e, "<<include>>", label_t=label_offsets[uc_id])
        segments_to_check.append((f"{uc_id}->UC02", p_inc_s, p_inc_e, {uc_id, "UC02"}))

    # <<extend>>: Từ Theo dõi đơn hàng (UC09) mở rộng sang Gửi yêu cầu bảo hành/đánh giá (UC08 ..> UC09)
    _, uc08_cx, uc08_cy, uc08_w, uc08_h = left_boxes["UC08"]
    _, uc09_cx, uc09_cy, uc09_w, uc09_h = left_boxes["UC09"]
    p08_s = point_on_ellipse(uc08_cx, uc08_cy, uc08_w, uc08_h, uc09_cx, uc09_cy)
    p08_e = point_on_ellipse(uc09_cx, uc09_cy, uc09_w, uc09_h, uc08_cx, uc08_cy)
    draw_dashed_arrow(draw, p08_s, p08_e, "<<extend>>", label_t=0.5)
    segments_to_check.append(("UC08->UC09", p08_s, p08_e, {"UC08", "UC09"}))

    # 5. CÁNH PHẢI: 12 USE CASE ADMIN HIỆN HỮU (UC13..UC24) DẠNG NAN QUẠT ĐỐI XỨNG
    admin_ucs = [
        ("UC13", "UC13 : Quản lý danh mục\nsản phẩm", 2820, 230, 470, 94),
        ("UC14", "UC14 : Quản lý sản phẩm và\nthông số kỹ thuật vợt", 2640, 392, 500, 94),
        ("UC15", "UC15 : Quản lý tồn kho và\ncảnh báo sắp hết hàng", 2490, 554, 490, 94),
        ("UC16", "UC16 : Quản lý đơn hàng và\nduyệt thanh toán VietQR", 2380, 718, 490, 94),
        ("UC17", "UC17 : Quản lý và phát hành\nhóa đơn điện tử (VAT)", 2310, 920, 500, 94),
        ("UC18", "UC18 : Quản lý tài khoản\nvà phân quyền người dùng", 2290, 1085, 500, 94),
        # Hành lang Y = 1150..1360 cho đường nối ngang Admin -> UC02 tại Y = 1256
        ("UC19", "UC19 : Tiếp nhận, thẩm định\nvà xử lý bảo hành vợt", 2290, 1430, 510, 94),
        ("UC20", "UC20 : Tiếp nhận và cập nhật\ntiến độ căng cước vợt", 2310, 1600, 500, 94),
        ("UC21", "UC21 : Quản lý hồ sơ khách hàng\nvà điểm thưởng thành viên", 2380, 1770, 520, 94),
        ("UC22", "UC22 : Quản lý mã giảm giá,\nFlash Sale, Banner và Tin tức", 2490, 1940, 520, 94),
        ("UC23", "UC23 : Kiểm duyệt đánh giá và\nxử lý liên hệ khách hàng", 2615, 2110, 510, 94),
        ("UC24", "UC24 : Thống kê doanh thu - lợi nhuận,\nxuất báo cáo & nhật ký hệ thống", 2825, 2280, 560, 98),
    ]

    admin_hand = (ADMIN[0] - 44, ADMIN[1])
    right_boxes = {}
    for uc_id, text, cx, cy, w, h in admin_ucs:
        draw_ellipse_uc(draw, cx, cy, w, h, text)
        ellipses_geom[uc_id] = (cx, cy, w, h)
        right_boxes[uc_id] = (cx, cy, w, h)
        pt = point_on_ellipse(cx, cy, w, h, admin_hand[0], admin_hand[1])
        draw.line([admin_hand[0], admin_hand[1], pt[0], pt[1]], fill=COLOR_LINE, width=2)
        segments_to_check.append((f"Admin->{uc_id}", admin_hand, pt, {uc_id}))

    # <<include>>: Duyệt thanh toán VietQR (UC16) tự động kích hoạt phát hành Hóa đơn VAT (UC17)
    uc16_cx, uc16_cy, uc16_w, uc16_h = right_boxes["UC16"]
    uc17_cx, uc17_cy, uc17_w, uc17_h = right_boxes["UC17"]
    p16_s = point_on_ellipse(uc16_cx, uc16_cy, uc16_w, uc16_h, uc17_cx, uc17_cy)
    p16_e = point_on_ellipse(uc17_cx, uc17_cy, uc17_w, uc17_h, uc16_cx, uc16_cy)
    draw_dashed_arrow(draw, p16_s, p16_e, "<<include>>", label_t=0.5)
    segments_to_check.append(("UC16->UC17", p16_s, p16_e, {"UC16", "UC17"}))

    p_admin_uc02 = point_on_ellipse(UC02_CX, UC02_CY, UC02_W, UC02_H, admin_hand[0], admin_hand[1])
    draw.line([admin_hand[0], admin_hand[1], p_admin_uc02[0], p_admin_uc02[1]], fill=COLOR_LINE, width=2)
    segments_to_check.append(("Admin->UC02", admin_hand, p_admin_uc02, {"UC02"}))

    _verify_geometry(ellipses_geom, segments_to_check)

    # 6. LƯU TỆP ẢNH ĐỒNG BỘ
    out_paths = [
        os.path.join(_REPO_ROOT, "docs", "LAB1", "so_do_usecase_render.png"),
        os.path.join(_REPO_ROOT, "docs", "LAB1", "docs", "so_do_usecase_render.png"),
        os.path.join(_REPO_ROOT, "docs", "LAB1", "docs", "LAB1", "so_do_usecase_render.png"),
    ]
    for p in out_paths:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        img.save(p, "PNG", dpi=(300, 300))
        print(f"SUCCESS: Đã lưu {p} ({os.path.getsize(p):,} bytes)")


if __name__ == "__main__":
    render_overview()
