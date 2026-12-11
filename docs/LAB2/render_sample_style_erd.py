# -*- coding: utf-8 -*-
"""
Script vẽ sơ đồ ERD Level 1 (Conceptual) & ERD Level 2 (Physical)
Hệ thống Website Bán Vợt Cầu Lông & Dịch vụ Kỹ thuật (Badminton Shop)
Cập nhật tinh chỉnh theo yêu cầu người dùng:
1. ERD Level 1:
   - Thu gọn chiều rộng bảng chú thích (Legend) xuống ~1470px (bằng ~1/3 - 1/2 trang).
   - Di chuyển Legend sang góc dưới bên phải (dưới Categories & Reviews).
   - Giữ nguyên toàn bộ 16 thực thể và các đường nối phía trên.
2. ERD Level 2:
   - Phóng to khung chú thích Legend ở góc dưới bên phải (rộng 1060px, cao 600px), chữ to rõ, dễ đọc.
   - Giãn cách đều đặn các khối bảng (đặc biệt cột trái 6 bảng và cụm phải), tạo độ thoáng tối đa.
   - Tuyến đường nối trực giao (orthogonal) vuông góc, tuyệt đối không đè cắt bất kỳ bảng nào.
   - Giữ nguyên 100% tiếng Việt chuẩn hóa theo database.sql.
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont

WINDIR = os.environ.get('WINDIR', 'C:\\Windows')
FONT_DIR = os.path.join(WINDIR, 'Fonts')

def get_font(name="arial.ttf", size=14):
    path = os.path.join(FONT_DIR, name)
    if os.path.exists(path):
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            pass
    return ImageFont.load_default()

font_title = get_font("arialbd.ttf", 36)
font_subtitle = get_font("arial.ttf", 22)
font_tbl_header = get_font("arialbd.ttf", 20)
font_col_pk = get_font("arialbd.ttf", 15)
font_col_fk = get_font("arialbd.ttf", 15)
font_col_name = get_font("arial.ttf", 16)
font_col_name_bold = get_font("arialbd.ttf", 16)
font_card = get_font("arialbd.ttf", 16)
font_legend_title = get_font("arialbd.ttf", 20)
font_legend_label = get_font("arialbd.ttf", 17)
font_legend = get_font("arial.ttf", 16)
font_legend_small = get_font("arial.ttf", 15)

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT_DIR, exist_ok=True)

def draw_grid(draw, width, height, step=30, color="#EAEAEA"):
    for x in range(0, width, step):
        draw.line([(x, 0), (x, height)], fill=color, width=1)
    for y in range(0, height, step):
        draw.line([(0, y), (width, y)], fill=color, width=1)

JUNCTION_TABLES = {
    "CHI_TIET_DON_HANG",
    "CHI_TIET_GIO_HANG",
    "HOA_DON_CHI_TIET",
    "CHI_TIET_PHIEU_NHAP",
    "SAN_PHAM_YEU_THICH",
    "DANH_GIA"
}

def draw_table_icon(draw, x, y, size=18):
    draw.rectangle([(x, y), (x + size, y + size)], outline="#555555", width=1)
    draw.line([(x, y + 5), (x + size, y + 5)], fill="#555555", width=1)
    draw.line([(x + 6, y + 5), (x + 6, y + size)], fill="#555555", width=1)

def draw_table(draw, tname, x, y, w, rows, pk_col_w=48, is_stub=False):
    row_h = 28
    header_h = 36
    total_h = header_h + len(rows) * row_h

    fill_bg = "#F8FAFC" if is_stub else "white"
    border_col = "#475569" if is_stub else "black"
    hdr_fill = "#E2E8F0" if is_stub else None

    draw.rectangle([(x, y), (x + w, y + total_h)], fill=fill_bg, outline=border_col, width=2)
    if hdr_fill:
        draw.rectangle([(x + 2, y + 2), (x + w - 2, y + header_h)], fill=hdr_fill)
    draw.line([(x, y + header_h), (x + w, y + header_h)], fill=border_col, width=2)
    draw_table_icon(draw, x + 8, y + 9, size=18)
    if is_stub:
        title_lbl = f"{tname} (Tham chiếu Phần 1)"
    else:
        title_lbl = tname
    draw.text((x + w // 2 + 8, y + header_h // 2), title_lbl, fill="#1E293B" if is_stub else "black", font=font_col_name_bold if is_stub else font_tbl_header, anchor="mm")
    draw.line([(x + pk_col_w, y + header_h), (x + pk_col_w, y + total_h)], fill=border_col, width=1)

    col_coords = {}
    for idx, (p_type, cname, dtype) in enumerate(rows):
        ry0 = y + header_h + idx * row_h
        ry_mid = ry0 + row_h // 2
        col_coords[cname] = (x, ry_mid, x + w)

        if idx > 0:
            draw.line([(x, ry0), (x + w, ry0)], fill="#CCCCCC", width=1)

        if p_type:
            font_p = font_col_pk if "PK" in p_type else font_col_fk
            color_p = "#880000" if "FK" in p_type else "black"
            draw.text((x + pk_col_w // 2, ry_mid), p_type, fill=color_p, font=font_p, anchor="mm")

        is_pk = "PK" in p_type
        font_c = font_col_name_bold if is_pk else font_col_name
        full_text = f"{cname} {dtype}"
        draw.text((x + pk_col_w + 10, ry_mid), full_text, fill="#334155" if is_stub else "black", font=font_c, anchor="lm")

    return {"name": tname, "x": x, "y": y, "w": w, "h": total_h, "cols": col_coords}


def draw_dashed_poly(draw, pts, dash=12, gap=8, color="#1E293B", width=2):
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        dx = x2 - x1
        dy = y2 - y1
        dist = (dx * dx + dy * dy) ** 0.5
        if dist == 0:
            continue
        ux, uy = dx / dist, dy / dist
        pos = 0.0
        while pos < dist:
            nxt = min(pos + dash, dist)
            draw.line([(x1 + ux * pos, y1 + uy * pos), (x1 + ux * nxt, y1 + uy * nxt)], fill=color, width=width)
            pos += dash + gap


def check_route_clear(pts, tbl_data, src_key, dst_key):
    for i, ((ax, ay), (bx, by)) in enumerate(zip(pts, pts[1:])):
        s_x1, s_x2 = min(ax, bx), max(ax, bx)
        s_y1, s_y2 = min(ay, by), max(ay, by)
        for tkey, box in tbl_data.items():
            rx1, ry1, rx2, ry2 = box["x"], box["y"], box["x"] + box["w"], box["y"] + box["h"]
            pad = 0 if (tkey in (src_key, dst_key) and i in (0, len(pts) - 2)) else 3
            if s_x1 < (rx2 + pad) and s_x2 > (rx1 - pad) and s_y1 < (ry2 + pad) and s_y2 > (ry1 - pad):
                raise AssertionError(
                    f"ERD edge collision: {src_key}->{dst_key} seg {i} ({ax},{ay})->({bx},{by}) overlaps {tkey} ({rx1},{ry1},{rx2},{ry2})"
                )


def draw_card_badge(draw, x, y, text, side="right"):
    off_x = 22 if side == "right" else -22
    bx = x + off_x
    by = y - 13
    pad_w = 5
    pad_h = 2
    bbox = draw.textbbox((bx, by), text, font=font_card, anchor="mm")
    rect = [bbox[0] - pad_w, bbox[1] - pad_h, bbox[2] + pad_w, bbox[3] + pad_h]
    col_text = "#B91C1C" if text == "1" else "#1D4ED8"
    draw.rectangle(rect, fill="#FFFFFF", outline=col_text, width=1)
    draw.text((bx, by), text, fill=col_text, font=font_card, anchor="mm")


def route_fk(draw, tbl_data, src_key, src_col, src_side, dst_key, dst_col, dst_side,
             waypoints, is_one_to_one=False, dashed=False):
    sx = tbl_data[src_key]["cols"][src_col][2 if src_side == "right" else 0]
    sy = tbl_data[src_key]["cols"][src_col][1]
    ex = tbl_data[dst_key]["cols"][dst_col][2 if dst_side == "right" else 0]
    ey = tbl_data[dst_key]["cols"][dst_col][1]
    pts = [(sx, sy)] + list(waypoints) + [(ex, ey)]
    check_route_clear(pts, tbl_data, src_key, dst_key)
    if dashed:
        draw_dashed_poly(draw, pts, dash=12, gap=8, color="#1E293B", width=2)
    else:
        draw.line(pts, fill="black", width=2)
    draw_pk_side(draw, sx, sy, direction=src_side)
    draw_card_badge(draw, sx, sy, "1", side=src_side)
    if is_one_to_one:
        draw_pk_side(draw, ex, ey, direction=dst_side)
        draw_card_badge(draw, ex, ey, "1", side=dst_side)
    else:
        draw_crows_foot(draw, ex, ey, direction=dst_side)
        draw_card_badge(draw, ex, ey, "N", side=dst_side)

def draw_crows_foot(draw, x_fk, y_fk, direction="left", size=14):
    if direction == "left":
        draw.line([(x_fk - size, y_fk - size//2), (x_fk, y_fk)], fill="black", width=2)
        draw.line([(x_fk - size, y_fk + size//2), (x_fk, y_fk)], fill="black", width=2)
        draw.line([(x_fk - size, y_fk), (x_fk, y_fk)], fill="black", width=2)
        draw.line([(x_fk - size - 4, y_fk - size//2), (x_fk - size - 4, y_fk + size//2)], fill="black", width=2)
    elif direction == "right":
        draw.line([(x_fk + size, y_fk - size//2), (x_fk, y_fk)], fill="black", width=2)
        draw.line([(x_fk + size, y_fk + size//2), (x_fk, y_fk)], fill="black", width=2)
        draw.line([(x_fk + size, y_fk), (x_fk, y_fk)], fill="black", width=2)
        draw.line([(x_fk + size + 4, y_fk - size//2), (x_fk + size + 4, y_fk + size//2)], fill="black", width=2)

def draw_pk_side(draw, x_pk, y_pk, direction="right", size=12):
    if direction == "right":
        draw.line([(x_pk + 5, y_pk - size//2), (x_pk + 5, y_pk + size//2)], fill="black", width=2)
        draw.line([(x_pk + 10, y_pk - size//2), (x_pk + 10, y_pk + size//2)], fill="black", width=2)
    elif direction == "left":
        draw.line([(x_pk - 5, y_pk - size//2), (x_pk - 5, y_pk + size//2)], fill="black", width=2)
        draw.line([(x_pk - 10, y_pk - size//2), (x_pk - 10, y_pk + size//2)], fill="black", width=2)

def get_sql_table_columns():
    import re
    sql_path = os.path.abspath(os.path.join(OUT_DIR, "..", "..", "Database", "database.sql"))
    with open(sql_path, encoding="utf-8") as f:
        sql = f.read()
    blocks = re.findall(r"CREATE\s+TABLE\s+([A-Za-z0-9_]+)\s*\((.*?)\n\s*\)\s*;?", sql, re.S | re.I)
    sql_cols_map = {}
    for tname, body in blocks:
        cols = []
        for ln in body.splitlines():
            s = ln.strip()
            if not s or s.startswith("--") or s.upper().startswith(("FOREIGN KEY", "CONSTRAINT", "PRIMARY KEY", "UNIQUE", "CHECK")):
                continue
            cols.append(re.split(r"\s+", s)[0].strip("[],"))
        sql_cols_map[tname] = cols
    return sql_cols_map


# ==============================================================================
# 1. HÀM RENDER SƠ ĐỒ ERD LEVEL 1 (ĐẦY ĐỦ 33 THỰC THỂ BADMINTONSHOPDB)
# ==============================================================================
def render_erd_level_1():
    W, H = 4600, 2725
    img = Image.new("RGB", (W, H), "white")
    draw = ImageDraw.Draw(img)

    draw_grid(draw, W, H, step=25, color="#F0F0F0")

    draw.text(
        (W // 2, 55),
        "SƠ ĐỒ THỰC THỂ QUAN HỆ MỨC KHÁI NIỆM - ERD LEVEL 1 (CONCEPTUAL MODEL - 33 THỰC THỂ)",
        fill="black",
        font=font_title,
        anchor="mm",
    )
    draw.text(
        (W // 2, 102),
        "HỆ THỐNG BADMINTON SHOP | QUAN HỆ BẢN THỂ (1-1, 1-N, N-N QUA BẢNG NỐI) | NÉT LIỀN: FK VẬT LÝ, NÉT ĐỨT: LIÊN KẾT LOGIC",
        fill="#333333",
        font=font_subtitle,
        anchor="mm",
    )

    xs = [200, 950, 1700, 2450, 3200, 3950]
    ys = [250, 675, 1100, 1525, 1950, 2375]
    bw, bh = 450, 104

    # Toàn bộ 33 thực thể khớp 100% Database/database.sql (6 cột x 5-6 hàng cân đối)
    entities = {
        # Cột 0: Thực thể cá nhân, giỏ hàng & nhật ký người dùng
        "NGUOI_DUNG_PROFILE": ("NGUOI_DUNG_PROFILE", "Hồ sơ người chơi cầu lông", xs[0], ys[0]),
        "GIO_HANG": ("GIO_HANG", "Giỏ hàng cá nhân (1-1)", xs[0], ys[1]),
        "CHI_TIET_GIO_HANG": ("CHI_TIET_GIO_HANG", "Chi tiết giỏ hàng [N-N]", xs[0], ys[2]),
        "THONG_BAO": ("THONG_BAO", "Thông báo hệ thống", xs[0], ys[3]),
        "PASSWORD_RESET_TOKEN": ("PASSWORD_RESET_TOKEN", "Token đặt lại mật khẩu", xs[0], ys[4]),
        "LOG_HE_THONG": ("LOG_HE_THONG", "Nhật ký hệ thống", xs[0], ys[5]),

        # Cột 1: Trung tâm NGUOI_DUNG & Vận hành / Admin Cockpit
        "NGUOI_DUNG": ("NGUOI_DUNG", "Người dùng & Phân quyền", xs[1], ys[0]),
        "TIN_TUC": ("TIN_TUC", "Tin tức cầu lông", xs[1], ys[1]),
        "CA_LAM_VIEC": ("CA_LAM_VIEC", "Ca làm việc thu ngân", xs[1], ys[2]),
        "ADMIN_REACT_PREFERENCES": ("ADMIN_REACT_PREFERENCES", "Tùy chọn Admin Cockpit", xs[1], ys[3]),
        "ADMIN_REACT_QUICK_ACTIONS": ("ADMIN_REACT_QUICK_ACTIONS", "Phím tắt Admin Cockpit", xs[1], ys[4]),
        "ADMIN_REACT_AUDIT_LOG": ("ADMIN_REACT_AUDIT_LOG", "Nhật ký Audit Admin", xs[1], ys[5]),

        # Cột 2: Thương mại điện tử, Thanh toán, Khuyến mãi & Hóa đơn GTGT
        "DON_HANG": ("DON_HANG", "Đơn đặt hàng", xs[2], ys[0]),
        "THANH_TOAN": ("THANH_TOAN", "Giao dịch thanh toán", xs[2], ys[1]),
        "MA_GIAM_GIA": ("MA_GIAM_GIA", "Mã giảm giá & FlashSale", xs[2], ys[2]),
        "HOA_DON": ("HOA_DON", "Hóa đơn điện tử GTGT", xs[2], ys[3]),
        "HOA_DON_CHI_TIET": ("HOA_DON_CHI_TIET", "Chi tiết hóa đơn [N-N]", xs[2], ys[4]),

        # Cột 3: Chi tiết đơn, Trung tâm SAN_PHAM & Nhập kho NCC
        "CHI_TIET_DON_HANG": ("CHI_TIET_DON_HANG", "Chi tiết đơn hàng [N-N]", xs[3], ys[0]),
        "SAN_PHAM": ("SAN_PHAM", "Sản phẩm vợt cầu lông", xs[3], ys[1]),
        "CHI_TIET_PHIEU_NHAP": ("CHI_TIET_PHIEU_NHAP", "Chi tiết phiếu nhập [N-N]", xs[3], ys[2]),
        "PHIEU_NHAP_KHO": ("PHIEU_NHAP_KHO", "Phiếu nhập kho NCC", xs[3], ys[3]),
        "NHA_CUNG_CAP": ("NHA_CUNG_CAP", "Nhà cung cấp", xs[3], ys[4]),

        # Cột 4: Danh mục, Hình ảnh, Dịch vụ kỹ thuật & Tương tác SP
        "BAO_HANH_SAN_PHAM": ("BAO_HANH_SAN_PHAM", "Bảo hành Laser FRS", xs[4], ys[0]),
        "DANH_MUC": ("DANH_MUC", "Danh mục thương hiệu", xs[4], ys[1]),
        "HINH_ANH_SAN_PHAM": ("HINH_ANH_SAN_PHAM", "Hình ảnh sản phẩm", xs[4], ys[2]),
        "DICH_VU_DAN_CUOC": ("DICH_VU_DAN_CUOC", "Dịch vụ đan cước vợt", xs[4], ys[3]),
        "DANH_GIA": ("DANH_GIA", "Đánh giá & Chấm sao", xs[4], ys[4]),
        "SAN_PHAM_YEU_THICH": ("SAN_PHAM_YEU_THICH", "Sản phẩm yêu thích [N-N]", xs[4], ys[5]),

        # Cột 5: Hệ thống / CMS Độc lập & Chăm sóc khách hàng
        "BANNER": ("BANNER", "Banner quảng cáo", xs[5], ys[0]),
        "SYSTEM_CONFIG": ("SYSTEM_CONFIG", "Cấu hình hệ thống", xs[5], ys[1]),
        "ADMIN_REACT_DASHBOARD_WIDGET": ("ADMIN_REACT_DASHBOARD_WIDGET", "Widget Dashboard Cockpit", xs[5], ys[2]),
        "LIEN_HE": ("LIEN_HE", "Phiếu liên hệ CSKH", xs[5], ys[4]),
        "TIN_NHAN_ADMIN": ("TIN_NHAN_ADMIN", "Tin nhắn Admin - Khách", xs[5], ys[5]),
    }

    sql_tables = set(get_sql_table_columns().keys())
    assert set(entities.keys()) == sql_tables, (
        f"Level 1 entity parity mismatch! extra={set(entities) - sql_tables}, missing={sql_tables - set(entities)}"
    )

    # Khung nhóm nhẹ cho 3 thực thể cấu hình/CMS độc lập (không có FK cứng)
    draw_dashed_poly(
        draw,
        [(xs[5] - 35, ys[0] - 40), (xs[5] + bw + 35, ys[0] - 40), (xs[5] + bw + 35, ys[2] + bh + 35), (xs[5] - 35, ys[2] + bh + 35), (xs[5] - 35, ys[0] - 40)],
        dash=10,
        gap=8,
        color="#64748B",
        width=2,
    )
    draw.text(
        (xs[5] + bw // 2, ys[0] - 20),
        "Thực thể CMS & Cấu hình độc lập (No FK)",
        fill="#334155",
        font=font_legend_small,
        anchor="mm",
    )

    boxes = {}
    for key, (sql_name, vn_label, bx, by) in entities.items():
        draw.rectangle([(bx, by), (bx + bw, by + bh)], fill="white", outline="#003366", width=2)
        draw.rectangle([(bx + 2, by + 2), (bx + bw - 2, by + 34)], fill="#F0F4F8")
        draw.line([(bx, by + 34), (bx + bw, by + 34)], fill="#003366", width=1)

        hdr_font = font_col_fk if len(sql_name) >= 24 else font_col_name_bold
        draw.text((bx + bw // 2, by + 18), sql_name, fill="#003366", font=hdr_font, anchor="mm")
        draw.text((bx + bw // 2, by + 69), vn_label, fill="#1E293B", font=font_tbl_header, anchor="mm")
        boxes[key] = {"x": bx, "y": by, "w": bw, "h": bh}

    placed_badges = []
    drawn_routes = []

    def check_badges_against_routes():
        for b_idx, (rx1, ry1, rx2, ry2, blabel, own_route_idx) in enumerate(placed_badges):
            for r_idx, (pts, r_label) in enumerate(drawn_routes):
                if r_idx == own_route_idx:
                    continue
                for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                    sx1, sx2 = min(ax, bx), max(ax, bx)
                    sy1, sy2 = min(ay, by), max(ay, by)
                    if sx1 < (rx2 + 4) and sx2 > (rx1 - 4) and sy1 < (ry2 + 4) and sy2 > (ry1 - 4):
                        raise AssertionError(
                            f"Level 1 foreign wire collision: route '{r_label}' ({ax},{ay})->({bx},{by}) cuts badge '{blabel}' ({rx1},{ry1},{rx2},{ry2})"
                        )

    def draw_rel_badge(cx, cy, rel_type, label, pts, r_idx, b_w=136, b_h=46):
        rx1, ry1, rx2, ry2 = cx - b_w // 2, cy - b_h // 2, cx + b_w // 2, cy + b_h // 2
        for tkey, b in boxes.items():
            if rx1 < b["x"] + b["w"] and rx2 > b["x"] and ry1 < b["y"] + b["h"] and ry2 > b["y"]:
                raise AssertionError(f"Level 1 badge ({rel_type} {label}) at ({cx},{cy}) overlaps box {tkey}")
        for px1, py1, px2, py2, plabel, _ in placed_badges:
            if rx1 < px2 and rx2 > px1 and ry1 < py2 and ry2 > py1:
                raise AssertionError(f"Level 1 badge ({rel_type} {label}) overlaps previous badge ({plabel})")
        on_own_wire = any(
            min(ax, bx) <= cx <= max(ax, bx) and min(ay, by) <= cy <= max(ay, by)
            for (ax, ay), (bx, by) in zip(pts, pts[1:])
        )
        assert on_own_wire, f"Level 1 badge ({rel_type} {label}) at ({cx},{cy}) is NOT on its own wire {pts}"
        placed_badges.append((rx1, ry1, rx2, ry2, f"{rel_type} {label}", r_idx))
        draw.rectangle([(rx1, ry1), (rx2, ry2)], fill="#FFFFFF", outline="#003366", width=2)
        draw.text((cx, cy - 10), rel_type, fill="#990000", font=font_col_pk, anchor="mm")
        draw.text((cx, cy + 12), label, fill="#003366", font=font_legend_small, anchor="mm")

    def port(key, side, frac=0.5):
        b = boxes[key]
        if side == "left":
            return (b["x"], round(b["y"] + b["h"] * frac))
        if side == "right":
            return (b["x"] + b["w"], round(b["y"] + b["h"] * frac))
        if side == "top":
            return (round(b["x"] + b["w"] * frac), b["y"])
        return (round(b["x"] + b["w"] * frac), b["y"] + b["h"])

    pending_badges = []

    def emit_route(src, dst, pts, rel_type, label, badge_xy, dashed=False, badge_w=136):
        check_route_clear(pts, boxes, src, dst)
        r_idx = len(drawn_routes)
        drawn_routes.append((pts, f"{src}->{dst}"))
        if dashed:
            draw_dashed_poly(draw, pts, dash=12, gap=8, color="#1E293B", width=2)
        else:
            draw.line(pts, fill="#111111", width=2)
        pending_badges.append((badge_xy[0], badge_xy[1], rel_type, label, pts, r_idx, badge_w))

    def connect(src, src_side, src_frac, dst, dst_side, dst_frac, via_pts, rel_type, label, badge_xy, dashed=False, badge_w=136):
        pts = [port(src, src_side, src_frac)] + list(via_pts) + [port(dst, dst_side, dst_frac)]
        emit_route(src, dst, pts, rel_type, label, badge_xy, dashed=dashed, badge_w=badge_w)

    # Trục trung tâm NGUOI_DUNG (x=800 tại Ch 0->1 cấp nhánh sang Cột 0 và Cột 1)
    u_trunk_x = 800
    connect("NGUOI_DUNG", "left", 0.5, "NGUOI_DUNG_PROFILE", "right", 0.5, [], "1 - 1", "hồ sơ", (800, 302))
    connect("GIO_HANG", "bottom", 0.5, "CHI_TIET_GIO_HANG", "top", 0.5, [], "1 - N", "chứa SP", (xs[0] + bw // 2, 938))

    # Nhánh từ NGUOI_DUNG xuống trục x=800 (nhánh Cột 0 vào tại frac=0.32, Cột 1 vào tại frac=0.68 để nhãn sole thông thoáng)
    u_bot_in = port("NGUOI_DUNG", "bottom", 0.18)
    for target, side, frac, rel_t, lbl, bx_x, is_d in [
        ("GIO_HANG", "right", 0.32, "1 - 1", "sở hữu", 722, False),
        ("THONG_BAO", "right", 0.32, "1 - N", "nhận TB", 722, False),
        ("PASSWORD_RESET_TOKEN", "right", 0.32, "1 - N", "cấp token", 722, False),
        ("LOG_HE_THONG", "right", 0.32, "1 - N", "ghi log", 722, False),
        ("TIN_TUC", "left", 0.68, "1 - N", "viết bài", 878, False),
        ("CA_LAM_VIEC", "left", 0.68, "1 - N", "mở ca", 878, True),
        ("ADMIN_REACT_PREFERENCES", "left", 0.68, "1 - N", "cài UI", 878, False),
        ("ADMIN_REACT_QUICK_ACTIONS", "left", 0.68, "1 - N", "phím tắt", 878, False),
        ("ADMIN_REACT_AUDIT_LOG", "left", 0.68, "1 - N", "audit", 878, False),
    ]:
        tp = port(target, side, frac)
        pts = [u_bot_in, (u_bot_in[0], 460), (u_trunk_x, 460), (u_trunk_x, tp[1]), tp]
        emit_route("NGUOI_DUNG", target, pts, rel_t, lbl, (bx_x, tp[1]), dashed=is_d, badge_w=114)

    # Nhánh trực tiếp cụm Đơn hàng - Thanh toán - Hóa đơn - Voucher
    connect("NGUOI_DUNG", "right", 0.5, "DON_HANG", "left", 0.5, [], "1 - N", "đặt mua", (1550, 302))
    connect("DON_HANG", "bottom", 0.5, "THANH_TOAN", "top", 0.5, [], "1 - 1", "thanh toán", (xs[2] + bw // 2, 514))
    connect("DON_HANG", "right", 0.5, "CHI_TIET_DON_HANG", "left", 0.5, [], "1 - N", "gồm có", (2372, 302), badge_w=108)
    connect("SAN_PHAM", "top", 0.5, "CHI_TIET_DON_HANG", "bottom", 0.5, [], "1 - N", "thuộc về", (xs[3] + bw // 2, 514))
    connect("HOA_DON", "bottom", 0.5, "HOA_DON_CHI_TIET", "top", 0.5, [], "1 - N", "gồm dòng", (xs[2] + bw // 2, 1788))

    # DON_HANG -> HOA_DON đi bên phải Cột 2 (Ch 2->3); MA_GIAM_GIA -> DON_HANG đi bên trái Cột 2 (Ch 1->2 x=1595)
    connect("DON_HANG", "right", 0.78, "HOA_DON", "right", 0.35, [(2210, 331), (2210, 1561)], "1 - 1", "xuất HĐ", (2210, 1300), badge_w=118)
    connect("MA_GIAM_GIA", "left", 0.5, "DON_HANG", "left", 0.78, [(1595, 1152), (1595, 331)], "1 - N", "áp dụng KM", (1595, 1020), badge_w=120)

    # BAO_HANH_SAN_PHAM liên kết NGUOI_DUNG (hành lang trên), DON_HANG (hành lang hàng 0..1), SAN_PHAM (hành lang hàng 0..1)
    connect("NGUOI_DUNG", "top", 0.5, "BAO_HANH_SAN_PHAM", "top", 0.5, [(xs[1] + bw // 2, 172), (xs[4] + bw // 2, 172)], "1 - N", "sở hữu BH", (2675, 172), badge_w=140)
    connect("DON_HANG", "bottom", 0.82, "BAO_HANH_SAN_PHAM", "bottom", 0.25, [(xs[2] + round(bw * 0.82), 425), (xs[4] + round(bw * 0.25), 425)], "1 - N", "kích hoạt BH", (2980, 425), badge_w=145)
    connect("SAN_PHAM", "top", 0.8, "BAO_HANH_SAN_PHAM", "bottom", 0.75, [(xs[3] + round(bw * 0.8), 535), (xs[4] + round(bw * 0.75), 535)], "1 - N", "bảo hành FRS", (3320, 535), badge_w=145)

    # Cụm Sản phẩm & Kho vận NCC (Cột 3 & Cột 4)
    connect("DANH_MUC", "left", 0.5, "SAN_PHAM", "right", 0.5, [], "1 - N", "phân loại", (3050, 727))
    connect("SAN_PHAM", "bottom", 0.5, "CHI_TIET_PHIEU_NHAP", "top", 0.5, [], "1 - N", "nhập từ SP", (xs[3] + bw // 2, 938), dashed=True)
    connect("PHIEU_NHAP_KHO", "top", 0.5, "CHI_TIET_PHIEU_NHAP", "bottom", 0.5, [], "1 - N", "chi tiết lô", (xs[3] + bw // 2, 1362), dashed=True)
    connect("NHA_CUNG_CAP", "top", 0.5, "PHIEU_NHAP_KHO", "bottom", 0.5, [], "1 - N", "cung cấp", (xs[3] + bw // 2, 1788), dashed=True)

    # SAN_PHAM sang HINH_ANH, DICH_VU_DAN_CUOC, DANH_GIA, SAN_PHAM_YEU_THICH qua trục x=2985 (Ch 3->4)
    sp_bus_x = 2985
    connect("SAN_PHAM", "right", 0.78, "HINH_ANH_SAN_PHAM", "left", 0.5, [(sp_bus_x, 756), (sp_bus_x, 1152)], "1 - N", "lưu ảnh", (3095, 1152), badge_w=122)
    connect("SAN_PHAM", "right", 0.78, "DICH_VU_DAN_CUOC", "left", 0.32, [(sp_bus_x, 756), (sp_bus_x, 1558)], "1 - N", "căng vợt", (3095, 1558), badge_w=122)
    connect("SAN_PHAM", "right", 0.78, "DANH_GIA", "left", 0.32, [(sp_bus_x, 756), (sp_bus_x, 1983)], "1 - N", "được ĐG", (3095, 1983), badge_w=122)
    connect("SAN_PHAM", "right", 0.78, "SAN_PHAM_YEU_THICH", "left", 0.32, [(sp_bus_x, 756), (sp_bus_x, 2408)], "1 - N", "được thích", (3095, 2408), badge_w=122)

    # SAN_PHAM sang HOA_DON_CHI_TIET (nhánh ngang 2150..2320) & CHI_TIET_GIO_HANG (hành lang hàng 1..2 y=895)
    connect("SAN_PHAM", "left", 0.65, "HOA_DON_CHI_TIET", "right", 0.5, [(2320, 743), (2320, 2002)], "1 - N", "xuất dòng HĐ", (2235, 2002), badge_w=126)
    connect("SAN_PHAM", "left", 0.35, "CHI_TIET_GIO_HANG", "top", 0.85, [(2390, 711), (2390, 895), (xs[0] + round(bw * 0.85), 895)], "1 - N", "chọn vào giỏ", (1185, 895), badge_w=140)

    # Trục phải từ NGUOI_DUNG: tách làn nét đứt (x=1430) & làn nét liền (x=1475) để không đè lên nhau
    u_rbus_solid = 1475
    u_rbus_dash = 1430
    u_bot_dash = port("NGUOI_DUNG", "bottom", 0.66)
    u_bot_solid = port("NGUOI_DUNG", "bottom", 0.85)
    connect("NGUOI_DUNG", "bottom", 0.85, "HOA_DON", "left", 0.5, [(u_bot_solid[0], 455), (u_rbus_solid, 455), (u_rbus_solid, 1577)], "1 - N", "đứng tên HĐ", (1588, 1577), badge_w=138)
    connect("NGUOI_DUNG", "bottom", 0.66, "PHIEU_NHAP_KHO", "left", 0.68, [(u_bot_dash[0], 485), (u_rbus_dash, 485), (u_rbus_dash, 2225), (2375, 2225), (2375, 1596)], "1 - N", "người nhập", (2375, 2125), dashed=True, badge_w=120)

    # Nhánh User xuống các bảng Cột 4 qua trục dọc phải x=3815 (nhánh ngang 3650..3815 đặt nhãn tại x=3732)
    u_bot_y = 2580
    for target, frac, lbl in [
        ("SAN_PHAM_YEU_THICH", 0.72, "yêu thích"),
        ("DANH_GIA", 0.72, "viết ĐG"),
        ("DICH_VU_DAN_CUOC", 0.72, "đặt cước"),
    ]:
        tp = port(target, "right", frac)
        pts = [u_bot_solid, (u_bot_solid[0], 455), (u_rbus_solid, 455), (u_rbus_solid, u_bot_y), (3815, u_bot_y), (3815, tp[1]), tp]
        emit_route("NGUOI_DUNG", target, pts, "1 - N", lbl, (3732, tp[1]), badge_w=116)

    # Cụm CSKH: LIEN_HE -> TIN_NHAN_ADMIN (Cột 5)
    connect("LIEN_HE", "bottom", 0.5, "TIN_NHAN_ADMIN", "top", 0.5, [], "1 - N", "trao đổi CSKH", (xs[5] + bw // 2, 2214), badge_w=150)

    # Vẽ tất cả nhãn sau cùng để nổi sắc nét trên dây và kiểm tra chồng lấn hai chiều
    for bx, by, r_t, lbl, pts, r_idx, b_w in pending_badges:
        draw_rel_badge(bx, by, r_t, lbl, pts, r_idx, b_w=b_w)
    check_badges_against_routes()

    out_path = os.path.join(OUT_DIR, "erd_level_1_conceptual.png")
    img.save(out_path, dpi=(300, 300))
    print(f"Đã render thành công ERD Level 1 (Đầy đủ 33 thực thể): {out_path}")

# ==============================================================================
# 2. ĐẶC TẢ ĐẦY ĐỦ 33 BẢNG VẬT LÝ (ĐỐI KHỚP 100% DATABASE.SQL)
# ==============================================================================
PART1_TABLES = [
    ("NGUOI_DUNG", [
        ("PK", "MaNguoiDung", "int identity"),
        ("", "HoTen", "nvarchar(100)"),
        ("", "Email", "varchar(100) unique"),
        ("", "MatKhau", "varchar(255)"),
        ("", "Salt", "varchar(255)"),
        ("", "SoDienThoai", "varchar(15)"),
        ("", "DiaChi", "nvarchar(255)"),
        ("", "CCCD", "varchar(20)"),
        ("", "MaSoThue", "varchar(30)"),
        ("", "VaiTro", "nvarchar(50)"),
        ("", "TrangThai", "nvarchar(20)"),
        ("", "DiemThuong", "int"),
        ("", "NgayTao", "datetime"),
        ("", "NgaySinh", "date"),
        ("", "Username", "varchar(50)"),
        ("", "HinhAnh", "nvarchar(500)"),
    ]),
    ("NGUOI_DUNG_PROFILE", [
        ("PK", "MaProfile", "int identity"),
        ("FK", "MaNguoiDung", "int unique"),
        ("", "Username", "varchar(50) unique"),
        ("", "HinhAnhDaiDien", "nvarchar(500)"),
        ("", "TieuSuBio", "nvarchar(500)"),
        ("", "CauLacBo", "nvarchar(200)"),
        ("", "TrinhDoChoi", "nvarchar(100)"),
        ("", "TayThuan", "nvarchar(50)"),
        ("", "VotYeuThich", "nvarchar(200)"),
        ("", "NgayCapNhat", "datetime"),
    ]),
    ("GIO_HANG", [
        ("PK", "MaGioHang", "int identity"),
        ("FK", "MaNguoiDung", "int unique"),
        ("", "NgayTao", "datetime"),
    ]),
    ("CHI_TIET_GIO_HANG", [
        ("PK", "MaChiTietGioHang", "int identity"),
        ("FK", "MaGioHang", "int"),
        ("FK", "MaSanPham", "int"),
        ("", "SoLuong", "int"),
    ]),
    ("MA_GIAM_GIA", [
        ("PK", "MaGiamGia", "int identity"),
        ("", "MaCode", "varchar(50) unique"),
        ("", "GiaTriGiam", "decimal(18,2)"),
        ("", "LoaiGiamGia", "int"),
        ("", "NgayHetHan", "datetime"),
        ("", "SoLuongDung", "int"),
        ("", "IsFlashSale", "bit"),
        ("", "NgayBatDau", "datetime"),
        ("", "DonToiThieu", "decimal(18,2)"),
    ]),
    ("DON_HANG", [
        ("PK", "MaDonHang", "int identity"),
        ("FK", "MaNguoiDung", "int"),
        ("FK", "MaGiamGia", "int"),
        ("", "TongTien", "decimal(18,2)"),
        ("", "TrangThaiDonHang", "nvarchar(50)"),
        ("", "DiaChiGiaoHang", "nvarchar(255)"),
        ("", "SoDienThoaiNhan", "varchar(15)"),
        ("", "GhiChu", "nvarchar(500)"),
        ("", "LyDoHuy", "nvarchar(500)"),
        ("", "PhuongThucThanhToan", "nvarchar(50)"),
        ("", "TrangThaiThanhToan", "nvarchar(50)"),
        ("", "NgayDat", "datetime"),
    ]),
    ("THANH_TOAN", [
        ("PK", "MaThanhToan", "int identity"),
        ("FK", "MaDonHang", "int unique"),
        ("", "MaGiaoDich", "varchar(100)"),
        ("", "PhuongThucThanhToan", "nvarchar(50)"),
        ("", "TrangThai", "nvarchar(50)"),
        ("", "ThoiGianThanhToan", "datetime"),
    ]),
    ("HOA_DON", [
        ("PK", "MaHoaDon", "int identity"),
        ("FK", "MaDonHang", "int unique"),
        ("", "SoHoaDon", "varchar(50) unique"),
        ("", "MauSo", "varchar(20)"),
        ("", "KyHieu", "varchar(20)"),
        ("", "MaTraCuu", "varchar(50) unique"),
        ("FK", "MaNguoiDung", "int"),
        ("", "TenNguoiBan", "nvarchar(200)"),
        ("", "MaSoThueNguoiBan", "varchar(50)"),
        ("", "DiaChiNguoiBan", "nvarchar(255)"),
        ("", "SoDienThoaiNguoiBan", "varchar(20)"),
        ("", "EmailNguoiBan", "varchar(100)"),
        ("", "TenKhachHang", "nvarchar(100)"),
        ("", "MaKhachHang", "varchar(20)"),
        ("", "SoDienThoaiKhachHang", "varchar(20)"),
        ("", "EmailKhachHang", "varchar(100)"),
        ("", "DiaChiKhachHang", "nvarchar(255)"),
        ("", "MaSoThueKhachHang", "varchar(50)"),
        ("", "CCCD", "varchar(20)"),
        ("", "PhuongThucThanhToan", "nvarchar(50)"),
        ("", "TongTienHang", "decimal(18,2)"),
        ("", "TienGiam", "decimal(18,2)"),
        ("", "PhiVanChuyen", "decimal(18,2)"),
        ("", "TongThanhToan", "decimal(18,2)"),
        ("", "TrangThai", "nvarchar(50)"),
        ("", "NgayLap", "datetime"),
    ]),
    ("HOA_DON_CHI_TIET", [
        ("PK", "MaHoaDonChiTiet", "int identity"),
        ("FK", "MaHoaDon", "int"),
        ("FK", "MaSanPham", "int"),
        ("", "TenSanPhamSnapshot", "nvarchar(200)"),
        ("", "MaSanPhamSnapshot", "varchar(50)"),
        ("", "SoLuong", "int"),
        ("", "DonGia", "decimal(18,2)"),
        ("", "ThanhTien", "decimal(18,2)"),
    ]),
    ("CHI_TIET_DON_HANG", [
        ("PK", "MaChiTietDonHang", "int identity"),
        ("FK", "MaDonHang", "int"),
        ("FK", "MaSanPham", "int"),
        ("", "SoLuong", "int"),
        ("", "GiaBan", "decimal(18,2)"),
    ]),
    ("SAN_PHAM", [
        ("PK", "MaSanPham", "int identity"),
        ("FK", "MaDanhMuc", "int"),
        ("", "TenSanPham", "nvarchar(200)"),
        ("", "MoTa", "nvarchar(max)"),
        ("", "Gia", "decimal(18,2)"),
        ("", "SoLuongTon", "int"),
        ("", "ThuongHieu", "nvarchar(100)"),
        ("", "LoaiVot", "nvarchar(50)"),
        ("", "DoCung", "nvarchar(50)"),
        ("", "ChatLieu", "nvarchar(100)"),
        ("", "TrongLuong", "nvarchar(50)"),
        ("", "TrangThai", "nvarchar(20)"),
        ("", "DacTinhThucChien", "nvarchar(max)"),
        ("", "NgayCapNhat", "datetime"),
    ]),
    ("HINH_ANH_SAN_PHAM", [
        ("PK", "MaHinhAnh", "int identity"),
        ("FK", "MaSanPham", "int"),
        ("", "DuongDanAnh", "nvarchar(500)"),
        ("", "LaAnhChinh", "bit"),
    ]),
    ("DICH_VU_DAN_CUOC", [
        ("PK", "MaPhieuDan", "int identity"),
        ("FK", "MaKhachHang", "int"),
        ("FK", "MaSanPham", "int"),
        ("", "TenKhachHang", "nvarchar(150)"),
        ("", "SoDienThoai", "varchar(20)"),
        ("", "TenVot", "nvarchar(200)"),
        ("", "LoaiCuoc", "nvarchar(100)"),
        ("", "SoKyCangKg", "decimal(4,1)"),
        ("", "SoKyCangLbs", "decimal(4,1)"),
        ("", "KieuDan", "nvarchar(50)"),
        ("", "KyThuatVien", "nvarchar(100)"),
        ("", "GiaCuoc", "decimal(18,2)"),
        ("", "TienCong", "decimal(18,2)"),
        ("", "TongChiPhi", "decimal(18,2)"),
        ("", "TrangThai", "nvarchar(50)"),
        ("", "DaThanhToan", "bit"),
        ("", "PhuongThucThanhToan", "nvarchar(50)"),
        ("", "NgayTiepNhan", "datetime"),
        ("", "NgayHenTra", "datetime"),
        ("", "GhiChu", "nvarchar(500)"),
    ]),
    ("BAO_HANH_SAN_PHAM", [
        ("PK", "MaBaoHanh", "int identity"),
        ("", "SerialVot", "varchar(100) unique"),
        ("FK", "MaDonHang", "int"),
        ("FK", "MaKhachHang", "int"),
        ("FK", "MaSanPham", "int"),
        ("", "TenSanPham", "nvarchar(200)"),
        ("", "NgayKichHoat", "datetime"),
        ("", "ThoiHanThang", "int"),
        ("", "NgayHetHan", "datetime"),
        ("", "TrangThai", "nvarchar(50)"),
        ("", "LyDoBaoHanh", "nvarchar(500)"),
        ("", "KetQuaThamDinh", "nvarchar(500)"),
        ("", "MaDinhDanhDH", "nvarchar(200)"),
        ("", "NgayHenTra", "datetime"),
        ("", "MaPhieuBaoHanh", "varchar(50)"),
    ]),
    ("DANH_MUC", [
        ("PK", "MaDanhMuc", "int identity"),
        ("", "TenDanhMuc", "nvarchar(100)"),
        ("", "MoTa", "nvarchar(500)"),
    ]),
    ("DANH_GIA", [
        ("PK", "MaDanhGia", "int identity"),
        ("FK", "MaNguoiDung", "int"),
        ("FK", "MaSanPham", "int"),
        ("", "SoDiemDanhGia", "int"),
        ("", "BinhLuan", "nvarchar(max)"),
        ("", "NgayGuiDanhGia", "datetime"),
    ]),
]

PART2_TABLES = [
    ("NHA_CUNG_CAP", [
        ("PK", "MaNCC", "int identity"),
        ("", "MaNhaCungCap", "nvarchar(50)"),
        ("", "TenNCC", "nvarchar(255)"),
        ("", "NguoiLienHe", "nvarchar(100)"),
        ("", "MaSoThue", "varchar(30)"),
        ("", "SoDienThoai", "varchar(20)"),
        ("", "Email", "varchar(100)"),
        ("", "DiaChi", "nvarchar(500)"),
        ("", "HangPhanPhoi", "nvarchar(100)"),
        ("", "TrangThai", "int"),
        ("", "NgayTao", "datetime"),
    ]),
    ("PHIEU_NHAP_KHO", [
        ("PK", "MaPhieuNhap", "int identity"),
        ("FK", "MaNCC", "int"),
        ("", "TenNCC", "nvarchar(255)"),
        ("FK", "MaNguoiNhap", "int"),
        ("", "NgayNhap", "datetime"),
        ("", "TongTienNhap", "decimal(18,2)"),
        ("", "TrangThaiThanhToan", "varchar(50)"),
        ("", "GhiChu", "nvarchar(500)"),
    ]),
    ("CHI_TIET_PHIEU_NHAP", [
        ("PK", "MaChiTiet", "int identity"),
        ("FK", "MaPhieuNhap", "int"),
        ("FK", "MaSanPham", "int"),
        ("", "TenSanPham", "nvarchar(255)"),
        ("", "SoLuongNhap", "int"),
        ("", "DonGiaNhap", "decimal(18,2)"),
        ("", "ThanhTien", "decimal(18,2)"),
        ("", "SoLo", "varchar(50)"),
        ("", "NgaySanXuat", "date"),
    ]),
    ("SAN_PHAM_YEU_THICH", [
        ("PK", "MaYeuThich", "int identity"),
        ("FK", "MaNguoiDung", "int"),
        ("FK", "MaSanPham", "int"),
        ("", "NgayThem", "datetime"),
    ]),
    ("CA_LAM_VIEC", [
        ("PK", "MaCa", "int identity"),
        ("FK", "MaNhanVien", "int"),
        ("", "TenNhanVien", "nvarchar(150)"),
        ("", "GioMoCa", "datetime"),
        ("", "GioDongCa", "datetime"),
        ("", "TienMatDauCa", "decimal(18,2)"),
        ("", "DoanhThuTienMat", "decimal(18,2)"),
        ("", "DoanhThuChuyenKhoan", "decimal(18,2)"),
        ("", "TienMatKiemKeCuoiCa", "decimal(18,2)"),
        ("", "ChenhLech", "decimal(18,2)"),
        ("", "TrangThai", "nvarchar(50)"),
        ("", "GhiChuGiaiTrinh", "nvarchar(500)"),
    ]),
    ("THONG_BAO", [
        ("PK", "MaThongBao", "int identity"),
        ("FK", "MaNguoiDung", "int"),
        ("", "TieuDe", "nvarchar(200)"),
        ("", "NoiDung", "nvarchar(max)"),
        ("", "LoaiThongBao", "nvarchar(50)"),
        ("", "LienKet", "varchar(500)"),
        ("", "DaDoc", "bit"),
        ("", "NgayTao", "datetime"),
    ]),
    ("PASSWORD_RESET_TOKEN", [
        ("PK", "MaToken", "int identity"),
        ("FK", "MaNguoiDung", "int"),
        ("", "TokenHash", "varchar(255)"),
        ("", "ExpiresAt", "datetime"),
        ("", "UsedAt", "datetime"),
        ("", "CreatedAt", "datetime"),
    ]),
    ("LOG_HE_THONG", [
        ("PK", "MaLog", "int identity"),
        ("FK", "MaNguoiDung", "int"),
        ("", "HanhDong", "nvarchar(max)"),
        ("", "BangTacDong", "varchar(100)"),
        ("", "ThoiGian", "datetime"),
    ]),
    ("TIN_TUC", [
        ("PK", "MaTinTuc", "int identity"),
        ("", "TieuDe", "nvarchar(300)"),
        ("", "NoiDung", "nvarchar(max)"),
        ("", "HinhAnh", "varchar(500)"),
        ("FK", "TacGia", "int"),
        ("", "LuotXem", "int"),
        ("", "TrangThai", "bit"),
        ("", "NgayDang", "datetime"),
    ]),
    ("ADMIN_REACT_PREFERENCES", [
        ("PK", "MaPreference", "int identity"),
        ("FK", "MaNguoiDung", "int"),
        ("", "ThemeMode", "nvarchar(20)"),
        ("", "SidebarCollapsed", "bit"),
        ("", "ActiveTab", "nvarchar(50)"),
        ("", "ChartTimeRange", "nvarchar(20)"),
        ("", "CompactMode", "bit"),
        ("", "AutoRefreshInterval", "int"),
        ("", "NgayCapNhat", "datetime"),
    ]),
    ("ADMIN_REACT_QUICK_ACTIONS", [
        ("PK", "MaAction", "int identity"),
        ("FK", "MaNguoiDung", "int"),
        ("", "TieuDeAction", "nvarchar(100)"),
        ("", "DuongDan", "varchar(255)"),
        ("", "IconClass", "varchar(100)"),
        ("", "ThuTuHienThi", "int"),
        ("", "KichHoat", "bit"),
        ("", "NgayTao", "datetime"),
    ]),
    ("ADMIN_REACT_AUDIT_LOG", [
        ("PK", "MaAudit", "int identity"),
        ("FK", "MaNguoiDung", "int"),
        ("", "HanhDong", "nvarchar(100)"),
        ("", "Module", "nvarchar(50)"),
        ("", "ChiTiet", "nvarchar(max)"),
        ("", "IpAddress", "varchar(50)"),
        ("", "UserAgent", "varchar(255)"),
        ("", "ThoiGian", "datetime"),
    ]),
    ("ADMIN_REACT_DASHBOARD_WIDGET", [
        ("PK", "MaWidget", "int identity"),
        ("", "MaWidgetCode", "varchar(50) unique"),
        ("", "TenWidget", "nvarchar(100)"),
        ("", "ViTriCot", "int"),
        ("", "ThuTuSapXep", "int"),
        ("", "TrangThaiHienThi", "bit"),
        ("", "NgayTao", "datetime"),
    ]),
    ("SYSTEM_CONFIG", [
        ("PK", "ConfigKey", "varchar(100)"),
        ("", "ConfigValue", "nvarchar(1000)"),
        ("", "Description", "nvarchar(500)"),
        ("", "LastUpdated", "datetime"),
        ("", "UpdatedBy", "nvarchar(100)"),
    ]),
    ("LIEN_HE", [
        ("PK", "MaLienHe", "int identity"),
        ("", "HoTen", "nvarchar(100)"),
        ("", "SoDienThoai", "varchar(15)"),
        ("", "Email", "varchar(100)"),
        ("", "ChuDeCanHoTro", "nvarchar(200)"),
        ("", "NoiDungChiTiet", "nvarchar(max)"),
        ("", "TrangThai", "bit"),
        ("", "NgayTao", "datetime"),
        ("", "PhanHoiAdmin", "nvarchar(max)"),
        ("", "NgayPhanHoi", "datetime"),
    ]),
    ("TIN_NHAN_ADMIN", [
        ("PK", "MaTinNhan", "int identity"),
        ("FK", "MaLienHe", "int"),
        ("", "GuiTu", "nvarchar(150)"),
        ("", "EmailGuiTu", "varchar(100)"),
        ("", "NoiDung", "nvarchar(max)"),
        ("", "TuAdmin", "bit"),
        ("", "DaDoc", "bit"),
        ("", "NgayGui", "datetime"),
    ]),
    ("BANNER", [
        ("PK", "MaBanner", "int identity"),
        ("", "TieuDe", "nvarchar(200)"),
        ("", "DuongDanAnh", "varchar(500)"),
        ("", "LienKet", "varchar(500)"),
        ("", "ThuTu", "int"),
        ("", "TrangThai", "bit"),
        ("", "NgayTao", "datetime"),
    ]),
]


def draw_erd_level2_legend(draw, x, y, w, h, title_suffix=""):
    # Khung bao nền sang trọng
    draw.rectangle([(x, y), (x + w, y + h)], fill="#FAFAFA", outline="#0F172A", width=2)
    draw.rectangle([(x + 4, y + 4), (x + w - 4, y + h - 4)], outline="#CBD5E1", width=1)
    
    # Thanh tiêu đề Header
    draw.rectangle([(x + 5, y + 5), (x + w - 5, y + 46)], fill="#1E293B")
    hdr = f"BẢNG CHÚ THÍCH BẢN SỐ & MỐI QUAN HỆ {title_suffix}".strip()
    draw.text((x + w // 2, y + 25), hdr, fill="#FFFFFF", font=font_legend_title, anchor="mm")
    
    cur_y = y + 70
    line_x1, line_x2 = x + 30, x + 130
    text_x = x + 155
    
    # Mục 1: Quan hệ 1 - 1
    draw.line([(line_x1, cur_y), (line_x2, cur_y)], fill="#000000", width=2)
    draw_pk_side(draw, line_x1, cur_y, direction="left")
    draw_card_badge(draw, line_x1, cur_y, "1", side="left")
    draw_pk_side(draw, line_x2, cur_y, direction="right")
    draw_card_badge(draw, line_x2, cur_y, "1", side="right")
    
    draw.text((text_x, cur_y - 12), "Quan hệ 1 - 1 (Một - Một)", fill="#0F172A", font=font_legend_label)
    draw.text((text_x, cur_y + 10), "Khóa chính (PK) nối Khóa ngoại mang ràng buộc UNIQUE", fill="#475569", font=font_legend_small)
    draw.text((text_x, cur_y + 28), "Ví dụ: NGUOI_DUNG ↔ NGUOI_DUNG_PROFILE | DON_HANG ↔ THANH_TOAN | DON_HANG ↔ HOA_DON", fill="#0369A1", font=font_legend_small)
    
    cur_y += 68
    draw.line([(x + 20, cur_y), (x + w - 20, cur_y)], fill="#E2E8F0", width=1)
    cur_y += 18
    
    # Mục 2: Quan hệ 1 - N
    draw.line([(line_x1, cur_y), (line_x2, cur_y)], fill="#000000", width=2)
    draw_pk_side(draw, line_x1, cur_y, direction="left")
    draw_card_badge(draw, line_x1, cur_y, "1", side="left")
    draw_crows_foot(draw, line_x2, cur_y, direction="right")
    draw_card_badge(draw, line_x2, cur_y, "N", side="right")
    
    draw.text((text_x, cur_y - 12), "Quan hệ 1 - N (Một - Nhiều)", fill="#0F172A", font=font_legend_label)
    draw.text((text_x, cur_y + 10), "Khóa chính (PK) nối Khóa ngoại (FK) thông thường (1 cha có nhiều con)", fill="#475569", font=font_legend_small)
    draw.text((text_x, cur_y + 28), "Ví dụ: NGUOI_DUNG → DON_HANG | DANH_MUC → SAN_PHAM | SAN_PHAM → HINH_ANH_SAN_PHAM", fill="#0369A1", font=font_legend_small)
    
    cur_y += 68
    draw.line([(x + 20, cur_y), (x + w - 20, cur_y)], fill="#E2E8F0", width=1)
    cur_y += 18
    
    # Mục 3: Quan hệ N - N (Qua Bảng nối)
    mid_junc_x = (line_x1 + line_x2) // 2
    draw.line([(line_x1 - 5, cur_y), (mid_junc_x - 30, cur_y)], fill="#000000", width=2)
    draw_crows_foot(draw, line_x1 - 5, cur_y, direction="left")
    draw_card_badge(draw, line_x1 - 5, cur_y, "N", side="left")
    
    draw.rectangle([(mid_junc_x - 28, cur_y - 12), (mid_junc_x + 28, cur_y + 12)], fill="#F1F5F9", outline="#0F172A", width=1)
    draw.text((mid_junc_x, cur_y), "NỐI", fill="#0F172A", font=font_card, anchor="mm")
    
    draw.line([(mid_junc_x + 30, cur_y), (line_x2 + 5, cur_y)], fill="#000000", width=2)
    draw_crows_foot(draw, line_x2 + 5, cur_y, direction="right")
    draw_card_badge(draw, line_x2 + 5, cur_y, "N", side="right")
    
    draw.text((text_x, cur_y - 12), "Quan hệ N - N (Nhiều - Nhiều)", fill="#0F172A", font=font_legend_label)
    draw.text((text_x, cur_y + 10), "Phân rã thành 2 quan hệ 1-N qua bảng trung gian (gắn nhãn [N - N])", fill="#475569", font=font_legend_small)
    draw.text((text_x, cur_y + 28), "Ví dụ: DON_HANG ↔ SAN_PHAM (qua CHI_TIET_DON_HANG) | GIO_HANG ↔ SAN_PHAM", fill="#0369A1", font=font_legend_small)
    
    cur_y += 68
    draw.line([(x + 20, cur_y), (x + w - 20, cur_y)], fill="#E2E8F0", width=1)
    cur_y += 18
    
    # Mục 4: Quy ước nét vẽ và nhãn bản số
    draw.line([(line_x1, cur_y + 8), (line_x2, cur_y + 8)], fill="#000000", width=2)
    draw.text((text_x, cur_y - 2), "Nét liền đen (Solid Line): Khóa ngoại vật lý (Physical Foreign Key Constraint)", fill="#0F172A", font=font_legend_small)
    
    cur_y += 32
    draw_dashed_poly(draw, [(line_x1, cur_y + 8), (line_x2, cur_y + 8)], dash=10, gap=6, color="#1E293B", width=2)
    draw.text((text_x, cur_y - 2), "Nét đứt đen (Dashed Line): Khóa ngoại logic / Tham chiếu liên phân hệ theo ID", fill="#0F172A", font=font_legend_small)
    
    cur_y += 32
    draw_card_badge(draw, line_x1 + 20, cur_y + 8, "1", side="right")
    draw_card_badge(draw, line_x1 + 65, cur_y + 8, "N", side="right")
    draw.text((text_x, cur_y - 2), "Nhãn đỏ [ 1 ]: Phía Một (Primary Key)  |  Nhãn xanh [ N ]: Phía Nhiều (Foreign Key)", fill="#0F172A", font=font_legend_small)


def verify_sql_parity():
    sql_cols_map = get_sql_table_columns()
    combined = {name: [c[1] for c in cols] for name, cols in PART1_TABLES + PART2_TABLES}
    assert len(PART1_TABLES) + len(PART2_TABLES) == 33, "Must total 33 tables"
    assert set(combined.keys()) == set(sql_cols_map.keys()), (
        f"Table mismatch: extra={set(combined)-set(sql_cols_map)}, missing={set(sql_cols_map)-set(combined)}"
    )
    for tname, cols in sql_cols_map.items():
        assert combined[tname] == cols, f"Column mismatch on {tname}: diagram={combined[tname]} vs sql={cols}"
    print("PARITY CHECK OK: 33/33 tables and 100% columns match Database/database.sql!")


def render_erd_level_2():
    verify_sql_parity()

    W, H = 3900, 3975
    y_cut = 2200
    img = Image.new("RGB", (W, H), "white")
    draw = ImageDraw.Draw(img)
    draw_grid(draw, W, H, step=25, color="#F0F0F0")

    # Khung bao tổng thể (cắt ngang tại y_cut = 2200 chia 2 ảnh ghép khít liền mạch)
    draw.rectangle([(25, 130), (W - 25, H - 25)], outline="black", width=2)

    draw.text((W // 2, 55), "Sơ đồ ERD Level 2 Mức Vật lý - Cơ sở dữ liệu BadmintonShopDB (33 Bảng chuẩn 3NF)", fill="black", font=font_title, anchor="mm")
    draw.text((W // 2, 100), "HỆ THỐNG WEBSITE BÁN VỢT CẦU LÔNG VÀ DỊCH VỤ KỸ THUẬT | Nét liền: Khóa ngoại FK | Nét đứt: Liên kết logic theo ID", fill="#333333", font=font_subtitle, anchor="mm")

    tbl_w = 550
    x_c1, x_c2, x_c3, x_c4 = 180, 1110, 2080, 3050
    specs = {name: cols for name, cols in PART1_TABLES + PART2_TABLES}

    positions = {
        # Phần 1 (y = 200 .. 2060, nằm trọn phía trên y_cut = 2200)
        "NGUOI_DUNG": (x_c1, 200),
        "NGUOI_DUNG_PROFILE": (x_c1, 770),
        "GIO_HANG": (x_c1, 1170),
        "CHI_TIET_GIO_HANG": (x_c1, 1380),
        "MA_GIAM_GIA": (x_c1, 1620),
        "DON_HANG": (x_c2, 200),
        "THANH_TOAN": (x_c2, 660),
        "HOA_DON": (x_c2, 950),
        "HOA_DON_CHI_TIET": (x_c2, 1800),
        "CHI_TIET_DON_HANG": (x_c3, 200),
        "SAN_PHAM": (x_c3, 470),
        "HINH_ANH_SAN_PHAM": (x_c3, 990),
        "DICH_VU_DAN_CUOC": (x_c3, 1230),
        "BAO_HANH_SAN_PHAM": (x_c4, 200),
        "DANH_MUC": (x_c4, 750),
        "DANH_GIA": (x_c4, 970),
        # Phần 2 (y >= 2265, nằm trọn phía dưới y_cut = 2200, thẳng cột với Phần 1)
        "CA_LAM_VIEC": (x_c1, 2265),
        "THONG_BAO": (x_c1, 2715),
        "PASSWORD_RESET_TOKEN": (x_c1, 3055),
        "LOG_HE_THONG": (x_c1, 3335),
        "TIN_TUC": (x_c1, 3595),
        "NHA_CUNG_CAP": (x_c2, 2265),
        "PHIEU_NHAP_KHO": (x_c2, 2695),
        "CHI_TIET_PHIEU_NHAP": (x_c2, 3045),
        "SAN_PHAM_YEU_THICH": (x_c2, 3425),
        "ADMIN_REACT_PREFERENCES": (x_c3, 2265),
        "ADMIN_REACT_QUICK_ACTIONS": (x_c3, 2635),
        "ADMIN_REACT_AUDIT_LOG": (x_c3, 2985),
        "ADMIN_REACT_DASHBOARD_WIDGET": (x_c3, 3335),
        "SYSTEM_CONFIG": (x_c3, 3655),
        "LIEN_HE": (x_c4, 2265),
        "TIN_NHAN_ADMIN": (x_c4, 2665),
        "BANNER": (x_c4, 3025),
    }

    tbl_data = {tname: draw_table(draw, tname, x, y, tbl_w, specs[tname]) for tname, (x, y) in positions.items()}
    y_u = tbl_data["NGUOI_DUNG"]["cols"]["MaNguoiDung"][1]
    y_p = tbl_data["SAN_PHAM"]["cols"]["MaSanPham"][1]
    y_o = tbl_data["DON_HANG"]["cols"]["MaDonHang"][1]
    y_inv = tbl_data["HOA_DON"]["cols"]["MaHoaDon"][1]
    y_cart = tbl_data["GIO_HANG"]["cols"]["MaGioHang"][1]
    y_vouch = tbl_data["MA_GIAM_GIA"]["cols"]["MaGiamGia"][1]
    y_cat = tbl_data["DANH_MUC"]["cols"]["MaDanhMuc"][1]
    y_ncc = tbl_data["NHA_CUNG_CAP"]["cols"]["MaNCC"][1]
    y_pn = tbl_data["PHIEU_NHAP_KHO"]["cols"]["MaPhieuNhap"][1]
    y_lh = tbl_data["LIEN_HE"]["cols"]["MaLienHe"][1]

    # Đường nối nội bộ Phần 1
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "left", "NGUOI_DUNG_PROFILE", "MaNguoiDung", "left", [(135, y_u), (135, tbl_data["NGUOI_DUNG_PROFILE"]["cols"]["MaNguoiDung"][1])], is_one_to_one=True)
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "left", "GIO_HANG", "MaNguoiDung", "left", [(95, y_u), (95, tbl_data["GIO_HANG"]["cols"]["MaNguoiDung"][1])], is_one_to_one=True)
    route_fk(draw, tbl_data, "GIO_HANG", "MaGioHang", "right", "CHI_TIET_GIO_HANG", "MaGioHang", "right", [(765, y_cart), (765, tbl_data["CHI_TIET_GIO_HANG"]["cols"]["MaGioHang"][1])])
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "right", "DON_HANG", "MaNguoiDung", "left", [(830, y_u), (830, tbl_data["DON_HANG"]["cols"]["MaNguoiDung"][1])])
    route_fk(draw, tbl_data, "MA_GIAM_GIA", "MaGiamGia", "right", "DON_HANG", "MaGiamGia", "left", [(870, y_vouch), (870, tbl_data["DON_HANG"]["cols"]["MaGiamGia"][1])])
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "right", "HOA_DON", "MaNguoiDung", "left", [(910, y_u), (910, tbl_data["HOA_DON"]["cols"]["MaNguoiDung"][1])])
    route_fk(draw, tbl_data, "DON_HANG", "MaDonHang", "right", "THANH_TOAN", "MaDonHang", "right", [(1695, y_o), (1695, tbl_data["THANH_TOAN"]["cols"]["MaDonHang"][1])], is_one_to_one=True)
    route_fk(draw, tbl_data, "DON_HANG", "MaDonHang", "right", "HOA_DON", "MaDonHang", "right", [(1735, y_o), (1735, tbl_data["HOA_DON"]["cols"]["MaDonHang"][1])], is_one_to_one=True)
    route_fk(draw, tbl_data, "HOA_DON", "MaHoaDon", "right", "HOA_DON_CHI_TIET", "MaHoaDon", "right", [(1775, y_inv), (1775, tbl_data["HOA_DON_CHI_TIET"]["cols"]["MaHoaDon"][1])])
    route_fk(draw, tbl_data, "DON_HANG", "MaDonHang", "right", "CHI_TIET_DON_HANG", "MaDonHang", "left", [(1820, y_o), (1820, tbl_data["CHI_TIET_DON_HANG"]["cols"]["MaDonHang"][1])])
    route_fk(draw, tbl_data, "SAN_PHAM", "MaSanPham", "left", "CHI_TIET_DON_HANG", "MaSanPham", "left", [(2035, y_p), (2035, tbl_data["CHI_TIET_DON_HANG"]["cols"]["MaSanPham"][1])])
    route_fk(draw, tbl_data, "SAN_PHAM", "MaSanPham", "left", "HOA_DON_CHI_TIET", "MaSanPham", "right", [(1950, y_p), (1950, tbl_data["HOA_DON_CHI_TIET"]["cols"]["MaSanPham"][1])])
    route_fk(draw, tbl_data, "SAN_PHAM", "MaSanPham", "left", "CHI_TIET_GIO_HANG", "MaSanPham", "right", [(1990, y_p), (1990, 908), (990, 908), (990, tbl_data["CHI_TIET_GIO_HANG"]["cols"]["MaSanPham"][1])])
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "right", "DICH_VU_DAN_CUOC", "MaKhachHang", "left", [(950, y_u), (950, 2105), (1910, 2105), (1910, tbl_data["DICH_VU_DAN_CUOC"]["cols"]["MaKhachHang"][1])])
    route_fk(draw, tbl_data, "SAN_PHAM", "MaSanPham", "right", "HINH_ANH_SAN_PHAM", "MaSanPham", "right", [(2665, y_p), (2665, tbl_data["HINH_ANH_SAN_PHAM"]["cols"]["MaSanPham"][1])])
    route_fk(draw, tbl_data, "SAN_PHAM", "MaSanPham", "right", "DICH_VU_DAN_CUOC", "MaSanPham", "right", [(2710, y_p), (2710, tbl_data["DICH_VU_DAN_CUOC"]["cols"]["MaSanPham"][1])])
    route_fk(draw, tbl_data, "SAN_PHAM", "MaSanPham", "right", "BAO_HANH_SAN_PHAM", "MaSanPham", "left", [(2760, y_p), (2760, tbl_data["BAO_HANH_SAN_PHAM"]["cols"]["MaSanPham"][1])])
    route_fk(draw, tbl_data, "SAN_PHAM", "MaSanPham", "right", "DANH_GIA", "MaSanPham", "left", [(2815, y_p), (2815, tbl_data["DANH_GIA"]["cols"]["MaSanPham"][1])])
    route_fk(draw, tbl_data, "DANH_MUC", "MaDanhMuc", "left", "SAN_PHAM", "MaDanhMuc", "right", [(2890, y_cat), (2890, tbl_data["SAN_PHAM"]["cols"]["MaDanhMuc"][1])])
    route_fk(draw, tbl_data, "DON_HANG", "MaDonHang", "right", "BAO_HANH_SAN_PHAM", "MaDonHang", "left", [(1855, y_o), (1855, 170), (2960, 170), (2960, tbl_data["BAO_HANH_SAN_PHAM"]["cols"]["MaDonHang"][1])])
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "right", "BAO_HANH_SAN_PHAM", "MaKhachHang", "right", [(790, y_u), (790, 148), (3730, 148), (3730, tbl_data["BAO_HANH_SAN_PHAM"]["cols"]["MaKhachHang"][1])])
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "right", "DANH_GIA", "MaNguoiDung", "right", [(790, y_u), (790, 148), (3660, 148), (3660, tbl_data["DANH_GIA"]["cols"]["MaNguoiDung"][1])])

    # Đường nối XUYÊN QUA đường cắt y_cut = 2210 nối thẳng Phần 1 -> Phần 2 (4 trục thẳng đứng x = 60, 1045, 1825, 1995)
    # Trục x = 60: NGUOI_DUNG -> 5 bảng Cột 1 của Phần 2
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "left", "CA_LAM_VIEC", "MaNhanVien", "left", [(60, y_u), (60, tbl_data["CA_LAM_VIEC"]["cols"]["MaNhanVien"][1])], dashed=True)
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "left", "THONG_BAO", "MaNguoiDung", "left", [(60, y_u), (60, tbl_data["THONG_BAO"]["cols"]["MaNguoiDung"][1])])
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "left", "PASSWORD_RESET_TOKEN", "MaNguoiDung", "left", [(60, y_u), (60, tbl_data["PASSWORD_RESET_TOKEN"]["cols"]["MaNguoiDung"][1])])
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "left", "LOG_HE_THONG", "MaNguoiDung", "left", [(60, y_u), (60, tbl_data["LOG_HE_THONG"]["cols"]["MaNguoiDung"][1])])
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "left", "TIN_TUC", "TacGia", "left", [(60, y_u), (60, tbl_data["TIN_TUC"]["cols"]["TacGia"][1])])

    # Trục x = 1045: NGUOI_DUNG -> PHIEU_NHAP_KHO & SAN_PHAM_YEU_THICH (Cột 2 của Phần 2)
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "right", "PHIEU_NHAP_KHO", "MaNguoiNhap", "left", [(1045, y_u), (1045, tbl_data["PHIEU_NHAP_KHO"]["cols"]["MaNguoiNhap"][1])], dashed=True)
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "right", "SAN_PHAM_YEU_THICH", "MaNguoiDung", "left", [(1045, y_u), (1045, tbl_data["SAN_PHAM_YEU_THICH"]["cols"]["MaNguoiDung"][1])])

    # Trục x = 1995: NGUOI_DUNG -> 3 bảng ADMIN_REACT_* (Cột 3 của Phần 2)
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "right", "ADMIN_REACT_PREFERENCES", "MaNguoiDung", "left", [(1045, y_u), (1045, 2145), (1995, 2145), (1995, tbl_data["ADMIN_REACT_PREFERENCES"]["cols"]["MaNguoiDung"][1])])
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "right", "ADMIN_REACT_QUICK_ACTIONS", "MaNguoiDung", "left", [(1045, y_u), (1045, 2145), (1995, 2145), (1995, tbl_data["ADMIN_REACT_QUICK_ACTIONS"]["cols"]["MaNguoiDung"][1])])
    route_fk(draw, tbl_data, "NGUOI_DUNG", "MaNguoiDung", "right", "ADMIN_REACT_AUDIT_LOG", "MaNguoiDung", "left", [(1045, y_u), (1045, 2145), (1995, 2145), (1995, tbl_data["ADMIN_REACT_AUDIT_LOG"]["cols"]["MaNguoiDung"][1])])

    # Trục x = 1825: SAN_PHAM -> CHI_TIET_PHIEU_NHAP & SAN_PHAM_YEU_THICH (Cột 2 của Phần 2)
    route_fk(draw, tbl_data, "SAN_PHAM", "MaSanPham", "left", "CHI_TIET_PHIEU_NHAP", "MaSanPham", "right", [(2035, y_p), (2035, 2175), (1825, 2175), (1825, tbl_data["CHI_TIET_PHIEU_NHAP"]["cols"]["MaSanPham"][1])], dashed=True)
    route_fk(draw, tbl_data, "SAN_PHAM", "MaSanPham", "left", "SAN_PHAM_YEU_THICH", "MaSanPham", "right", [(2035, y_p), (2035, 2175), (1825, 2175), (1825, tbl_data["SAN_PHAM_YEU_THICH"]["cols"]["MaSanPham"][1])])

    # Đường nối nội bộ Phần 2
    route_fk(draw, tbl_data, "NHA_CUNG_CAP", "MaNCC", "right", "PHIEU_NHAP_KHO", "MaNCC", "right", [(1710, y_ncc), (1710, tbl_data["PHIEU_NHAP_KHO"]["cols"]["MaNCC"][1])], dashed=True)
    route_fk(draw, tbl_data, "PHIEU_NHAP_KHO", "MaPhieuNhap", "right", "CHI_TIET_PHIEU_NHAP", "MaPhieuNhap", "right", [(1755, y_pn), (1755, tbl_data["CHI_TIET_PHIEU_NHAP"]["cols"]["MaPhieuNhap"][1])], dashed=True)
    route_fk(draw, tbl_data, "LIEN_HE", "MaLienHe", "right", "TIN_NHAN_ADMIN", "MaLienHe", "right", [(3660, y_lh), (3660, tbl_data["TIN_NHAN_ADMIN"]["cols"]["MaLienHe"][1])])

    out_full = os.path.join(OUT_DIR, "erd_level_2_physical.png")
    img.save(out_full, dpi=(300, 300))

    print(f"Đã render ảnh ERD Level 2 tổng quan (33 bảng): {out_full}")


if __name__ == "__main__":
    if "--only-level1" in sys.argv:
        render_erd_level_1()
    elif "--only-level2" in sys.argv:
        render_erd_level_2()
    else:
        render_erd_level_1()
        render_erd_level_2()
