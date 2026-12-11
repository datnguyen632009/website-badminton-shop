# -*- coding: utf-8 -*-
"""Render crisp monochrome flowchart for HTTP Request / Response cycle."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 2360, 1580
BG = "#FFFFFF"
FG = "#000000"
SOFT = "#F6F8FA"
HDR_BG = "#EDF2F7"

img = Image.new("RGB", (W, H), color=BG)
draw = ImageDraw.Draw(img)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 34)
    font_sub = ImageFont.truetype("arialbd.ttf", 18)
    font_box_title = ImageFont.truetype("arialbd.ttf", 18)
    font_text = ImageFont.truetype("arial.ttf", 15)
    font_bold = ImageFont.truetype("arialbd.ttf", 15)
    font_label = ImageFont.truetype("arialbi.ttf", 14)
except Exception:
    font_title = font_sub = font_box_title = font_text = font_bold = font_label = ImageFont.load_default()


def draw_centered_lines(cx, y_top, lines, font, line_gap=24, fill=FG):
    cur_y = y_top
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        tw = bbox[2] - bbox[0]
        draw.text((cx - tw / 2, cur_y), line, fill=fill, font=font)
        cur_y += line_gap


def draw_rect_node(cx, cy, w, h, title, body_lines, fill=BG, width=2):
    x1, y1, x2, y2 = cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2
    draw.rectangle([x1, y1, x2, y2], fill=fill, outline=FG, width=width)
    draw_centered_lines(cx, y1 + 14, [title], font_box_title, 24)
    if body_lines:
        draw.line([x1 + 16, y1 + 42, x2 - 16, y1 + 42], fill="#CCCCCC", width=1)
        draw_centered_lines(cx, y1 + 52, body_lines, font_text, 22)
    return x1, y1, x2, y2


def draw_pill_node(cx, cy, w, h, text):
    x1, y1, x2, y2 = cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2
    draw.rounded_rectangle([x1, y1, x2, y2], radius=h // 2, fill=HDR_BG, outline=FG, width=3)
    draw_centered_lines(cx, cy - 11, [text], font_box_title, 24)
    return x1, y1, x2, y2


def draw_diamond(cx, cy, w, h, lines):
    pts = [(cx, cy - h // 2), (cx + w // 2, cy), (cx, cy + h // 2), (cx - w // 2, cy)]
    draw.polygon(pts, fill=SOFT, outline=FG)
    draw.line(pts + [pts[0]], fill=FG, width=2)
    total_h = len(lines) * 22
    draw_centered_lines(cx, cy - total_h // 2 + 2, lines, font_bold, 22)
    return cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2


def draw_label_badge(x, y, text, color=FG):
    bbox = draw.textbbox((0, 0), text, font=font_label)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad_x, pad_y = 6, 3
    draw.rectangle([x - tw / 2 - pad_x, y - th / 2 - pad_y, x + tw / 2 + pad_x, y + th / 2 + pad_y], fill=BG, outline=BG)
    draw.text((x - tw / 2, y - th / 2 - 2), text, fill=color, font=font_label)


def draw_arrow(pts, label="", label_pos=None, label_color=FG, width=2):
    for i in range(len(pts) - 1):
        draw.line([pts[i], pts[i + 1]], fill=FG, width=width)
    x1, y1 = pts[-2]
    x2, y2 = pts[-1]
    dx, dy = x2 - x1, y2 - y1
    length = max((dx * dx + dy * dy) ** 0.5, 1.0)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    size = 13
    p_tip = (x2, y2)
    p_l = (x2 - ux * size + px * (size * 0.45), y2 - uy * size + py * (size * 0.45))
    p_r = (x2 - ux * size - px * (size * 0.45), y2 - uy * size - py * (size * 0.45))
    draw.polygon([p_tip, p_l, p_r], fill=FG)
    if label:
        if label_pos is None:
            label_pos = ((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2)
        draw_label_badge(label_pos[0], label_pos[1], label, label_color)


# Header
title = "LƯU ĐỒ XỬ LÝ LUỒNG GIAO TIẾP REQUEST / RESPONSE (FLOWCHART)"
sub = "KIẾN TRÚC JAVA 21 • TOMCAT 10.1+ • 8 SECURITY FILTERS • 64 SERVLETS • HIKARICP • SQL SERVER 2022"
b1 = draw.textbbox((0, 0), title, font=font_title)
b2 = draw.textbbox((0, 0), sub, font=font_sub)
draw.text(((W - (b1[2] - b1[0])) / 2, 34), title, fill=FG, font=font_title)
draw.text(((W - (b2[2] - b2[0])) / 2, 82), sub, fill=FG, font=font_sub)
draw.line([60, 120, W - 60, 120], fill=FG, width=2)

# Three swimlane frames with clean gutters for cross-tier arrows
LANES = [
    (60, 140, 640, 1500, "CLIENT TIER (TRÌNH DUYỆT WEB)"),
    (730, 140, 1690, 1500, "APPLICATION TIER (APACHE TOMCAT 10.1+ / MVC)"),
    (1780, 140, 2300, 1500, "DATA TIER (SQL SERVER 2022)"),
]
for x1, y1, x2, y2, hdr in LANES:
    draw.rectangle([x1, y1, x2, y2], fill=BG, outline=FG, width=2)
    draw.rectangle([x1, y1, x2, y1 + 48], fill=HDR_BG, outline=FG, width=2)
    bh = draw.textbbox((0, 0), hdr, font=font_box_title)
    draw.text((x1 + (x2 - x1 - (bh[2] - bh[0])) / 2, y1 + 14), hdr, fill=FG, font=font_box_title)

# Left lane: Client Tier (cx = 350)
draw_pill_node(350, 250, 410, 62, "BẮT ĐẦU (Người dùng thao tác UI)")
draw_rect_node(
    350,
    400,
    510,
    132,
    "1. Khởi tạo HTTP Request",
    [
        "HTML5 / JSP / ES6 (cart-manager.js, Fetch API)",
        "Gửi GET/POST (Form hoặc JSON UTF-8) kèm Cookie",
        "JSESSIONID & Token chống giả mạo CSRF",
    ],
)
draw_rect_node(
    350,
    1020,
    510,
    144,
    "7. Tiếp nhận Response & Cập nhật DOM",
    [
        "Nhận HTML (JSP View) hoặc JSON UTF-8 thuần",
        "Hiển thị Lỗi 401/403/429 hoặc Kết quả thành công",
        "(VietQR, Đơn hàng ACID, Hóa đơn .DOCX, AI Copilot)",
    ],
)
draw_pill_node(350, 1340, 410, 62, "KẾT THÚC CHU TRÌNH")

# Middle lane: Tomcat Server (main column cx = 1280, reject branch on left cx = 865)
draw_rect_node(
    1210,
    290,
    780,
    136,
    "2. Chuỗi 8 Filter + XSSRequestWrapper",
    [
        "EncodingFilter (UTF-8) -> SecurityFilter -> RateLimitFilter",
        "RequestTracingFilter -> VersionRoutingFilter (v1/v2)",
        "CSRFFilter & XSSFilter (XSSRequestWrapper) -> AuthFilter",
    ],
)
draw_diamond(
    1340,
    525,
    420,
    154,
    ["Hợp lệ CSRF / XSS", "RateLimit & Quyền", "(Admin / Customer)?"],
)
draw_rect_node(
    875,
    525,
    220,
    100,
    "Từ chối HTTP",
    ["Trả về 401 / 403", "hoặc 429 Too Many"],
    fill="#FFF5F5",
)
draw_rect_node(
    1280,
    740,
    700,
    142,
    "3. Controller & Business Service Layer",
    [
        "64 Servlets (CheckoutServlet, LoginServlet, TechnicianServlet...)",
        "11 Services: PasswordUtil (PBKDF2WithHmacSHA256 210k),",
        "LoginSecurityManager, DocxInvoiceService, ProvinceService",
    ],
)
draw_rect_node(
    1280,
    970,
    700,
    136,
    "4. DAO Pattern & HikariCP 5.1.0 Pool",
    [
        "23 DAO (OrderDAO, ProductDAO, UserDAO, HoaDonDAO...)",
        "Mượn kết nối từ DBConnection / DBConnectionPoolListener",
        "Mở ACID Transaction setAutoCommit(false) & PreparedStatement",
    ],
)
draw_rect_node(
    1280,
    1255,
    700,
    132,
    "6. Kết xuất Phản hồi Response",
    [
        "Forward tới JSP 3.1 + JSTL 3.0.1 (143 trang v1/v2)",
        "hoặc đóng gói JSON UTF-8 / luồng nhị phân .DOCX",
        "Gửi HTTP Status 200 OK + Headers về trình duyệt",
    ],
)

# Right lane: Data Tier (cx = 2040)
draw_rect_node(
    2040,
    710,
    450,
    180,
    "5. SQL Server 2022 Engine",
    [
        "CSDL BadmintonShopDB (33 bảng 3NF)",
        "Thực thi truy vấn OUTER APPLY / SP / View",
        "Kích hoạt 2 Triggers (TRG_SAN_PHAM_AUDIT,",
        "TRG_DON_HANG_STATUS) & 22 Index",
    ],
)
draw_rect_node(
    2040,
    1040,
    450,
    160,
    "Commit / Rollback ACID",
    [
        "Thành công: commit() trừ tồn kho,",
        "cập nhật voucher & ghi DON_HANG / HOA_DON",
        "Lỗi/Thiếu kho: rollback() toàn vẹn 100%",
    ],
)

# Vertical & cross-tier arrows
draw_arrow([(350, 281), (350, 334)])
draw_arrow([(605, 400), (685, 400), (685, 290), (820, 290)], "HTTP Request", (685, 345))
draw_arrow([(1340, 358), (1340, 448)])
draw_arrow([(1130, 525), (985, 525)], "Không", (1058, 502), label_color="#990000")
draw_arrow([(875, 575), (875, 990), (605, 990)], "401 / 403 / 429", (760, 990), label_color="#990000")
draw_arrow([(1340, 602), (1340, 669)], "Hợp lệ", (1340, 635))
draw_arrow([(1280, 811), (1280, 902)])
draw_arrow([(1630, 970), (1735, 970), (1735, 710), (1815, 710)], "JDBC SQL", (1735, 840))
draw_arrow([(2040, 800), (2040, 960)])
draw_arrow([(1815, 1040), (1735, 1040), (1735, 1255), (1630, 1255)], "ResultSet / Trả Pool", (1735, 1148))
draw_arrow([(930, 1255), (685, 1255), (685, 1055), (605, 1055)], "HTTP 200 (HTML / JSON)", (795, 1255))
draw_arrow([(350, 1092), (350, 1309)])

os.makedirs("docs/LAB2", exist_ok=True)
out_path = "docs/LAB2/flowchart_luu_do_request_response.png"
img.save(out_path, "PNG", dpi=(300, 300))
print(f"Đã tạo thành công lưu đồ: {out_path}")
