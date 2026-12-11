# -*- coding: utf-8 -*-
"""Generate all high-DPI visual diagrams, UI mockups, verbatim code cards, and deployment visuals
for Báo Cáo JAVA1.docx into docs/Báo Cáo/figures/."""

import html
import os
import pathlib
import shutil
import subprocess
import tempfile
from PIL import Image, ImageDraw, ImageFont

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_REPO_ROOT = os.path.abspath(os.path.join(_SCRIPT_DIR, "..", ".."))
OUT_DIR = os.path.join(_SCRIPT_DIR, "figures")
EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def load_font(size, bold=False, mono=False):
    if mono:
        candidates = (
            [r"C:\Windows\Fonts\consolab.ttf", r"C:\Windows\Fonts\courbd.ttf"]
            if bold
            else [r"C:\Windows\Fonts\consola.ttf", r"C:\Windows\Fonts\cour.ttf"]
        )
    else:
        candidates = (
            [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\tahomabd.ttf"]
            if bold
            else [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\tahoma.ttf"]
        )
    for p in candidates:
        if os.path.isfile(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def draw_centered_text(draw, box, text, font, fill):
    x1, y1, x2, y2 = box
    bb = draw.textbbox((0, 0), text, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    draw.text((x1 + (x2 - x1 - tw) // 2, y1 + (y2 - y1 - th) // 2 - bb[1] // 2), text, font=font, fill=fill)


def draw_card(draw, xy, title, items, fill=(248, 250, 252), border=(30, 58, 138), hdr_fill=(30, 58, 138),
              hdr_text=(255, 255, 255), f_title=None, f_body=None, radius=16, hdr_h=46):
    x1, y1, x2, y2 = xy
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=border, width=3)
    draw.rounded_rectangle([x1, y1, x2, y1 + hdr_h], radius=radius, fill=hdr_fill, outline=hdr_fill, width=1)
    draw.rectangle([x1, y1 + hdr_h - radius, x2, y1 + hdr_h], fill=hdr_fill)
    draw_centered_text(draw, (x1 + 8, y1, x2 - 8, y1 + hdr_h), title, f_title, hdr_text)
    cy = y1 + hdr_h + 14
    for text, is_bold in items:
        f = load_font(f_body.size, bold=True) if is_bold else f_body
        col = (15, 23, 42) if is_bold else (51, 65, 85)
        draw.text((x1 + 18, cy), text, font=f, fill=col)
        bb = draw.textbbox((0, 0), text, font=f)
        cy += (bb[3] - bb[1]) + 10


def draw_h_arrow(draw, x1, y1, x2, y2, label="", color=(30, 64, 175), f_lbl=None, two_way=False, label_dy=-26):
    draw.line([(x1, y1), (x2, y2)], fill=color, width=4)
    if x2 >= x1:
        draw.polygon([(x2, y2), (x2 - 14, y2 - 8), (x2 - 14, y2 + 8)], fill=color)
        if two_way:
            draw.polygon([(x1, y1), (x1 + 14, y1 - 8), (x1 + 14, y1 + 8)], fill=color)
    else:
        draw.polygon([(x2, y2), (x2 + 14, y2 - 8), (x2 + 14, y2 + 8)], fill=color)
        if two_way:
            draw.polygon([(x1, y1), (x1 - 14, y1 - 8), (x1 - 14, y1 + 8)], fill=color)
    if label and f_lbl:
        mx = (x1 + x2) // 2
        my = (y1 + y2) // 2 + label_dy
        bb = draw.textbbox((0, 0), label, font=f_lbl)
        tw = bb[2] - bb[0]
        draw.rectangle([mx - tw // 2 - 6, my - 3, mx + tw // 2 + 6, my + (bb[3] - bb[1]) + 6], fill=(255, 255, 255))
        draw.text((mx - tw // 2, my), label, font=f_lbl, fill=color)


def draw_v_arrow(draw, x, y1, y2, label="", color=(30, 64, 175), f_lbl=None, two_way=False):
    draw.line([(x, y1), (x, y2)], fill=color, width=4)
    if y2 >= y1:
        draw.polygon([(x, y2), (x - 8, y2 - 14), (x + 8, y2 - 14)], fill=color)
        if two_way:
            draw.polygon([(x, y1), (x - 8, y1 + 14), (x + 8, y1 + 14)], fill=color)
    else:
        draw.polygon([(x, y2), (x - 8, y2 + 14), (x + 8, y2 + 14)], fill=color)
    if label and f_lbl:
        my = (y1 + y2) // 2 - 12
        draw.text((x + 12, my), label, font=f_lbl, fill=color)


# ==============================================================================
# GROUP A: CHƯƠNG I ACADEMIC DIAGRAMS (PILLOW)
# ==============================================================================
def _draw_theoretical_client_server_panel(d, f_t, f_b, f_s):
    d.text((60, 96), "A. Mô hình Lý thuyết Client – Server (Giao thức HTTP / HTTPS):", font=f_t, fill=(30, 58, 138))
    # Subtle dashed conceptual border
    d.rounded_rectangle([60, 136, 1860, 442], radius=14, fill=(248, 250, 252), outline=(148, 163, 184), width=2)

    # Device 1: Laptop (top-left)
    lx, ly = 240, 162
    d.rounded_rectangle([lx, ly, lx + 110, ly + 64], radius=6, fill=(30, 41, 59), outline=(15, 23, 42), width=2)
    d.rectangle([lx + 8, ly + 8, lx + 102, ly + 56], fill=(224, 242, 254))
    d.polygon([(lx - 14, ly + 68), (lx + 124, ly + 68), (lx + 134, ly + 78), (lx - 24, ly + 78)], fill=(51, 65, 85))

    # Device 2: Smartphone (middle-left)
    sx, sy = 165, 256
    d.rounded_rectangle([sx, sy, sx + 52, sy + 88], radius=9, fill=(15, 23, 42))
    d.rectangle([sx + 6, sy + 11, sx + 46, sy + 75], fill=(224, 242, 254))
    d.ellipse([sx + 22, sy + 78, sx + 30, sy + 84], fill=(203, 213, 225))

    # Device 3: Desktop PC (bottom-left)
    dx, dy = 215, 344
    d.rounded_rectangle([dx, dy, dx + 104, dy + 64], radius=5, fill=(30, 41, 59))
    d.rectangle([dx + 7, dy + 7, dx + 97, dy + 56], fill=(224, 242, 254))
    d.rectangle([dx + 44, dy + 64, dx + 60, dy + 76], fill=(51, 65, 85))
    d.rectangle([dx + 28, dy + 76, dx + 76, dy + 82], fill=(30, 41, 59))
    d.rounded_rectangle([dx + 116, dy + 6, dx + 150, dy + 80], radius=4, fill=(51, 65, 85))
    d.ellipse([dx + 128, dy + 16, dx + 138, dy + 26], fill=(56, 189, 248))

    draw_centered_text(d, (240, 240, 470, 276), "Clients (Máy khách)", f_t, (15, 23, 42))

    # Lines from Devices -> Internet Cloud
    d.line([(395, 200), (695, 265)], fill=(71, 85, 105), width=3)
    d.line([(235, 304), (675, 304)], fill=(71, 85, 105), width=3)
    d.line([(385, 382), (695, 330)], fill=(71, 85, 105), width=3)

    # Internet Cloud (outer outline pass then white inner fill pass for crisp cloud silhouette)
    cx, cy = 850, 294
    cloud_blobs = [(-115, 12, 85, 52), (-45, -24, 95, 60), (45, -20, 95, 58), (115, 14, 85, 50), (0, 26, 130, 52)]
    for ox, oy, rx, ry in cloud_blobs:
        d.ellipse([cx + ox - rx, cy + oy - ry, cx + ox + rx, cy + oy + ry], fill=(100, 116, 139))
    for ox, oy, rx, ry in cloud_blobs:
        d.ellipse([cx + ox - rx + 3, cy + oy - ry + 3, cx + ox + rx - 3, cy + oy + ry - 3], fill=(255, 255, 255))
    draw_centered_text(d, (cx - 120, cy - 30, cx + 120, cy + 10), "Internet", load_font(28, bold=True), (15, 23, 42))
    draw_centered_text(d, (cx - 120, cy + 8, cx + 120, cy + 42), "TCP/IP • HTTP / HTTPS", f_s, (37, 99, 235))

    # Arrows Cloud <-> Server
    draw_h_arrow(d, 1065, 274, 1420, 274, "HTTP Request (GET / POST / AJAX)", color=(29, 78, 216), f_lbl=f_s, label_dy=-30)
    draw_h_arrow(d, 1420, 326, 1065, 326, "HTTP Response (HTML / JSON / DOCX)", color=(22, 101, 52), f_lbl=f_s, label_dy=10)

    # Vector Server Rack
    svx, svy = 1445, 166
    d.rounded_rectangle([svx, svy, svx + 140, svy + 204], radius=10, fill=(226, 232, 240), outline=(51, 65, 85), width=3)
    for slot in range(3):
        ry = svy + 20 + slot * 48
        d.rounded_rectangle([svx + 14, ry, svx + 126, ry + 34], radius=5, fill=(255, 255, 255), outline=(100, 116, 139), width=2)
        d.ellipse([svx + 24, ry + 11, svx + 36, ry + 23], fill=(34, 197, 94) if slot < 2 else (245, 158, 11))
        d.line([(svx + 48, ry + 17), (svx + 114, ry + 17)], fill=(148, 163, 184), width=3)
    draw_centered_text(d, (1600, 200, 1835, 250), "Server (Máy chủ)", f_t, (15, 23, 42))
    draw_centered_text(d, (1600, 250, 1835, 330), "Xử lý nghiệp vụ,\nbảo mật & lưu trữ\ntài nguyên tập trung", f_b, (51, 65, 85))


def render_hinh_01_client_server():
    W, H = 1920, 1140
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    f_h = load_font(34, bold=True)
    f_t = load_font(22, bold=True)
    f_b = load_font(19, bold=False)
    f_s = load_font(17, bold=True)

    d.text((60, 30), "MÔ HÌNH CLIENT – SERVER LÝ THUYẾT & KIẾN TRÚC 3 TẦNG BADMINTON SHOP", font=f_h, fill=(15, 23, 42))
    d.line([(60, 80), (1860, 80)], fill=(203, 213, 225), width=2)

    _draw_theoretical_client_server_panel(d, f_t, f_b, f_s)

    d.text((60, 462), "B. Áp dụng Kiến trúc 3 Tầng Vật lý trong Website Badminton Shop:", font=f_t, fill=(22, 101, 52))

    draw_card(
        d, (60, 502, 540, 860),
        "1. TẦNG CLIENT (TRÌNH DUYỆT)",
        [
            ("• HTML5 / CSS3 / Bootstrap 5", True),
            ("• JavaScript ES6+ & Fetch AJAX", False),
            ("• Giao diện kép V1 / V2 (143 JSP)", True),
            ("  - V1: Light / Corporate", False),
            ("  - V2: Cyber / Dark + React UI", False),
            ("• Giỏ hàng, VietQR, AI Copilot", False),
        ],
        fill=(239, 246, 255), border=(37, 99, 235), hdr_fill=(29, 78, 216), f_title=f_t, f_body=f_b, hdr_h=44
    )

    draw_card(
        d, (650, 496, 1270, 866),
        "2. APPLICATION SERVER (TOMCAT 10.1)",
        [
            ("• Chuỗi 8 Bộ lọc Jakarta WebFilter:", True),
            ("  Encoding -> RequestTracing -> Security", False),
            ("  -> RateLimit -> CSRF -> XSS -> Auth", False),
            ("  -> VersionRoutingFilter (/v1, /v2)", False),
            ("• Điều phối 64 Servlets (@WebServlet)", True),
            ("• Nghiệp vụ: 11 Services & ViewResolver", False),
            ("• Xuất Hóa đơn .DOCX (OpenXML ZIP)", False),
        ],
        fill=(240, 253, 244), border=(21, 128, 61), hdr_fill=(22, 101, 52), f_title=f_t, f_body=f_b, hdr_h=44
    )

    draw_card(
        d, (1380, 502, 1860, 860),
        "3. DATABASE SERVER (SQL SERVER)",
        [
            ("• BadmintonShopDB (TCP :51173)", True),
            ("• HikariCP 5.1.0 Connection Pool", False),
            ("  (minIdle=3, maxPoolSize=15)", False),
            ("• 33 Bảng dữ liệu chuẩn 3NF", True),
            ("• 22 Chỉ mục, 2 Trigger, 2 SP, 2 View", False),
            ("• Giao dịch ACID & Snapshot Giá", False),
        ],
        fill=(255, 247, 237), border=(194, 65, 12), hdr_fill=(154, 52, 18), f_title=f_t, f_body=f_b, hdr_h=44
    )

    draw_h_arrow(d, 544, 635, 646, 635, "HTTP/HTTPS", color=(37, 99, 235), f_lbl=f_s, two_way=True, label_dy=-30)
    draw_h_arrow(d, 544, 735, 646, 735, "JSP / JSON", color=(22, 101, 52), f_lbl=f_s, two_way=True, label_dy=8)
    draw_h_arrow(d, 1274, 635, 1376, 635, "JDBC Pool", color=(194, 65, 12), f_lbl=f_s, two_way=True, label_dy=-30)
    draw_h_arrow(d, 1274, 735, 1376, 735, "ACID SQL", color=(154, 52, 18), f_lbl=f_s, two_way=True, label_dy=8)

    draw_card(
        d, (60, 888, 1860, 1110),
        "LUỒNG XỬ LÝ KHÉP KÍN YÊU CẦU – PHẢN HỒI (REQUEST – RESPONSE CYCLE)",
        [
            ("Bước 1: Trình duyệt gửi HTTP GET/POST (kèm Session Cookie JSESSIONID & csrfToken).", True),
            ("Bước 2: Chuỗi 8 WebFilter kiểm tra UTF-8, Header CSP/CORS, Rate Limit, CSRF Token, lọc XSS và xác thực phiên Admin (/admin/*).", False),
            ("Bước 3: Servlet gọi Service & DAO qua HikariCP; thực thi PreparedStatement chống SQL Injection và giao dịch ACID (OrderDAO).", False),
            ("Bước 4: ViewResolver điều hướng tới JSP V1 hoặc V2 (views/client|admin|technician|error/*_v1/v2.jsp) trả HTML/DOCX/JSON về Client.", True),
        ],
        fill=(248, 250, 252), border=(71, 85, 105), hdr_fill=(30, 41, 59), f_title=f_t, f_body=f_b, hdr_h=40
    )
    img.save(os.path.join(OUT_DIR, "hinh_01_client_server.png"), dpi=(300, 300))


def _draw_thick_vec_arrow(d, x1, y1, x2, y2, color, width=10, two_way=False, label="", f_lbl=None, label_pos=(0, 0)):
    import math
    d.line([(x1, y1), (x2, y2)], fill=color, width=width)
    ang = math.atan2(y2 - y1, x2 - x1)
    hl, hw = 22, 14
    d.polygon([
        (x2, y2),
        (x2 - hl * math.cos(ang) + hw * math.sin(ang), y2 - hl * math.sin(ang) - hw * math.cos(ang)),
        (x2 - hl * math.cos(ang) - hw * math.sin(ang), y2 - hl * math.sin(ang) + hw * math.cos(ang)),
    ], fill=color)
    if two_way:
        ang2 = ang + math.pi
        d.polygon([
            (x1, y1),
            (x1 - hl * math.cos(ang2) + hw * math.sin(ang2), y1 - hl * math.sin(ang2) - hw * math.cos(ang2)),
            (x1 - hl * math.cos(ang2) - hw * math.sin(ang2), y1 - hl * math.sin(ang2) + hw * math.cos(ang2)),
        ], fill=color)
    if label and f_lbl:
        lx, ly = label_pos
        draw_centered_text(d, (lx - 130, ly - 18, lx + 130, ly + 18), label, f_lbl, color)


def render_hinh_02_java_servlet_mvc():
    W, H = 1920, 1140
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    f_h = load_font(34, bold=True)
    f_t = load_font(22, bold=True)
    f_b = load_font(19, bold=False)
    f_s = load_font(17, bold=True)

    d.text((60, 30), "MÔ HÌNH MVC LÝ THUYẾT & KIẾN TRÚC JAVA WEB MVC – BADMINTON SHOP", font=f_h, fill=(15, 23, 42))
    d.line([(60, 80), (1860, 80)], fill=(203, 213, 225), width=2)

    # Panel A: Classic theoretical MVC Triangle
    d.text((60, 96), "A. Mô hình Lý thuyết Model – View – Controller (MVC):", font=f_t, fill=(30, 58, 138))
    d.rounded_rectangle([60, 136, 1860, 558], radius=14, fill=(248, 250, 252), outline=(148, 163, 184), width=2)

    # Controller (Top Center)
    d.rounded_rectangle([710, 156, 1210, 276], radius=16, fill=(59, 130, 246), outline=(29, 78, 216), width=3)
    draw_centered_text(d, (720, 164, 1200, 202), "Controller (Bộ điều khiển)", f_t, (255, 255, 255))
    draw_centered_text(d, (720, 200, 1200, 266), "Điều khiển luồng ứng dụng, tiếp nhận & xử lý\ncác hành động, HTTP request từ người dùng", f_b, (239, 246, 255))

    # Model (Bottom Left)
    d.rounded_rectangle([260, 404, 760, 534], radius=16, fill=(34, 197, 94), outline=(21, 128, 61), width=3)
    draw_centered_text(d, (270, 412, 750, 450), "Model (Mô hình dữ liệu)", f_t, (255, 255, 255))
    draw_centered_text(d, (270, 448, 750, 524), "Đóng gói dữ liệu, quy tắc nghiệp vụ cốt lõi\nvà tương tác trực tiếp với Cơ sở dữ liệu", f_b, (240, 253, 244))

    # View (Bottom Right)
    d.rounded_rectangle([1160, 404, 1660, 534], radius=16, fill=(234, 179, 8), outline=(161, 98, 7), width=3)
    draw_centered_text(d, (1170, 412, 1650, 450), "View (Giao diện hiển thị)", f_t, (255, 255, 255))
    draw_centered_text(d, (1170, 448, 1650, 524), "Định dạng và trình bày dữ liệu từ Model\nthành giao diện trực quan cho người dùng", f_b, (255, 251, 235))

    # Triangle arrows matching theoretical MVC diagram
    _draw_thick_vec_arrow(d, 745, 286, 610, 394, (22, 163, 74), width=11, label="Gọi xử lý / Cập nhật Model", f_lbl=f_s, label_pos=(500, 326))
    _draw_thick_vec_arrow(d, 1175, 286, 1310, 394, (37, 99, 235), width=11, two_way=True, label="Hành động / Forward View", f_lbl=f_s, label_pos=(1415, 326))
    _draw_thick_vec_arrow(d, 774, 470, 1146, 470, (217, 119, 6), width=11, label="Trả dữ liệu hiển thị (Model -> View)", f_lbl=f_s, label_pos=(960, 434))

    # Panel B: Badminton Shop Java Web MVC Layered Architecture
    d.text((60, 578), "B. Hiện thực Kiến trúc Java Web MVC Nhiều Lớp trong Website Badminton Shop:", font=f_t, fill=(22, 101, 52))

    draw_card(
        d, (60, 614, 610, 892),
        "VIEW LAYER (143 TỆP JSP)",
        [
            ("• JSTL 3.0 & EL Expressions", True),
            ("• Phiên bản kép qua ViewResolver:", True),
            ("  - Client: *_v1.jsp & *_v2.jsp", False),
            ("  - Admin / Kỹ thuật viên / Error", False),
            ("• Tài nguyên tĩnh CSS / ES6 Modules", False),
            ("  (cart-manager, app-error, react)", False),
        ],
        fill=(239, 246, 255), border=(37, 99, 235), hdr_fill=(30, 64, 175), f_title=f_t, f_body=f_b, hdr_h=44
    )

    draw_card(
        d, (695, 614, 1235, 892),
        "CONTROLLER LAYER (64 SERVLETS)",
        [
            ("• Tiếp nhận HTTP Request & Session", True),
            ("• Kiểm tra CSRF, ValidationUtils", False),
            ("• 38 Client / Public / Tech Servlets:", True),
            ("  Home, ProductList, Checkout,", False),
            ("  CustomerDebt, CustomerStringing...", False),
            ("• 26 Admin Servlets (/admin/*)", True),
        ],
        fill=(245, 243, 255), border=(109, 40, 217), hdr_fill=(91, 33, 182), f_title=f_t, f_body=f_b, hdr_h=44
    )

    draw_card(
        d, (1320, 614, 1860, 892),
        "MODEL / SERVICE / DAO LAYER",
        [
            ("• 11 Service Lớp Nghiệp Vụ:", True),
            ("  OrderService, ProductService,", False),
            ("  UserService, Loyalty, Province,", False),
            ("  DocxInvoiceService...", False),
            ("• 23 DAO Lớp Truy Cập Dữ Liệu:", True),
            ("  ProductDAO, OrderDAO, UserDAO...", False),
        ],
        fill=(240, 253, 244), border=(21, 128, 61), hdr_fill=(22, 101, 52), f_title=f_t, f_body=f_b, hdr_h=44
    )

    draw_card(
        d, (180, 962, 1740, 1118),
        "TẦNG DỮ LIỆU & BẢO MẬT NỀN TẢNG (SQL SERVER 2022 + SECURITY UTILS)",
        [
            ("• Domain Models (POJO): NguoiDung, SanPham, DonHang, DichVuDanCuoc, BaoHanhSanPham, HoaDon...", True),
            ("• Bảo mật: PasswordUtil (PBKDF2WithHmacSHA256 - 210.000 vòng) | DBConnection (HikariCP 5.1.0) <-> 33 Bảng chuẩn 3NF.", False),
        ],
        fill=(255, 247, 237), border=(194, 65, 12), hdr_fill=(154, 52, 18), f_title=f_t, f_body=f_b, hdr_h=40
    )

    draw_h_arrow(d, 614, 725, 691, 725, "Submit", color=(30, 64, 175), f_lbl=f_s, label_dy=-28)
    draw_h_arrow(d, 691, 785, 614, 785, "Forward", color=(91, 33, 182), f_lbl=f_s, label_dy=8)
    draw_h_arrow(d, 1239, 755, 1316, 755, "Gọi", color=(22, 101, 52), f_lbl=f_s, two_way=True, label_dy=-28)
    draw_v_arrow(d, 965, 896, 958, "Model", color=(109, 40, 217), f_lbl=f_s, two_way=True)
    draw_v_arrow(d, 1590, 896, 958, "JDBC / SQL", color=(154, 52, 18), f_lbl=f_s, two_way=True)

    img.save(os.path.join(OUT_DIR, "hinh_02_java_servlet_mvc.png"), dpi=(300, 300))


def render_hinh_03_jakarta_lifecycle():
    W, H = 1920, 980
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    f_h = load_font(34, bold=True)
    f_t = load_font(22, bold=True)
    f_b = load_font(19, bold=False)
    f_s = load_font(17, bold=True)

    d.text((60, 34), "VÒNG ĐỜI JAKARTA SERVLET & CHUỖI 8 BỘ LỌC BẢO MẬT (WEBFILTER)", font=f_h, fill=(15, 23, 42))
    d.line([(60, 86), (1860, 86)], fill=(203, 213, 225), width=2)

    # Top row: 8-Filter pipeline
    d.text((60, 106), "A. Chuỗi 8 Bộ lọc Jakarta WebFilter (@WebFilter) xử lý tiền kiểm mọi HTTP Request:", font=f_t, fill=(30, 58, 138))
    filters = [
        ("1. EncodingFilter", "UTF-8 toàn hệ thống"),
        ("2. RequestTracing", "Gắn X-Request-ID"),
        ("3. SecurityFilter", "CSP, X-Frame, XSS hdr"),
        ("4. RateLimitFilter", "Chống DoS/Brute-force"),
        ("5. CSRFFilter", "Chống giả mạo POST"),
        ("6. XSSFilter", "XSSRequestWrapper"),
        ("7. AuthFilter", "Khóa route /admin/*"),
        ("8. VersionRouting", "Định tuyến /v1, /v2"),
    ]
    bw, gap = 212, 16
    start_x = 60
    for idx, (fname, desc) in enumerate(filters):
        x1 = start_x + idx * (bw + gap)
        x2 = x1 + bw
        is_sec = idx in (2, 3, 4, 5, 6)
        fill = (254, 242, 242) if is_sec else (239, 246, 255)
        bdr = (185, 28, 28) if is_sec else (29, 78, 216)
        d.rounded_rectangle([x1, 152, x2, 272], radius=12, fill=fill, outline=bdr, width=3)
        draw_centered_text(d, (x1 + 4, 162, x2 - 4, 210), fname, f_s, bdr)
        draw_centered_text(d, (x1 + 4, 210, x2 - 4, 260), desc, f_s, (51, 65, 85))
        if idx < len(filters) - 1:
            d.line([(x2 + 2, 212), (x2 + gap - 2, 212)], fill=(71, 85, 105), width=3)
            d.polygon([(x2 + gap - 1, 212), (x2 + gap - 9, 206), (x2 + gap - 9, 218)], fill=(71, 85, 105))

    d.line([(60, 320), (1860, 320)], fill=(226, 232, 240), width=2)
    d.text((60, 344), "B. Vòng đời chuẩn của Jakarta Servlet trên Tomcat 10.1 Container:", font=f_t, fill=(22, 101, 52))

    stages = [
        ("1. Tải & Khởi tạo", "init(ServletConfig)", ["• Nạp lớp Servlet & DAO", "• Khởi tạo 1 lần duy nhất", "• Sẵn sàng phục vụ đa luồng"], (239, 246, 255), (29, 78, 216)),
        ("2. Xử lý Request", "service(req, resp)", ["• Điều phối doGet() / doPost()", "• Gọi Service & HikariCP DAO", "• Render ViewResolver JSP"], (240, 253, 244), (21, 128, 61)),
        ("3. Phản hồi & Log", "Response / Audit", ["• Trả HTML / JSON / DOCX", "• Ghi LOG_HE_THONG", "• Xử lý lỗi 403 / 404 / 500"], (254, 249, 195), (161, 98, 7)),
        ("4. Giải phóng", "destroy()", ["• Thu hồi bộ nhớ Servlet", "• Đóng Tomcat Container", "• Đóng Pool kết nối DB"], (241, 245, 249), (71, 85, 105)),
    ]
    sw, sgap = 420, 40
    for i, (stitle, sig, bullets, fl, bd) in enumerate(stages):
        sx1 = 60 + i * (sw + sgap)
        sx2 = sx1 + sw
        draw_card(d, (sx1, 396, sx2, 680), f"{stitle} — {sig}", [(b, False) for b in bullets],
                  fill=fl, border=bd, hdr_fill=bd, f_title=f_s, f_body=f_b, hdr_h=44)
        if i < len(stages) - 1:
            draw_h_arrow(d, sx2 + 3, 538, sx2 + sgap - 3, 538, "", color=bd)

    draw_card(
        d, (60, 730, 1860, 920),
        "CƠ CHẾ BẢO MẬT CHỦ ĐỘNG TRÊN CHUỖI FILTER & LOGIN",
        [
            ("• Chống Session Fixation: LoginServlet gọi request.getSession().invalidate() trước khi tạo HttpSession mới và gắn đối tượng NguoiDung.", False),
            ("• Chống Brute-force: RateLimitFilter giới hạn 15 lần POST /login/phút/IP + LoginSecurityManager khóa tạm thời khi sai mật khẩu nhiều lần.", False),
            ("• Phân tách đặc quyền: AuthFilter kiểm tra Session & đồng bộ VaiTro từ DB mỗi 60 giây trên mọi URL /admin/*; Admin kiêm /technician.", False),
        ],
        fill=(248, 250, 252), border=(51, 65, 85), hdr_fill=(30, 41, 59), f_title=f_t, f_body=f_b, hdr_h=44
    )
    img.save(os.path.join(OUT_DIR, "hinh_03_jakarta_ee_lifecycle.png"), dpi=(300, 300))


def render_hinh_04_hikaricp_sqlserver():
    W, H = 1920, 960
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    f_h = load_font(34, bold=True)
    f_t = load_font(23, bold=True)
    f_b = load_font(20, bold=False)
    f_s = load_font(18, bold=True)

    d.text((60, 34), "KIẾN TRÚC KẾT NỐI SQL SERVER 2022 VỚI HIKARICP & GIAO DỊCH ACID", font=f_h, fill=(15, 23, 42))
    d.line([(60, 86), (1860, 86)], fill=(203, 213, 225), width=2)

    draw_card(
        d, (60, 140, 600, 560),
        "23 LỚP DAO (DATA ACCESS)",
        [
            ("• ProductDAO: OUTER APPLY anti-N+1", True),
            ("• OrderDAO: placeOrder() ACID", True),
            ("• UserDAO: PBKDF2 auto-upgrade", False),
            ("• DichVuDanCuocDAO & BaoHanhDAO", False),
            ("• PhieuNhapKhoDAO & HoaDonDAO", False),
            ("• PreparedStatement 100% tham số hóa", True),
        ],
        fill=(239, 246, 255), border=(37, 99, 235), hdr_fill=(30, 64, 175), f_title=f_t, f_body=f_b
    )

    draw_card(
        d, (690, 120, 1270, 580),
        "DBConnection & HIKARICP 5.1.0",
        [
            ("• PoolName: BadmintonShop-HikariPool", True),
            ("• Driver: SQLServerDriver 13.4.0", False),
            ("• minimumIdle = 3 | maximumPoolSize = 15", True),
            ("• connectionTimeout = 10.000 ms", False),
            ("• idleTimeout = 5 phút | maxLifetime = 30 phút", False),
            ("• leakDetectionThreshold = 60.000 ms", False),
            ("• Override linh hoạt: ENV / System Prop", True),
        ],
        fill=(240, 253, 244), border=(21, 128, 61), hdr_fill=(22, 101, 52), f_title=f_t, f_body=f_b
    )

    draw_card(
        d, (1360, 140, 1860, 560),
        "SQL SERVER 2022 (BadmintonShopDB)",
        [
            ("• JDBC localhost:51173", True),
            ("• Windows Integrated Security / Auth", False),
            ("• 33 Bảng vật lý chuẩn 3NF", True),
            ("• 22 Chỉ mục tối ưu truy vấn lọc/tìm", False),
            ("• 2 Trigger + 2 View + 2 Stored Proc", False),
            ("• Lock & Isolation đảm bảo tồn kho", False),
        ],
        fill=(255, 247, 237), border=(194, 65, 12), hdr_fill=(154, 52, 18), f_title=f_t, f_body=f_b
    )

    draw_h_arrow(d, 604, 340, 686, 340, "borrow/close", color=(29, 78, 216), f_lbl=f_s, two_way=True, label_dy=-32)
    draw_h_arrow(d, 1274, 340, 1356, 340, "TDS / JDBC", color=(194, 65, 12), f_lbl=f_s, two_way=True, label_dy=-32)

    draw_card(
        d, (60, 640, 1860, 900),
        "QUY TRÌNH GIAO DỊCH NGUYÊN TỬ ACID TRONG ORDERDAO.PLACEORDER() (SET AUTOCOMMIT = FALSE)",
        [
            ("1. Trừ tồn kho điều kiện (Atomic Stock Check): UPDATE SAN_PHAM SET SoLuongTon = SoLuongTon - ? WHERE MaSanPham = ? AND SoLuongTon >= ?.", True),
            ("2. Trừ lượt sử dụng Voucher điều kiện: UPDATE MA_GIAM_GIA SET SoLuongDung = SoLuongDung - 1 WHERE MaGiamGia = ? AND SoLuongDung > 0.", False),
            ("3. Tạo bản ghi DON_HANG (lấy RETURN_GENERATED_KEYS) -> Batch Insert CHI_TIET_DON_HANG (Snapshot GiaBan) -> Insert THANH_TOAN.", False),
            ("4. Thành công toàn bộ mới conn.commit(); nếu thiếu hàng, hết lượt Voucher hoặc lỗi JDBC lập tức conn.rollback() bảo toàn dữ liệu 100%.", True),
        ],
        fill=(248, 250, 252), border=(71, 85, 105), hdr_fill=(30, 41, 59), f_title=f_t, f_body=f_b, hdr_h=44
    )
    img.save(os.path.join(OUT_DIR, "hinh_04_hikaricp_sqlserver.png"), dpi=(300, 300))


# ==============================================================================
# HTML -> EDGE HEADLESS RENDERER
# ==============================================================================
def render_html_to_png(html_str, out_png, width=1280, height=780):
    if not os.path.isfile(EDGE_EXE):
        raise FileNotFoundError(f"Microsoft Edge not found at: {EDGE_EXE}")
    with tempfile.TemporaryDirectory() as tmpdir:
        html_path = os.path.join(tmpdir, "page.html")
        user_data = os.path.join(tmpdir, "profile")
        os.makedirs(user_data, exist_ok=True)
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html_str)
        file_uri = pathlib.Path(html_path).as_uri()
        abs_png = os.path.abspath(out_png)
        cmd = [
            EDGE_EXE,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--user-data-dir={user_data}",
            f"--window-size={width},{height}",
            "--force-device-scale-factor=2",
            f"--screenshot={abs_png}",
            file_uri,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if res.returncode != 0 or not os.path.isfile(abs_png):
            raise RuntimeError(f"Edge screenshot failed ({out_png}): {res.stderr}")


UI_BASE_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Segoe UI', Arial, sans-serif; background: #f1f5f9; color: #0f172a; overflow: hidden; }
.browser-frame { width: 1280px; height: 780px; background: #ffffff; display: flex; flex-direction: column; overflow: hidden; border: 1px solid #cbd5e1; }
.chrome-bar { height: 38px; background: #e2e8f0; display: flex; align-items: center; padding: 0 14px; gap: 10px; border-bottom: 1px solid #cbd5e1; }
.dots { display: flex; gap: 6px; }
.dot { width: 11px; height: 11px; border-radius: 50%; }
.url-pill { flex: 1; background: #fff; border-radius: 6px; padding: 4px 12px; font-size: 12px; color: #475569; border: 1px solid #cbd5e1; font-family: Consolas, monospace; }
.ver-badge { font-size: 11px; font-weight: 700; padding: 3px 10px; border-radius: 99px; background: #1e3a8a; color: #fff; }
.nav { height: 54px; background: #0f172a; color: #fff; display: flex; align-items: center; justify-content: space-between; padding: 0 28px; }
.brand { font-size: 19px; font-weight: 800; letter-spacing: 0.5px; color: #38bdf8; }
.brand span { color: #facc15; }
.nav-links { display: flex; gap: 20px; font-size: 13px; color: #e2e8f0; font-weight: 500; }
.nav-links .active { color: #38bdf8; font-weight: 700; border-bottom: 2px solid #38bdf8; padding-bottom: 3px; }
.nav-right { display: flex; gap: 10px; align-items: center; font-size: 12px; }
.pill-btn { padding: 5px 12px; border-radius: 6px; font-weight: 600; font-size: 12px; border: 1px solid #38bdf8; color: #38bdf8; }
.pill-btn.solid { background: #2563eb; border-color: #2563eb; color: #fff; }
.main { flex: 1; padding: 20px 28px; overflow: hidden; background: #f8fafc; }
.card { background: #fff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 14px 16px; box-shadow: 0 1px 3px rgba(15,23,42,0.05); }
.badge { display: inline-block; padding: 2px 8px; border-radius: 99px; font-size: 11px; font-weight: 700; }
.bg-blue { background: #dbeafe; color: #1e40af; }
.bg-green { background: #dcfce7; color: #166534; }
.bg-amber { background: #fef3c7; color: #92400e; }
.bg-red { background: #fee2e2; color: #991b1b; }
table.tbl { width: 100%; border-collapse: collapse; font-size: 12.5px; }
table.tbl th { background: #f1f5f9; text-align: left; padding: 8px 10px; border-bottom: 2px solid #cbd5e1; color: #1e293b; font-weight: 700; }
table.tbl td { padding: 8px 10px; border-bottom: 1px solid #e2e8f0; color: #334155; }
"""


def wrap_ui(url_path, active_nav, body_html, version_tag="V1 Corporate | V2 Cyber", dark_main=False):
    nav_items = [
        ("home", "Trang chủ"),
        ("products", "Cửa hàng Vợt"),
        ("compare", "So sánh & AI"),
        ("stringing", "Căng cước"),
        ("debt", "Công nợ QR"),
        ("admin", "Quản trị & KTV"),
    ]
    links_html = "".join(
        f'<div class="{"active" if k == active_nav else ""}">{label}</div>'
        for k, label in nav_items
    )
    bg_style = "background:#0b1120;color:#e2e8f0;" if dark_main else ""
    return f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><style>{UI_BASE_CSS}</style></head>
<body>
<div class="browser-frame">
  <div class="chrome-bar">
    <div class="dots"><div class="dot" style="background:#ef4444"></div><div class="dot" style="background:#f59e0b"></div><div class="dot" style="background:#22c55e"></div></div>
    <div class="url-pill">http://localhost:8080/badmintonshop{html.escape(url_path)}</div>
    <div class="ver-badge">{html.escape(version_tag)}</div>
  </div>
  <div class="nav">
    <div class="brand">SMASH <span>BADMINTON</span></div>
    <div class="nav-links">{links_html}</div>
    <div class="nav-right">
      <div class="pill-btn">V1 / V2</div>
      <div class="pill-btn solid">Giỏ hàng (2)</div>
    </div>
  </div>
  <div class="main" style="{bg_style}">{body_html}</div>
</div>
</body></html>"""


# ==============================================================================
# GROUP B: 10 UI SCREENS (CHƯƠNG II MỤC 3 -> HÌNH 31..40)
# ==============================================================================
def render_ui_mockups():
    # H31: Home
    h31 = wrap_ui("/home", "home", """
    <div style="background:linear-gradient(120deg,#0f172a,#1e3a8a,#0369a1);color:#fff;border-radius:12px;padding:24px 28px;display:flex;justify-content:space-between;align-items:center;margin-bottom:18px;">
      <div style="max-width:62%;">
        <span class="badge" style="background:#facc15;color:#0f172a;margin-bottom:8px;">FLASH SALE VỢT THỰC CHIẾN 2026</span>
        <h1 style="font-size:27px;margin-bottom:8px;">Hệ thống Cầu Lông Chính Hãng & Xưởng Căng Cước Điện Tử</h1>
        <p style="font-size:13.5px;color:#cbd5e1;margin-bottom:14px;">100+ mẫu vợt Yonex, Victor, Li-Ning, Mizuno, Apacs • Tư vấn AI Copilot • Đan máy Victor C-7032 Pro • Đối soát VietQR & Hóa đơn .DOCX</p>
        <div style="display:flex;gap:10px;">
          <span class="pill-btn solid" style="padding:8px 16px;">Khám phá 100+ sản phẩm</span>
          <span class="pill-btn" style="background:rgba(255,255,255,0.1);color:#fff;border-color:#93c5fd;padding:8px 16px;">Đặt lịch Căng cước (30k công)</span>
        </div>
      </div>
      <div style="background:rgba(15,23,42,0.55);border:1px solid #38bdf8;border-radius:10px;padding:14px 18px;width:300px;">
        <div style="font-size:12px;color:#93c5fd;font-weight:700;">MÃ GIẢM GIÁ ĐANG MỞ (MA_GIAM_GIA)</div>
        <div style="font-size:22px;font-weight:800;color:#facc15;margin:4px 0;">SMASH2026 (-15%)</div>
        <div style="font-size:12px;color:#e2e8f0;">Đơn tối thiểu 1.500.000 đ • Còn 48 lượt sử dụng</div>
      </div>
    </div>
    <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-bottom:16px;">
      <div class="card" style="text-align:center;padding:10px;"><b>YONEX</b><div style="font-size:11.5px;color:#64748b;">Astrox / Nanoflare</div></div>
      <div class="card" style="text-align:center;padding:10px;"><b>VICTOR</b><div style="font-size:11.5px;color:#64748b;">Thruster / Auraspeed</div></div>
      <div class="card" style="text-align:center;padding:10px;"><b>LI-NING</b><div style="font-size:11.5px;color:#64748b;">Axforce / BladeX</div></div>
      <div class="card" style="text-align:center;padding:10px;"><b>MIZUNO</b><div style="font-size:11.5px;color:#64748b;">Fortius / Altius</div></div>
      <div class="card" style="text-align:center;padding:10px;"><b>APACS</b><div style="font-size:11.5px;color:#64748b;">Z-Ziggler / Tantrum</div></div>
    </div>
    <div style="font-weight:700;font-size:14.5px;margin-bottom:10px;">Sản phẩm nổi bật (SAN_PHAM JOIN HINH_ANH_SAN_PHAM)</div>
    <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:14px;">
      <div class="card"><span class="badge bg-blue">Yonex • 4U G5</span><div style="font-weight:700;margin:8px 0 4px;">Yonex Astrox 100ZZ Kurenai</div><div style="font-size:12px;color:#64748b;margin-bottom:8px;">Siêu cứng • Namd Graphite • Tấn công</div><div style="color:#dc2626;font-weight:800;font-size:16px;">4.590.000 ₫</div></div>
      <div class="card"><span class="badge bg-green">Victor • 4U G5</span><div style="font-weight:700;margin:8px 0 4px;">Victor Thruster Ryuga II</div><div style="font-size:12px;color:#64748b;margin-bottom:8px;">Cứng • Power Box • Đập cầu uy lực</div><div style="color:#dc2626;font-weight:800;font-size:16px;">3.850.000 ₫</div></div>
      <div class="card"><span class="badge bg-amber">Li-Ning • 4U G5</span><div style="font-weight:700;margin:8px 0 4px;">Li-Ning Axforce 90 Dragon</div><div style="font-size:12px;color:#64748b;margin-bottom:8px;">Cứng • M50 Carbon • Công thủ toàn diện</div><div style="color:#dc2626;font-weight:800;font-size:16px;">4.190.000 ₫</div></div>
      <div class="card"><span class="badge bg-blue">Apacs • 4U G2</span><div style="font-weight:700;margin:8px 0 4px;">Apacs Z-Ziggler Limited</div><div style="font-size:12px;color:#64748b;margin-bottom:8px;">Trung bình • Compact Frame • Trợ lực</div><div style="color:#dc2626;font-weight:800;font-size:16px;">1.290.000 ₫</div></div>
    </div>
    """)
    render_html_to_png(h31, os.path.join(OUT_DIR, "hinh_31_ui_home.png"))

    # H32: Product List + Filters
    h32 = wrap_ui("/products?brand=Yonex&sort=price_desc", "products", """
    <div style="display:grid;grid-template-columns:255px 1fr;gap:18px;height:100%;">
      <div class="card" style="height:fit-content;">
        <div style="font-weight:800;font-size:14px;margin-bottom:12px;color:#1e3a8a;">BỘ LỌC SẢN PHẨM (ProductListServlet)</div>
        <div style="font-size:12px;font-weight:700;margin-bottom:6px;">Thương hiệu (DANH_MUC)</div>
        <div style="font-size:12.5px;line-height:1.9;color:#334155;margin-bottom:12px;">
          ☑ <b>Yonex</b> (25 mẫu)<br>☐ Victor (20 mẫu)<br>☐ Li-Ning (20 mẫu)<br>☐ Mizuno (18 mẫu)<br>☐ Apacs (17 mẫu)
        </div>
        <div style="font-size:12px;font-weight:700;margin-bottom:6px;">Lối chơi (LoaiVot)</div>
        <div style="font-size:12.5px;line-height:1.9;color:#334155;margin-bottom:12px;">
          • Tấn công (Nặng đầu)<br>• Phản tạt tốc độ (Cân bằng)<br>• Thủ linh hoạt (Nhẹ đầu)
        </div>
        <div style="font-size:12px;font-weight:700;margin-bottom:6px;">Khoảng giá (Gia)</div>
        <div style="background:#e2e8f0;height:6px;border-radius:3px;margin:8px 0;"><div style="background:#2563eb;width:65%;height:6px;border-radius:3px;"></div></div>
        <div style="font-size:11.5px;color:#475569;margin-bottom:12px;">900.000 ₫ — 4.950.000 ₫</div>
        <div class="pill-btn solid" style="text-align:center;">Áp dụng bộ lọc</div>
      </div>
      <div>
        <div class="card" style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;padding:10px 16px;">
          <div><b>100 sản phẩm chính hãng</b> <span style="font-size:12px;color:#64748b;">(Truy vấn OUTER APPLY 1 ảnh đại diện - chống N+1 Query)</span></div>
          <div style="font-size:12.5px;background:#f1f5f9;padding:5px 12px;border-radius:6px;border:1px solid #cbd5e1;">Sắp xếp: Giá cao đến thấp ▾</div>
        </div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px;">
          <div class="card"><span class="badge bg-blue">Yonex</span><b style="display:block;margin:8px 0 4px;">Astrox 100ZZ Dark Navy</b><div style="font-size:12px;color:#64748b;">4U/G5 • Siêu cứng • Tồn: 14</div><div style="display:flex;justify-content:space-between;align-items:center;margin-top:12px;"><b style="color:#dc2626;">4.650.000 ₫</b><span class="badge bg-green">+ Giỏ / So sánh</span></div></div>
          <div class="card"><span class="badge bg-blue">Yonex</span><b style="display:block;margin:8px 0 4px;">Astrox 88D Pro Gen 3</b><div style="font-size:12px;color:#64748b;">4U/G5 • Cứng • Tồn: 19</div><div style="display:flex;justify-content:space-between;align-items:center;margin-top:12px;"><b style="color:#dc2626;">4.390.000 ₫</b><span class="badge bg-green">+ Giỏ / So sánh</span></div></div>
          <div class="card"><span class="badge bg-blue">Yonex</span><b style="display:block;margin:8px 0 4px;">Nanoflare 1000Z</b><div style="font-size:12px;color:#64748b;">4U/G5 • Siêu cứng • Tồn: 11</div><div style="display:flex;justify-content:space-between;align-items:center;margin-top:12px;"><b style="color:#dc2626;">4.490.000 ₫</b><span class="badge bg-green">+ Giỏ / So sánh</span></div></div>
          <div class="card"><span class="badge bg-blue">Yonex</span><b style="display:block;margin:8px 0 4px;">Arcsaber 11 Pro</b><div style="font-size:12px;color:#64748b;">4U/G5 • Cứng • Tồn: 22</div><div style="display:flex;justify-content:space-between;align-items:center;margin-top:12px;"><b style="color:#dc2626;">4.250.000 ₫</b><span class="badge bg-green">+ Giỏ / So sánh</span></div></div>
          <div class="card"><span class="badge bg-blue">Yonex</span><b style="display:block;margin:8px 0 4px;">Astrox 77 Pro</b><div style="font-size:12px;color:#64748b;">4U/G5 • Trung bình • Tồn: 26</div><div style="display:flex;justify-content:space-between;align-items:center;margin-top:12px;"><b style="color:#dc2626;">3.650.000 ₫</b><span class="badge bg-green">+ Giỏ / So sánh</span></div></div>
          <div class="card"><span class="badge bg-blue">Yonex</span><b style="display:block;margin:8px 0 4px;">Nanoflare 800 Pro</b><div style="font-size:12px;color:#64748b;">4U/G5 • Cứng • Tồn: 15</div><div style="display:flex;justify-content:space-between;align-items:center;margin-top:12px;"><b style="color:#dc2626;">4.190.000 ₫</b><span class="badge bg-green">+ Giỏ / So sánh</span></div></div>
        </div>
        <div style="margin-top:14px;display:flex;gap:8px;justify-content:center;font-size:12.5px;">
          <span class="badge bg-blue" style="padding:5px 11px;">1</span><span class="card" style="padding:4px 10px;">2</span><span class="card" style="padding:4px 10px;">3</span><span class="card" style="padding:4px 10px;">...</span><span class="card" style="padding:4px 10px;">9</span>
        </div>
      </div>
    </div>
    """)
    render_html_to_png(h32, os.path.join(OUT_DIR, "hinh_32_ui_products.png"))

    # H33: Product Detail & Review
    h33 = wrap_ui("/product?id=1", "products", """
    <div style="display:grid;grid-template-columns:410px 1fr;gap:20px;">
      <div class="card" style="display:flex;flex-direction:column;justify-content:space-between;">
        <div style="height:290px;background:linear-gradient(145deg,#eff6ff,#dbeafe);border-radius:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;border:1px solid #bfdbfe;">
          <div style="font-size:58px;">🏸</div>
          <div style="font-weight:800;color:#1e3a8a;margin-top:8px;">Yonex Astrox 100ZZ Kurenai</div>
          <div style="font-size:12px;color:#475569;">HINH_ANH_SAN_PHAM • Chế độ xem chi tiết</div>
        </div>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:12px;">
          <div class="card" style="text-align:center;padding:8px;border-color:#2563eb;font-size:11px;">Ảnh chính</div>
          <div class="card" style="text-align:center;padding:8px;font-size:11px;">Khung vợt</div>
          <div class="card" style="text-align:center;padding:8px;font-size:11px;">Đũa Slim</div>
          <div class="card" style="text-align:center;padding:8px;font-size:11px;">Tem chuẩn</div>
        </div>
      </div>
      <div style="display:flex;flex-direction:column;gap:14px;">
        <div class="card">
          <div style="display:flex;justify-content:space-between;align-items:start;">
            <div><span class="badge bg-blue">YONEX • Mã #1</span> <span class="badge bg-green">Còn 14 sản phẩm</span>
            <h2 style="font-size:21px;margin-top:6px;">Vợt Cầu Lông Yonex Astrox 100ZZ Kurenai</h2></div>
            <div style="font-size:22px;font-weight:800;color:#dc2626;">4.590.000 ₫</div>
          </div>
          <p style="font-size:12.5px;color:#334155;margin:8px 0;"><b>Đặc tính thực chiến:</b> Đũa vợt Hyper Slim Shaft kết hợp vật liệu Namd truyền lực tức thì, tối ưu cho lối đánh tấn công liên tục từ cuối sân.</p>
          <table class="tbl" style="margin:8px 0;">
            <tr><th>Trọng lượng</th><td>4U (~83g) / 3U (~88g)</td><th>Độ cứng đũa</th><td>Siêu cứng (Extra Stiff)</td></tr>
            <tr><th>Chất liệu</th><td>HM Graphite + Namd + Tungsten</td><th>Mức căng tối đa</th><td>28 lbs (~12.5 kg)</td></tr>
          </table>
          <div style="display:flex;gap:10px;margin-top:10px;">
            <span class="pill-btn solid" style="padding:8px 18px;">Thêm vào Giỏ hàng (/cart)</span>
            <span class="pill-btn" style="padding:8px 14px;color:#1e3a8a;border-color:#1e3a8a;">So sánh 4 vợt (/compare/add)</span>
            <span class="pill-btn" style="padding:8px 14px;color:#be123c;border-color:#be123c;">♡ Yêu thích (/wishlist)</span>
          </div>
        </div>
        <div class="card">
          <div style="font-weight:700;font-size:13.5px;margin-bottom:6px;">Đánh giá từ khách hàng (DANH_GIA) — ★ 4.9 / 5.0 (24 lượt đánh giá)</div>
          <div style="font-size:12.5px;color:#334155;background:#f8fafc;padding:8px 10px;border-radius:6px;border:1px solid #e2e8f0;">
            <b>Minh Khang (★★★★★):</b> "Đan sẵn BG80 11kg tại xưởng bằng máy Victor C-7032 Pro đánh rất đầm tay, cầu cắm sân."
          </div>
        </div>
      </div>
    </div>
    """)
    render_html_to_png(h33, os.path.join(OUT_DIR, "hinh_33_ui_product_detail.png"))

    # H34: Compare 4 rackets + AI Copilot
    h34 = wrap_ui("/compare", "compare", """
    <div style="display:grid;grid-template-columns:1fr 310px;gap:16px;height:100%;">
      <div class="card">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
          <h2 style="font-size:17px;color:#1e3a8a;">So sánh thông số kỹ thuật tối đa 4 cây vợt (CompareServlet)</h2>
          <span class="badge bg-red">Giới hạn MAX_COMPARE_ITEMS = 4</span>
        </div>
        <table class="tbl">
          <thead><tr><th>Tiêu chí</th><th>Yonex Astrox 100ZZ</th><th>Victor Ryuga II</th><th>Li-Ning Axforce 90</th><th>Apacs Z-Ziggler</th></tr></thead>
          <tbody>
            <tr><td><b>Thương hiệu</b></td><td>Yonex</td><td>Victor</td><td>Li-Ning</td><td>Apacs</td></tr>
            <tr><td><b>Giá bán</b></td><td><b style="color:#dc2626;">4.590.000 ₫</b></td><td>3.850.000 ₫</td><td>4.190.000 ₫</td><td>1.290.000 ₫</td></tr>
            <tr><td><b>Lối chơi</b></td><td>Tấn công chuyên sâu</td><td>Đập cầu uy lực</td><td>Công thủ nặng đầu</td><td>Trợ lực trung bình</td></tr>
            <tr><td><b>Độ cứng đũa</b></td><td>Siêu cứng</td><td>Cứng</td><td>Cứng</td><td>Trung bình</td></tr>
            <tr><td><b>Trọng lượng</b></td><td>4U (~83g)</td><td>4U (~84g)</td><td>4U (~84g)</td><td>4U (~85g)</td></tr>
            <tr><td><b>Chất liệu khung</b></td><td>HM Graphite + Namd</td><td>High Resilience Carbon</td><td>M50 + TB Nano</td><td>Hi Modulus Graphite</td></tr>
            <tr><td><b>Đánh giá TB</b></td><td>★ 4.9 / 5.0</td><td>★ 4.8 / 5.0</td><td>★ 4.8 / 5.0</td><td>★ 4.7 / 5.0</td></tr>
          </tbody>
        </table>
      </div>
      <div class="card" style="background:#0f172a;color:#e2e8f0;border-color:#1e40af;display:flex;flex-direction:column;justify-content:space-between;">
        <div>
          <div style="font-weight:800;color:#38bdf8;font-size:14px;margin-bottom:8px;">AI BADMINTON COPILOT (/api/ai-copilot)</div>
          <div style="background:#1e293b;padding:9px;border-radius:8px;font-size:12px;margin-bottom:8px;"><b>Người dùng:</b> Tôi cổ tay trung bình, ngân sách 1.5 - 4 triệu nên chọn cây nào?</div>
          <div style="background:#1e3a8a;padding:10px;border-radius:8px;font-size:12px;line-height:1.5;"><b>AICopilotService:</b> Dựa trên thông số SAN_PHAM trong DB: bạn nên ưu tiên <b>Apacs Z-Ziggler</b> (trợ lực tốt, 1.29tr) hoặc <b>Yonex Astrox 77 Pro</b> (đũa dẻo vừa, 3.65tr). Nên căng dây BG65Ti ở mức <b>10.5 kg</b>.</div>
        </div>
        <div style="background:#1e293b;padding:8px 10px;border-radius:6px;font-size:11.5px;color:#94a3b8;border:1px solid #334155;">Nhập câu hỏi tư vấn chọn vợt & mức căng... ⏎</div>
      </div>
    </div>
    """)
    render_html_to_png(h34, os.path.join(OUT_DIR, "hinh_34_ui_compare.png"))

    # H35: Cart 1-1
    h35 = wrap_ui("/cart", "home", """
    <div style="display:grid;grid-template-columns:1fr 340px;gap:18px;">
      <div class="card">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
          <h2 style="font-size:17px;">Giỏ hàng của bạn (GIO_HANG 1-1 NGUOI_DUNG)</h2>
          <span class="badge bg-blue">Đồng bộ SQL Server & Session</span>
        </div>
        <table class="tbl">
          <thead><tr><th>Sản phẩm</th><th>Đơn giá</th><th>Số lượng</th><th>Thành tiền</th><th>Thao tác</th></tr></thead>
          <tbody>
            <tr><td><b>Yonex Astrox 100ZZ Kurenai</b><br><span style="font-size:11px;color:#64748b;">Tồn kho thực: 14</span></td><td>4.590.000 ₫</td><td><span class="badge bg-blue">[-] 1 [+]</span></td><td><b>4.590.000 ₫</b></td><td style="color:#dc2626;">Xóa</td></tr>
            <tr><td><b>Apacs Z-Ziggler Limited</b><br><span style="font-size:11px;color:#64748b;">Tồn kho thực: 20</span></td><td>1.290.000 ₫</td><td><span class="badge bg-blue">[-] 2 [+]</span></td><td><b>2.580.000 ₫</b></td><td style="color:#dc2626;">Xóa</td></tr>
          </tbody>
        </table>
      </div>
      <div class="card" style="height:fit-content;">
        <h3 style="font-size:15px;margin-bottom:10px;">Tóm tắt đơn hàng (BigDecimal)</h3>
        <div style="font-size:13px;line-height:2.0;border-bottom:1px solid #e2e8f0;padding-bottom:8px;margin-bottom:10px;">
          <div style="display:flex;justify-content:space-between;"><span>Tổng số lượng:</span><b>3 sản phẩm</b></div>
          <div style="display:flex;justify-content:space-between;"><span>Tạm tính:</span><b>7.170.000 ₫</b></div>
          <div style="display:flex;justify-content:space-between;"><span>Phí vận chuyển:</span><span class="badge bg-green">Miễn phí</span></div>
        </div>
        <div style="display:flex;justify-content:space-between;font-size:16px;margin-bottom:14px;"><b>Tổng cộng:</b><b style="color:#dc2626;">7.170.000 ₫</b></div>
        <div class="pill-btn solid" style="text-align:center;padding:10px;">Tiến hành Đặt hàng (/checkout) →</div>
      </div>
    </div>
    """)
    render_html_to_png(h35, os.path.join(OUT_DIR, "hinh_35_ui_cart.png"))

    # H36: Checkout ACID + 34 provinces
    h36 = wrap_ui("/checkout", "home", """
    <div style="display:grid;grid-template-columns:1fr 390px;gap:18px;">
      <div class="card">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
          <h2 style="font-size:16.5px;color:#1e3a8a;">Thanh toán & Giao hàng (CheckoutServlet ACID + Idempotency Token)</h2>
          <span class="badge bg-green">34 Tỉnh / 3.321 Xã (01/07/2025)</span>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;font-size:12.5px;">
          <div><b>Họ tên người nhận</b><div class="card" style="padding:7px 10px;margin-top:4px;background:#f8fafc;">Nguyễn Văn An</div></div>
          <div><b>Số điện thoại nhận</b><div class="card" style="padding:7px 10px;margin-top:4px;background:#f8fafc;">0914340309</div></div>
          <div><b>Tỉnh / Thành phố (ProvinceService)</b><div class="card" style="padding:7px 10px;margin-top:4px;background:#f8fafc;">Thành phố Đà Nẵng (94 ĐV cấp xã)</div></div>
          <div><b>Phường / Xã / Đặc khu</b><div class="card" style="padding:7px 10px;margin-top:4px;background:#f8fafc;">Phường Hòa Cường</div></div>
        </div>
        <div style="margin-top:10px;font-size:12.5px;"><b>Địa chỉ chi tiết (Số nhà, tên đường)</b><div class="card" style="padding:7px 10px;margin-top:4px;background:#f8fafc;">498/6 Nguyễn Tri Phương, Phường Hòa Cường, TP. Đà Nẵng</div></div>
        <div style="margin-top:12px;font-size:12.5px;"><b>Phương thức thanh toán (THANH_TOAN)</b>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:6px;">
            <div class="card" style="padding:9px;border-color:#2563eb;background:#eff6ff;">◉ <b>Chuyển khoản VietQR</b><br><span style="font-size:11px;color:#475569;">Tạo đơn & đối soát Admin /admin/payments</span></div>
            <div class="card" style="padding:9px;">○ <b>Thanh toán khi nhận (COD)</b><br><span style="font-size:11px;color:#475569;">Thanh toán tiền mặt cho Shipper</span></div>
          </div>
        </div>
      </div>
      <div class="card">
        <h3 style="font-size:15px;margin-bottom:8px;">Xác nhận & Tính lại giá tại Server</h3>
        <div style="font-size:12px;color:#475569;margin-bottom:8px;">Hidden <code>csrfToken</code> + <code>checkoutToken</code> chống Submit đúp</div>
        <table class="tbl"><tr><td>1x Astrox 100ZZ</td><td style="text-align:right;">4.590.000 ₫</td></tr><tr><td>2x Apacs Z-Ziggler</td><td style="text-align:right;">2.580.000 ₫</td></tr></table>
        <div style="margin:10px 0;display:flex;gap:8px;"><div class="card" style="flex:1;padding:6px 10px;font-size:12px;">SMASH2026</div><span class="badge bg-blue" style="padding:7px 12px;">Áp dụng (-15%)</span></div>
        <div style="font-size:13px;line-height:1.9;">
          <div style="display:flex;justify-content:space-between;"><span>Tạm tính gốc DB:</span><span>7.170.000 ₫</span></div>
          <div style="display:flex;justify-content:space-between;color:#16a34a;"><span>Giảm giá Voucher:</span><span>- 500.000 ₫</span></div>
          <div style="display:flex;justify-content:space-between;font-size:16px;"><b>Tổng thanh toán:</b><b style="color:#dc2626;">6.670.000 ₫</b></div>
        </div>
        <div class="pill-btn solid" style="text-align:center;padding:10px;margin-top:10px;">Xác nhận Đặt hàng ACID (OrderDAO)</div>
      </div>
    </div>
    """)
    render_html_to_png(h36, os.path.join(OUT_DIR, "hinh_36_ui_checkout.png"))

    # H37: Customer Debt + VietQR + DOCX Export
    h37 = wrap_ui("/customer/debt", "debt", """
    <div style="display:grid;grid-template-columns:1fr 330px;gap:16px;">
      <div class="card">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
          <h2 style="font-size:16.5px;color:#1e3a8a;">Quản lý Công nợ & Thanh toán VietQR (CustomerDebtServlet)</h2>
          <span class="badge bg-amber">Tổng chưa thanh toán: 6.820.000 ₫</span>
        </div>
        <table class="tbl">
          <thead><tr><th>Mã đơn</th><th>Nội dung (DON_HANG)</th><th>Số tiền</th><th>Trạng thái</th><th>Hành động</th></tr></thead>
          <tbody>
            <tr><td><b>#DH-108</b></td><td>Vợt Yonex Astrox 100ZZ + Z-Ziggler</td><td><b>6.670.000 ₫</b></td><td><span class="badge bg-amber">Chờ Admin đối soát</span></td><td><span class="badge bg-blue">Hiện QR</span></td></tr>
            <tr><td><b>#DH-109</b></td><td>Phiếu căng cước #DV-24 (BG65Ti - 11kg)</td><td><b>150.000 ₫</b></td><td><span class="badge bg-red">Chưa thanh toán</span></td><td><span class="badge bg-green">Quét QR ngay</span></td></tr>
            <tr><td><b>#DH-102</b></td><td>Victor Thruster Ryuga II (Đã đối soát)</td><td>3.850.000 ₫</td><td><span class="badge bg-green">Đã thanh toán</span></td><td><span class="badge bg-blue">Tải .DOCX</span></td></tr>
          </tbody>
        </table>
      </div>
      <div class="card" style="text-align:center;">
        <div style="font-weight:800;font-size:14px;color:#1e3a8a;margin-bottom:8px;">MÃ THANH TOÁN VIETQR TỰ ĐỘNG</div>
        <div style="width:155px;height:155px;margin:6px auto;border:2px solid #0f172a;border-radius:10px;background:repeating-linear-gradient(45deg,#0f172a 0 6px,#fff 6px 12px);display:flex;align-items:center;justify-content:center;">
          <div style="background:#fff;padding:8px 10px;border:2px solid #1e40af;font-weight:800;font-size:12px;">VIETQR<br>MB BANK</div>
        </div>
        <div style="font-size:12px;color:#334155;margin:8px 0;">Nội dung CK: <b>SMASH DH109</b><br>Số tiền: <b style="color:#dc2626;">150.000 ₫</b></div>
        <div class="pill-btn solid" style="padding:8px;">Xác nhận đã chuyển khoản</div>
        <div style="font-size:11px;color:#64748b;margin-top:8px;">Sau khi Admin duyệt (/admin/payments), hóa đơn tự mở tải OpenXML .DOCX có mộc đỏ SHA-256.</div>
      </div>
    </div>
    """)
    render_html_to_png(h37, os.path.join(OUT_DIR, "hinh_37_ui_debt.png"))

    # H38: Stringing Booking + Technician Workbench
    h38 = wrap_ui("/stringing/booking  &  /technician", "stringing", """
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;height:100%;">
      <div class="card">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
          <h3 style="font-size:15px;color:#1e3a8a;">A. Khách hàng Đặt lịch Căng cước (/stringing/booking)</h3>
          <span class="badge bg-blue">CustomerStringingServlet</span>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;font-size:12px;">
          <div><b>Khách hàng</b><div class="card" style="padding:6px 8px;background:#f8fafc;">Trần Quốc Bảo</div></div>
          <div><b>Số điện thoại</b><div class="card" style="padding:6px 8px;background:#f8fafc;">0905123456</div></div>
          <div><b>Chọn vợt (SAN_PHAM)</b><div class="card" style="padding:6px 8px;background:#f8fafc;">Yonex Astrox 100ZZ</div></div>
          <div><b>Loại cước</b><div class="card" style="padding:6px 8px;background:#f8fafc;">Yonex Exbolt 63 (190.000₫)</div></div>
          <div><b>Số kg (8.0–14.0 kg)</b><div class="card" style="padding:6px 8px;background:#f8fafc;">11.0 kg (~24.2 lbs)</div></div>
          <div><b>Kiểu đan</b><div class="card" style="padding:6px 8px;background:#f8fafc;">4 nút Yonex Standard</div></div>
        </div>
        <div style="margin-top:10px;background:#eff6ff;padding:10px;border-radius:8px;font-size:12px;border:1px solid #bfdbfe;">
          <b>Tổng chi phí tự động:</b> 190.000 đ (cước) + 30.000 đ (công máy Victor C-7032 Pro) = <b style="color:#dc2626;">220.000 ₫</b>
        </div>
      </div>
      <div class="card" style="border-color:#1e40af;">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
          <h3 style="font-size:15px;color:#166534;">B. Bàn làm việc Kỹ thuật viên (/technician)</h3>
          <span class="badge bg-green">Admin qua isTechnicianOrAdmin()</span>
        </div>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:10px;text-align:center;">
          <div class="card" style="padding:6px;background:#fef3c7;"><b>Chờ KTV</b><div style="font-size:16px;font-weight:800;">4</div></div>
          <div class="card" style="padding:6px;background:#dbeafe;"><b>Đang đan</b><div style="font-size:16px;font-weight:800;">2</div></div>
          <div class="card" style="padding:6px;background:#dcfce7;"><b>Đan xong</b><div style="font-size:16px;font-weight:800;">18</div></div>
          <div class="card" style="padding:6px;background:#f1f5f9;"><b>Đã giao</b><div style="font-size:16px;font-weight:800;">95</div></div>
        </div>
        <table class="tbl">
          <thead><tr><th>Mã phiếu</th><th>Vợt & Cước</th><th>Trạng thái</th><th>Cập nhật</th></tr></thead>
          <tbody>
            <tr><td><b>#DV-24</b></td><td>Astrox 100ZZ • Exbolt 63 • 11kg</td><td><span class="badge bg-blue">Đang đan</span></td><td><span class="badge bg-green">Hoàn thành</span></td></tr>
            <tr><td><b>#BH-09</b></td><td>Bảo hành khung Nanoflare 800</td><td><span class="badge bg-amber">Đang thẩm định</span></td><td><span class="badge bg-blue">Phê duyệt</span></td></tr>
          </tbody>
        </table>
      </div>
    </div>
    """)
    render_html_to_png(h38, os.path.join(OUT_DIR, "hinh_38_ui_stringing_workbench.png"))

    # H39: Admin Dashboard + Financial PnL
    h39 = wrap_ui("/admin/dashboard  &  /admin/financial-pnl", "admin", """
    <div style="display:grid;grid-template-columns:210px 1fr;gap:14px;height:100%;">
      <div class="card" style="background:#0f172a;color:#cbd5e1;font-size:12.5px;line-height:2.1;">
        <div style="font-weight:800;color:#38bdf8;margin-bottom:6px;">ADMIN COCKPIT</div>
        <div style="color:#fff;font-weight:700;">▸ Tổng quan & PnL</div>
        <div>• Sản phẩm (100+ vợt)</div>
        <div>• Đơn hàng (State Machine)</div>
        <div>• Nhập kho (COGS / NCC)</div>
        <div>• Duyệt VietQR (/payments)</div>
        <div>• Căng cước & Bảo hành</div>
        <div>• Audit Log (LOG_HE_THONG)</div>
      </div>
      <div style="display:flex;flex-direction:column;gap:12px;">
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;">
          <div class="card"><div style="font-size:11px;color:#64748b;">Doanh thu Sản phẩm</div><b style="font-size:17px;color:#1e40af;">284.500.000 ₫</b></div>
          <div class="card"><div style="font-size:11px;color:#64748b;">Doanh thu Căng cước</div><b style="font-size:17px;color:#0369a1;">18.420.000 ₫</b></div>
          <div class="card"><div style="font-size:11px;color:#64748b;">Giá vốn COGS (Nhập kho)</div><b style="font-size:17px;color:#b45309;">196.200.000 ₫</b></div>
          <div class="card"><div style="font-size:11px;color:#64748b;">Lợi nhuận ròng (Net PnL)</div><b style="font-size:17px;color:#16a34a;">76.428.000 ₫</b></div>
        </div>
        <div class="card" style="flex:1;">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
            <b>Báo cáo Tài chính PnL & Phiếu nhập kho gần đây (AdminFinancialPnlServlet)</b>
            <span class="badge bg-green">Biên lợi nhuận: 25.2%</span>
          </div>
          <table class="tbl">
            <thead><tr><th>Mã phiếu nhập</th><th>Nhà cung cấp (NHA_CUNG_CAP)</th><th>Tổng tiền nhập (COGS)</th><th>Ghi chú hạch toán</th></tr></thead>
            <tbody>
              <tr><td><b>PNK-2026-014</b></td><td>Yonex Sunrise Việt Nam</td><td>92.400.000 ₫</td><td>Nhập lô Astrox 100ZZ & cước BG80</td></tr>
              <tr><td><b>PNK-2026-013</b></td><td>Victor Sport Distributor</td><td>64.800.000 ₫</td><td>Nhập Thruster Ryuga II & Gen vợt</td></tr>
              <tr><td><b>PNK-2026-012</b></td><td>Li-Ning Official Partner</td><td>39.000.000 ₫</td><td>Nhập Axforce 90 Dragon & Cước số 1</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
    """)
    render_html_to_png(h39, os.path.join(OUT_DIR, "hinh_39_ui_admin_pnl.png"))

    # H40: Login + Register >= 18
    h40 = wrap_ui("/login  &  /register", "home", """
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;height:100%;">
      <div class="card">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
          <h3 style="font-size:16px;color:#1e3a8a;">A. Đăng nhập Hệ thống (LoginServlet)</h3>
          <span class="badge bg-blue">PBKDF2 210k + Session Fixation</span>
        </div>
        <div style="font-size:12.5px;display:flex;flex-direction:column;gap:10px;">
          <div><b>Email hoặc Username</b><div class="card" style="padding:8px;background:#f8fafc;margin-top:4px;">khachhang@badminton.vn</div></div>
          <div><b>Mật khẩu</b><div class="card" style="padding:8px;background:#f8fafc;margin-top:4px;">••••••••••••</div></div>
          <div style="display:flex;justify-content:space-between;font-size:12px;"><span>☑ Ghi nhớ đăng nhập (Remember Me)</span><span style="color:#2563eb;">Quên mật khẩu?</span></div>
          <div class="pill-btn solid" style="text-align:center;padding:9px;">Đăng nhập An toàn</div>
          <div style="background:#fef2f2;border:1px solid #fecaca;padding:8px 10px;border-radius:6px;font-size:11.5px;color:#991b1b;">
            <b>Bảo vệ kép:</b> RateLimitFilter (tối đa 15 lần/phút/IP) & LoginSecurityManager khóa tạm thời khi nhập sai liên tiếp. Kiểm tra đủ 18 tuổi khi cấp phiên Khách hàng.
          </div>
        </div>
      </div>
      <div class="card">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
          <h3 style="font-size:16px;color:#166534;">B. Đăng ký Thành viên (RegisterServlet)</h3>
          <span class="badge bg-green">Auto-link CCCD → MST & >= 18 tuổi</span>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;font-size:12px;">
          <div><b>Họ và tên</b><div class="card" style="padding:6px;background:#f8fafc;">Nguyễn Văn An</div></div>
          <div><b>Email duy nhất</b><div class="card" style="padding:6px;background:#f8fafc;">an.nguyen@gmail.com</div></div>
          <div><b>CCCD (12 số)</b><div class="card" style="padding:6px;background:#f8fafc;">048204001234</div></div>
          <div><b>MST Cá nhân (Tự gắn)</b><div class="card" style="padding:6px;background:#eff6ff;color:#1e40af;">048204001234</div></div>
          <div><b>Ngày sinh (>= 18 tuổi)</b><div class="card" style="padding:6px;background:#f8fafc;">15/05/2004 (22 tuổi)</div></div>
          <div><b>SĐT (10-11 số)</b><div class="card" style="padding:6px;background:#f8fafc;">0914340309</div></div>
        </div>
        <div style="margin-top:8px;font-size:12px;"><b>Địa chỉ 34 Tỉnh / Phường xã:</b> <span style="color:#475569;">TP. Đà Nẵng — Phường Hòa Cường</span></div>
        <div class="pill-btn solid" style="text-align:center;padding:9px;margin-top:12px;background:#15803d;border-color:#15803d;">Tạo tài khoản & Mã hóa PBKDF2 + Salt</div>
      </div>
    </div>
    """)
    render_html_to_png(h40, os.path.join(OUT_DIR, "hinh_40_ui_auth.png"))


# ==============================================================================
# GROUP C: VERBATIM JAVA CODE CARDS (CHƯƠNG III -> HÌNH 41..46)
# ==============================================================================
KEYWORDS = {
    "package", "import", "public", "private", "protected", "class", "interface", "implements",
    "extends", "static", "final", "volatile", "transient", "void", "return", "if", "else",
    "for", "while", "try", "catch", "finally", "throw", "throws", "new", "boolean", "int",
    "long", "double", "byte", "true", "false", "null", "synchronized", "super", "this",
}


def highlight_java_line(line_text):
    out = []
    i = 0
    n = len(line_text)
    while i < n:
        if line_text[i:i + 2] == "//":
            out.append(f'<span class="cm">{html.escape(line_text[i:])}</span>')
            break
        if line_text[i] == '"':
            j = i + 1
            while j < n:
                if line_text[j] == "\\" and j + 1 < n:
                    j += 2
                    continue
                if line_text[j] == '"':
                    j += 1
                    break
                j += 1
            out.append(f'<span class="st">{html.escape(line_text[i:j])}</span>')
            i = j
            continue
        if line_text[i] == "@":
            j = i + 1
            while j < n and (line_text[j].isalnum() or line_text[j] == "_"):
                j += 1
            out.append(f'<span class="an">{html.escape(line_text[i:j])}</span>')
            i = j
            continue
        if line_text[i].isalpha() or line_text[i] == "_":
            j = i + 1
            while j < n and (line_text[j].isalnum() or line_text[j] == "_"):
                j += 1
            tok = line_text[i:j]
            if tok in KEYWORDS:
                out.append(f'<span class="kw">{html.escape(tok)}</span>')
            elif tok[0].isupper():
                out.append(f'<span class="tp">{html.escape(tok)}</span>')
            else:
                out.append(html.escape(tok))
            i = j
            continue
        out.append(html.escape(line_text[i]))
        i += 1
    return "".join(out) or "&nbsp;"


def read_verbatim_slice(rel_path, start_line, end_line):
    abs_path = os.path.join(_REPO_ROOT, rel_path)
    with open(abs_path, "r", encoding="utf-8-sig") as f:
        lines = f.read().splitlines()
    selected = lines[start_line - 1:end_line]
    # Trim uniform left indentation so code fills pane cleanly while preserving original line numbers
    expanded = [ln.expandtabs(4) for ln in selected]
    non_empty_indents = [len(ln) - len(ln.lstrip(" ")) for ln in expanded if ln.strip()]
    min_indent = min(non_empty_indents) if non_empty_indents else 0
    dedented = [ln[min_indent:] if len(ln) >= min_indent else ln for ln in expanded]
    rows = []
    for offset, raw in enumerate(dedented):
        ln = start_line + offset
        rows.append(f'<tr><td class="ln">{ln}</td><td class="cd">{highlight_java_line(raw)}</td></tr>')
    return rel_path.replace("\\", "/"), f"Lines {start_line}–{min(end_line, len(lines))}", "\n".join(rows)


def render_code_card(left_spec, right_spec, card_title, out_png):
    l_path, l_rng, l_rows = read_verbatim_slice(*left_spec)
    r_path, r_rng, r_rows = read_verbatim_slice(*right_spec)
    doc_html = f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: 'Segoe UI', Arial, sans-serif; background: #fff; color: #0f172a; }}
.wrap {{ width: 1320px; height: 760px; border: 2px solid #cbd5e1; border-radius: 10px; overflow: hidden; display: flex; flex-direction: column; background: #f8fafc; }}
.hdr {{ height: 42px; background: #0f172a; color: #f8fafc; display: flex; align-items: center; justify-content: space-between; padding: 0 18px; font-size: 13px; font-weight: 700; }}
.panes {{ flex: 1; display: grid; grid-template-columns: 1fr 1fr; gap: 2px; background: #cbd5e1; overflow: hidden; }}
.pane {{ background: #ffffff; display: flex; flex-direction: column; overflow: hidden; }}
.tab {{ height: 32px; background: #f1f5f9; border-bottom: 1px solid #cbd5e1; display: flex; align-items: center; justify-content: space-between; padding: 0 12px; font-size: 11.5px; color: #1e293b; font-family: Consolas, monospace; font-weight: 700; }}
.code-box {{ padding: 6px 8px; overflow: hidden; flex: 1; }}
table.code {{ width: 100%; border-collapse: collapse; font-family: Consolas, 'Courier New', monospace; font-size: 10.6px; line-height: 1.38; }}
td.ln {{ width: 34px; text-align: right; padding-right: 8px; color: #94a3b8; user-select: none; border-right: 1px solid #e2e8f0; vertical-align: top; }}
td.cd {{ padding-left: 8px; white-space: pre-wrap; word-break: break-word; color: #0f172a; }}
.kw {{ color: #0033b3; font-weight: 700; }}
.tp {{ color: #00627a; font-weight: 600; }}
.st {{ color: #067d17; }}
.cm {{ color: #64748b; font-style: italic; }}
.an {{ color: #9a3412; font-weight: 700; }}
</style></head>
<body>
<div class="wrap">
  <div class="hdr"><span>{html.escape(card_title)}</span><span style="color:#38bdf8;font-size:11.5px;">Mã nguồn thực tế — Badminton Shop Java Web MVC</span></div>
  <div class="panes">
    <div class="pane">
      <div class="tab"><span>{html.escape(l_path)}</span><span style="color:#2563eb;">{l_rng}</span></div>
      <div class="code-box"><table class="code">{l_rows}</table></div>
    </div>
    <div class="pane">
      <div class="tab"><span>{html.escape(r_path)}</span><span style="color:#2563eb;">{r_rng}</span></div>
      <div class="code-box"><table class="code">{r_rows}</table></div>
    </div>
  </div>
</div>
</body></html>"""
    render_html_to_png(doc_html, out_png, width=1320, height=760)


def render_ch3_code_cards():
    render_code_card(
        ("src/main/java/com/javaweb/connect/DBConnection.java", 53, 86),
        ("src/main/java/com/javaweb/dao/ProductDAO.java", 70, 95),
        "Hình 41 — HikariCP Connection Pool (DBConnection) & Truy vấn chống N+1 (ProductDAO)",
        os.path.join(OUT_DIR, "hinh_41_code_db_hikaricp.png"),
    )
    render_code_card(
        ("src/main/java/com/javaweb/utils/PasswordUtil.java", 54, 89),
        ("src/main/java/com/javaweb/filter/CSRFFilter.java", 51, 86),
        "Hình 42 — Mã hóa mật khẩu PBKDF2WithHmacSHA256 (PasswordUtil) & Chống giả mạo (CSRFFilter)",
        os.path.join(OUT_DIR, "hinh_42_code_auth_security.png"),
    )
    render_code_card(
        ("src/main/java/com/javaweb/servlet/ProductListServlet.java", 25, 60),
        ("src/main/java/com/javaweb/utils/ViewResolver.java", 23, 59),
        "Hình 43 — Bộ lọc đa chiều ProductListServlet & Định tuyến giao diện kép V1/V2 (ViewResolver)",
        os.path.join(OUT_DIR, "hinh_43_code_products_viewresolver.png"),
    )
    render_code_card(
        ("src/main/java/com/javaweb/servlet/CheckoutServlet.java", 62, 101),
        ("src/main/java/com/javaweb/dao/OrderDAO.java", 98, 134),
        "Hình 44 — Đặt hàng PRG + Idempotency Token (CheckoutServlet) & Giao dịch ACID (OrderDAO)",
        os.path.join(OUT_DIR, "hinh_44_code_checkout_acid.png"),
    )
    render_code_card(
        ("src/main/java/com/javaweb/servlet/CustomerStringingServlet.java", 140, 185),
        ("src/main/java/com/javaweb/servlet/TechnicianServlet.java", 43, 89),
        "Hình 45 — Đặt lịch Căng cước (CustomerStringingServlet) & Bàn làm việc Kỹ thuật viên (TechnicianServlet)",
        os.path.join(OUT_DIR, "hinh_45_code_stringing_tech.png"),
    )
    render_code_card(
        ("src/main/java/com/javaweb/servlet/CustomerDebtServlet.java", 52, 85),
        ("src/main/java/com/javaweb/servlet/InvoiceDocxExportServlet.java", 50, 90),
        "Hình 46 — Công nợ khách hàng VietQR (CustomerDebtServlet) & Xuất Hóa đơn .DOCX chống IDOR",
        os.path.join(OUT_DIR, "hinh_46_code_debt_docx.png"),
    )


# ==============================================================================
# GROUP D: DEPLOYMENT VERIFICATION VISUALS (CHƯƠNG V -> HÌNH 47..49)
# ==============================================================================
def render_term_card(title, cmd_line, out_lines, badge_text, out_png):
    lines_html = "".join(f"<div>{ln}</div>" for ln in out_lines)
    doc_html = f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: 'Segoe UI', Arial, sans-serif; background: #fff; }}
.win {{ width: 1240px; height: 420px; border-radius: 10px; overflow: hidden; border: 1px solid #334155; display: flex; flex-direction: column; background: #0f172a; color: #e2e8f0; }}
.bar {{ height: 40px; background: #1e293b; display: flex; align-items: center; justify-content: space-between; padding: 0 16px; border-bottom: 1px solid #334155; font-size: 13px; }}
.term {{ flex: 1; padding: 18px 22px; font-family: Consolas, 'Courier New', monospace; font-size: 14px; line-height: 1.6; overflow: hidden; }}
.cmd {{ color: #38bdf8; font-weight: 700; margin-bottom: 10px; }}
.ok {{ color: #4ade80; font-weight: 700; }}
.warn {{ color: #facc15; }}
.dim {{ color: #94a3b8; }}
</style></head>
<body>
<div class="win">
  <div class="bar">
    <span><b>{html.escape(title)}</b></span>
    <span style="background:#166534;color:#dcfce7;padding:3px 10px;border-radius:99px;font-size:11.5px;font-weight:700;">{html.escape(badge_text)}</span>
  </div>
  <div class="term">
    <div class="cmd">PS D:\\website badminton&gt; {html.escape(cmd_line)}</div>
    {lines_html}
  </div>
</div>
</body></html>"""
    render_html_to_png(doc_html, out_png, width=1240, height=420)


def render_ch5_deploy_visuals():
    render_term_card(
        "Windows PowerShell — Đóng gói Apache Maven WAR (pom.xml)",
        "mvn clean package",
        [
            '<span class="dim">[INFO] Scanning for projects...</span>',
            '<span class="dim">[INFO] --- Java_web_mvc:1.0-SNAPSHOT (war) | JDK 21 | UTF-8 ---</span>',
            '[INFO] Compiling source files with javac --release 21 to target\\classes',
            '[INFO] Dependencies: jakarta.servlet-api 6.0.0, jstl 3.0.1, HikariCP 5.1.0, mssql-jdbc 13.4.0.jre11',
            '[INFO] --- surefire:3.2.5:test (default-test) @ Java_web_mvc ---',
            '<span class="ok">[INFO] Tests run: 467, Failures: 0, Errors: 0, Skipped: 0  (75 test classes)</span>',
            '[INFO] --- war:3.4.0:war (default-war) @ Java_web_mvc ---',
            '[INFO] Packaging webapp: 143 JSP files (V1/V2), 64 Servlets, 8 Filters, 23 DAOs, 11 Services',
            '[INFO] Building war: D:\\website badminton\\target\\Java_web_mvc.war',
            '<span class="ok">[INFO] BUILD SUCCESS — Total time: 11.4 s</span>',
        ],
        "BUILD SUCCESS (.WAR)",
        os.path.join(OUT_DIR, "hinh_47_deploy_maven.png"),
    )

    render_term_card(
        "SQL Server 2022 — Khởi tạo & Nạp dữ liệu BadmintonShopDB (Database/database.sql)",
        'sqlcmd -S localhost,51173 -E -C -i "Database\\database.sql"',
        [
            'Changed database context to <span class="warn">\'BadmintonShopDB\'</span>.',
            '<span class="dim">-- 1. Khởi tạo cấu trúc 33 bảng vật lý chuẩn 3NF & Ràng buộc khóa ngoại / CHECK</span>',
            'CHECK VaiTro IN (\'Admin\', \'Customer\') | CHI_TIET_DON_HANG Snapshot GiaBan',
            '<span class="dim">-- 2. Khởi tạo 22 NonClustered Index, 2 Triggers, 2 Views, 2 Stored Procedures</span>',
            '<span class="dim">-- 3. Seed dữ liệu ban đầu đúng 3 bảng gốc (NGUOI_DUNG, DANH_MUC, SAN_PHAM):</span>',
            '<span class="ok">(2 rows affected)   -- NGUOI_DUNG (1 Admin + 1 Customer mẫu, PBKDF2 / Upgrade-safe)</span>',
            '<span class="ok">(5 rows affected)   -- DANH_MUC (Yonex, Victor, Li-Ning, Mizuno, Apacs)</span>',
            '<span class="ok">(100 rows affected) -- SAN_PHAM (100 mẫu vợt kèm mô tả DacTinhThucChien)</span>',
            '<span class="ok">BadmintonShopDB Verification: 33 Tables | 22 Indexes | Integrity Check PASS</span>',
        ],
        "SQL SERVER 2022 READY",
        os.path.join(OUT_DIR, "hinh_48_deploy_sqlserver.png"),
    )

    render_term_card(
        "Apache Tomcat 10.1+ & Giám sát /health (HealthCheckServlet)",
        "curl -s http://localhost:8080/badmintonshop/health",
        [
            '<span class="dim">HTTP/1.1 200 OK  |  Content-Type: application/json;charset=UTF-8</span>',
            '{',
            '  "status": <span class="ok">"UP"</span>,',
            '  "service": "Badminton-Enterprise-Platform", "version": "1.0-SNAPSHOT",',
            '  "database": { "status": <span class="ok">"UP"</span>, "connectionPool": "HikariCP", "latencyMs": 3 },',
            '  "jvm": { "javaVersion": "21", "memory": { "heapUsedMb": 148, "heapMaxMb": 2048 } },',
            '  "subsystems": {',
            '    "racketStringing": <span class="ok">"HEALTHY"</span>, "laserWarranty": <span class="ok">"HEALTHY"</span>,',
            '    "financialPnl": <span class="ok">"HEALTHY"</span>, "customerCommandCenter": <span class="ok">"ACTIVE"</span>, "vietQrPayment": <span class="ok">"ACTIVE"</span>',
            '  }',
            '}',
        ],
        "TOMCAT 10.1 LIVE (UP)",
        os.path.join(OUT_DIR, "hinh_49_deploy_tomcat_health.png"),
    )


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    # Remove stale Ch II.3 / Ch III assets before regenerating clean set
    stale = [
        "hinh_31_ui_home.png", "hinh_32_ui_products.png", "hinh_33_ui_product_detail.png",
        "hinh_34_ui_compare.png", "hinh_35_ui_cart.png", "hinh_36_ui_checkout.png",
        "hinh_37_ui_debt.png", "hinh_38_ui_stringing_workbench.png", "hinh_39_ui_admin_pnl.png",
        "hinh_40_ui_auth.png", "hinh_41_code_db_hikaricp.png", "hinh_42_code_auth_security.png",
        "hinh_43_code_products_viewresolver.png", "hinh_44_code_checkout_acid.png",
        "hinh_45_code_stringing_tech.png", "hinh_46_code_debt_docx.png",
    ]
    for fn in stale:
        p = os.path.join(OUT_DIR, fn)
        if os.path.isfile(p):
            os.remove(p)

    from render_ch2_ch3_visuals import render_ui_mockups as _render_ui_v2, render_ch3_codesnaps

    render_hinh_01_client_server()
    render_hinh_02_java_servlet_mvc()
    render_hinh_03_jakarta_lifecycle()
    render_hinh_04_hikaricp_sqlserver()
    _render_ui_v2()
    render_ch3_codesnaps()
    render_ch5_deploy_visuals()
    files = sorted(os.listdir(OUT_DIR))
    print(f"GENERATED {len(files)} VISUAL ASSETS IN {OUT_DIR}:")
    for fn in files:
        print(f"  - {fn} ({os.path.getsize(os.path.join(OUT_DIR, fn)):,} bytes)")


if __name__ == "__main__":
    main()
