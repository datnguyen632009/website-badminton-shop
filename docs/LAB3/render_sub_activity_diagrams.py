# -*- coding: utf-8 -*-
"""
Sinh toàn bộ 9 Sơ đồ Activity Diagram chi tiết từng chức năng của hệ thống Badminton Shop
Phong cách chuẩn Draw.io đường nét ô vuông đen trắng 2 phân làn (Giống 100% phần 2.4 tài liệu WellFitness)
"""
import os
from PIL import Image, ImageDraw, ImageFont

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if os.path.exists(os.path.join(_REPO_ROOT, "pom.xml")):
    os.chdir(_REPO_ROOT)

OUT_DIR = "docs/LAB3"
os.makedirs(OUT_DIR, exist_ok=True)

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

F_TITLE = get_font("arial.ttf", 26)
F_LANE  = get_font("arial.ttf", 22)
F_BOX   = get_font("arial.ttf", 20)
F_STEP  = get_font("arial.ttf", 19)
F_GUARD = get_font("arial.ttf", 19)


class ActivityDiagramCanvas:
    def __init__(self, width, height, title, left_lane="Người dùng", right_lane="Hệ thống"):
        self.W = width
        self.H = height
        self.img = Image.new("RGB", (width, height), "#FFFFFF")
        self.draw = ImageDraw.Draw(self.img)

        self.margin_x = 50
        self.margin_y = 40
        self.x1 = self.margin_x
        self.x2 = width - self.margin_x
        self.y1 = self.margin_y
        self.y2 = height - self.margin_y
        self.mid_x = width // 2

        self.title_h = 66
        self.lane_h = 58
        self.body_top = self.y1 + self.title_h + self.lane_h

        # Crisp outer frame ("đường nét ô vuông")
        self.draw.rectangle([(self.x1, self.y1), (self.x2, self.y2)], fill="#FFFFFF", outline="#000000", width=2)
        # Title divider
        self.draw.line([(self.x1, self.y1 + self.title_h), (self.x2, self.y1 + self.title_h)], fill="#000000", width=2)
        # Swimlane header divider
        self.draw.line([(self.x1, self.body_top), (self.x2, self.body_top)], fill="#000000", width=2)
        # Center vertical lane divider
        self.draw.line([(self.mid_x, self.y1 + self.title_h), (self.mid_x, self.y2)], fill="#000000", width=2)

        # Title text
        self.draw.text((self.mid_x, self.y1 + self.title_h // 2), title, fill="#000000", font=F_TITLE, anchor="mm")
        # Lane texts
        left_cx = (self.x1 + self.mid_x) // 2
        right_cx = (self.mid_x + self.x2) // 2
        lane_cy = self.y1 + self.title_h + self.lane_h // 2
        self.draw.text((left_cx, lane_cy), left_lane, fill="#000000", font=F_LANE, anchor="mm")
        self.draw.text((right_cx, lane_cy), right_lane, fill="#000000", font=F_LANE, anchor="mm")

        self.L_CX = left_cx
        self.R_CX = right_cx

    def start(self, cx, cy, r=16):
        self.draw.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill="#000000", outline="#000000")
        return (cx, cy + r)

    def end(self, cx, cy, r=19):
        self.draw.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill="#FFFFFF", outline="#000000", width=2)
        ir = r - 6
        self.draw.ellipse([(cx - ir, cy - ir), (cx + ir, cy + ir)], fill="#000000")
        return (cx, cy - r)

    def box(self, cx, cy, w, h, text_lines, step=None, step_side="left"):
        x1, y1 = cx - w // 2, cy - h // 2
        x2, y2 = cx + w // 2, cy + h // 2
        self.draw.rounded_rectangle([(x1, y1), (x2, y2)], radius=12, fill="#FFFFFF", outline="#000000", width=2)

        if isinstance(text_lines, str):
            text_lines = [text_lines]
        line_h = 26
        total_th = (len(text_lines) - 1) * line_h
        start_y = cy - total_th // 2
        for idx, line in enumerate(text_lines):
            self.draw.text((cx, start_y + idx * line_h), line, fill="#000000", font=F_BOX, anchor="mm")

        if step:
            if step_side == "left":
                self.draw.text((x1 - 14, cy), step, fill="#000000", font=F_STEP, anchor="rm")
            elif step_side == "right":
                self.draw.text((x2 + 14, cy), step, fill="#000000", font=F_STEP, anchor="lm")
            elif step_side == "top_left":
                self.draw.text((x1 - 14, y1 + 10), step, fill="#000000", font=F_STEP, anchor="rm")
            elif step_side == "top_right":
                self.draw.text((x2 + 14, y1 + 10), step, fill="#000000", font=F_STEP, anchor="lm")

        return {
            "x1": x1, "y1": y1, "x2": x2, "y2": y2, "cx": cx, "cy": cy,
            "top": (cx, y1), "bottom": (cx, y2), "left": (x1, cy), "right": (x2, cy)
        }

    def diamond(self, cx, cy, hw=28, hh=28, step=None, step_side="left"):
        pts = [(cx, cy - hh), (cx + hw, cy), (cx, cy + hh), (cx - hw, cy)]
        self.draw.polygon(pts, fill="#FFFFFF", outline="#000000", width=2)
        if step:
            if step_side == "left":
                self.draw.text((cx - hw - 12, cy - 6), step, fill="#000000", font=F_STEP, anchor="rm")
            elif step_side == "right":
                self.draw.text((cx + hw + 12, cy - 6), step, fill="#000000", font=F_STEP, anchor="lm")
        return {
            "cx": cx, "cy": cy,
            "top": (cx, cy - hh), "bottom": (cx, cy + hh),
            "left": (cx - hw, cy), "right": (cx + hw, cy)
        }

    def arrow(self, pts, direction="down", guard=None, guard_pos=None):
        self.draw.line(pts, fill="#000000", width=2)
        ex, ey = pts[-1]
        arm = 11
        spread = 7
        if direction == "down":
            self.draw.line([(ex, ey), (ex - spread, ey - arm)], fill="#000000", width=2)
            self.draw.line([(ex, ey), (ex + spread, ey - arm)], fill="#000000", width=2)
        elif direction == "up":
            self.draw.line([(ex, ey), (ex - spread, ey + arm)], fill="#000000", width=2)
            self.draw.line([(ex, ey), (ex + spread, ey + arm)], fill="#000000", width=2)
        elif direction == "right":
            self.draw.line([(ex, ey), (ex - arm, ey - spread)], fill="#000000", width=2)
            self.draw.line([(ex, ey), (ex - arm, ey + spread)], fill="#000000", width=2)
        elif direction == "left":
            self.draw.line([(ex, ey), (ex + arm, ey - spread)], fill="#000000", width=2)
            self.draw.line([(ex, ey), (ex + arm, ey + spread)], fill="#000000", width=2)

        if guard and guard_pos:
            gx, gy = guard_pos
            self.draw.text((gx, gy), guard, fill="#000000", font=F_GUARD, anchor="mm")

    def save(self, filename):
        path = os.path.join(OUT_DIR, filename)
        self.img.save(path, dpi=(300, 300))
        print(f"Saved: {path} ({self.W}x{self.H})")


# ==============================================================================
# SHARED HELPER: 2-SWIMLANE VALIDATION & LOOPBACK DIAGRAM (1, 2, 6, 7, 9)
# ==============================================================================
def draw_validation_loop_diagram(
    filename,
    title,
    b1_lines,
    b2_lines,
    b3_lines,
    b4_lines,
    b5_lines,
    b6_lines=None,
    left_lane="Người dùng",
    right_lane="Hệ thống",
    b3_w=320,
    b5_w=330,
):
    """Render standard 2-swimlane UML Activity Diagram with validation loopback to B2."""
    height = 1080 if b6_lines else 970
    c = ActivityDiagramCanvas(1500, height, title, left_lane=left_lane, right_lane=right_lane)
    lx = 375
    rx_main = 980
    rx_err = 1265

    s = c.start(lx, 225)
    b1 = c.box(lx, 320, 290, 68, b1_lines, step="B1", step_side="left")
    b2 = c.box(rx_main, 420, 320, 72, b2_lines, step="B2", step_side="top_right")
    b3 = c.box(lx, 535, b3_w, 76, b3_lines, step="B3", step_side="left")
    d1 = c.diamond(rx_main, 665, hw=28, hh=28)
    b4 = c.box(rx_err, 665, 230, 68, b4_lines, step="B4", step_side="right")
    b5 = c.box(rx_main, 795, b5_w, 76, b5_lines, step="B5", step_side="left")

    c.arrow([s, b1["top"]], "down")
    c.arrow([b1["right"], (rx_main, b1["cy"]), b2["top"]], "down")
    c.arrow([b2["left"], (lx, b2["cy"]), b3["top"]], "down")
    c.arrow(
        [b3["bottom"], (lx, d1["cy"]), d1["left"]],
        "right",
        guard="Kiểm tra",
        guard_pos=((c.mid_x + d1["left"][0]) // 2, d1["cy"] - 18),
    )
    c.arrow(
        [d1["right"], b4["left"]],
        "right",
        guard="False",
        guard_pos=((d1["right"][0] + b4["left"][0]) // 2, d1["cy"] - 18),
    )
    c.arrow([b4["top"], (b4["cx"], b2["cy"]), b2["right"]], "left")
    c.arrow(
        [d1["bottom"], b5["top"]],
        "down",
        guard="True",
        guard_pos=(d1["cx"] - 42, (d1["bottom"][1] + b5["top"][1]) // 2),
    )

    if b6_lines:
        b6 = c.box(rx_main, 910, 310, 64, b6_lines, step="B6", step_side="left")
        e = c.end(rx_main, 1000)
        c.arrow([b5["bottom"], b6["top"]], "down")
        c.arrow([b6["bottom"], e], "down")
    else:
        e = c.end(rx_main, 895)
        c.arrow([b5["bottom"], e], "down")

    c.save(filename)


# ==============================================================================
# 1. ACTIVITY DIAGRAM: ĐĂNG KÝ TÀI KHOẢN (RegisterServlet -> UserDAO)
# ==============================================================================
def draw_1_dang_ky():
    draw_validation_loop_diagram(
        filename="activity_1_dang_ky.png",
        title="Đăng ký tài khoản",
        b1_lines="Chọn đăng ký",
        b2_lines=["Hiển thị form", "đăng ký tài khoản"],
        b3_lines=["Điền Họ tên, Email, SĐT,", "Ngày sinh (>=18), CCCD, MK"],
        b4_lines=["Thông báo lỗi", "(Trùng Email / <18t)"],
        b5_lines=["Băm Salted Hash & Lưu DB", "(Gắn MaSoThue từ CCCD)"],
    )


# ==============================================================================
# 2. ACTIVITY DIAGRAM: ĐĂNG NHẬP HỆ THỐNG (LoginServlet -> UserDAO)
# ==============================================================================
def draw_2_dang_nhap():
    draw_validation_loop_diagram(
        filename="activity_2_dang_nhap.png",
        title="Đăng nhập",
        b1_lines="Chọn đăng nhập",
        b2_lines=["Hiển thị form", "đăng nhập"],
        b3_lines=["Điền Email/Username", "& Mật khẩu"],
        b4_lines=["Thông báo lỗi /", "Khóa Brute-force"],
        b5_lines=["Tạo Session, CSRF Token", "& Điều hướng theo Role"],
        b3_w=300,
        b5_w=310,
    )


# ==============================================================================
# 3. ACTIVITY DIAGRAM: TÌM KIẾM & LỌC SẢN PHẨM (ProductListServlet / SearchServlet)
# ==============================================================================
def draw_3_tim_kiem_loc():
    c = ActivityDiagramCanvas(1480, 1020, "Tìm kiếm & Lọc sản phẩm vợt")
    lx, rx = 370, 965
    rx_sub = 1245
    s = c.start(lx, 225)
    b1 = c.box(lx, 320, 270, 66, ["Truy cập Trang chủ /", "Danh sách sản phẩm"], step="B1", step_side="left")
    b2 = c.box(rx, 420, 310, 72, ["Hiển thị 100 mẫu vợt", "& Thanh bộ lọc đa tiêu chí"], step="B2", step_side="right")
    b3 = c.box(lx, 530, 310, 74, ["Nhập từ khóa hoặc Chọn", "Hãng, Khoảng giá, 3U/4U"], step="B3", step_side="left")
    b4 = c.box(rx, 640, 340, 76, ["ProductDAO.getProductsWithFilter()", "(OUTER APPLY + OFFSET/FETCH)"], step="B4", step_side="right")
    d1 = c.diamond(rx, 760, hw=28, hh=28)
    b_empty = c.box(rx_sub, 760, 210, 64, ["Thông báo không", "tìm thấy sản phẩm"], step="B5", step_side="right")
    b_show = c.box(rx, 875, 290, 68, ["Hiển thị danh sách vợt", "phù hợp & Phân trang"], step="B6", step_side="left")
    m1 = c.diamond(rx_sub, 875, hw=24, hh=24)
    e = c.end(rx_sub, 955)

    c.arrow([s, b1["top"]], "down")
    c.arrow([b1["right"], (rx, b1["cy"]), b2["top"]], "down")
    c.arrow([b2["left"], (lx, b2["cy"]), b3["top"]], "down")
    c.arrow([b3["right"], (rx, b3["cy"]), b4["top"]], "down")
    c.arrow([b4["bottom"], d1["top"]], "down")
    c.arrow(
        [d1["right"], b_empty["left"]],
        "right",
        guard="Không có",
        guard_pos=((d1["right"][0] + b_empty["left"][0]) // 2, d1["cy"] - 18),
    )
    c.arrow([d1["bottom"], b_show["top"]], "down", guard="Có SP", guard_pos=(d1["cx"] - 48, (d1["bottom"][1] + b_show["top"][1]) // 2))
    c.arrow([b_empty["bottom"], m1["top"]], "down")
    c.arrow([b_show["right"], m1["left"]], "right")
    c.arrow([m1["bottom"], e], "down")
    c.save("activity_3_tim_kiem_loc_san_pham.png")


# ==============================================================================
# 4. ACTIVITY DIAGRAM: MUA HÀNG & THANH TOÁN (Giống hệt bố cục Hình 14 WellFitness!)
# ==============================================================================
def draw_4_mua_hang():
    c2 = ActivityDiagramCanvas(1400, 1510, "Mua hàng & Thanh toán")
    rx = c2.R_CX + 40
    s = c2.start(380, 215)
    b1 = c2.box(380, 305, 260, 62, "Chọn sản phẩm vợt", step="B1", step_side="left")
    b2 = c2.box(rx, 305, 310, 70, ["Hiển thị sản phẩm chi tiết", "& Số lượng tồn kho"], step="B2", step_side="right")

    b3_cart = c2.box(225, 455, 220, 64, ["Thêm vào", "giỏ hàng"], step="B3", step_side="right")
    b3_noti = c2.box(225, 575, 220, 64, ["Thông báo", "đã thêm"])
    b3_buy  = c2.box(515, 455, 190, 60, "Mua ngay")

    b4 = c2.box(rx, 575, 290, 68, ["Hiển thị giỏ hàng", "& Kiểm tra Voucher"], step="B4", step_side="right")
    b5 = c2.box(515, 575, 190, 60, "Thanh toán")
    c2.draw.text((515 + 115, 575 + 28), "B5", fill="#000000", font=F_STEP, anchor="lm")

    b6 = c2.box(rx, 700, 300, 70, ["Chuyển sang form", "nhập địa chỉ (34 tỉnh)"], step="B6", step_side="right")
    b7 = c2.box(515, 815, 240, 66, ["Điền thông tin nhận,", "SĐT & Mã số thuế"], step="B7", step_side="left")
    b8 = c2.box(rx, 945, 300, 70, ["Chuyển trang thanh toán", "& Kiểm tra tồn kho"], step="B8", step_side="right")

    b9_qr = c2.box(225, 1110, 230, 68, ["Thanh toán VietQR", "(/customer/debt)"], step="B9", step_side="right")
    b9_cod = c2.box(515, 1110, 220, 68, ["Thanh toán khi", "nhận hàng (COD)"])

    b10 = c2.box(rx, 1235, 300, 70, ["Đặt hàng (ACID Transaction", "& Cấp Serial Bảo hành)"], step="B10", step_side="right")
    b11 = c2.box(rx, 1345, 280, 66, ["Thông báo đặt hàng", "thành công"], step="B11", step_side="right")
    e = c2.end(rx, 1435)

    c2.arrow([s, b1["top"]], "down")
    c2.arrow([b1["right"], b2["left"]], "right")
    # B2 bottom branches:
    c2.arrow([(rx - 40, b2["y2"]), (rx - 40, 385), (225, 385), b3_cart["top"]], "down")
    c2.arrow([(rx + 40, b2["y2"]), (rx + 40, 405), (515, 405), b3_buy["top"]], "down")
    c2.arrow([b3_cart["bottom"], b3_noti["top"]], "down")
    c2.arrow([b3_buy["right"], (rx, b3_buy["cy"]), b4["top"]], "down")
    c2.arrow([b4["left"], b5["right"]], "left")
    c2.arrow([b5["bottom"], (b5["cx"], b6["cy"]), b6["left"]], "right")
    c2.arrow([b6["bottom"], (b6["cx"], b7["cy"]), b7["right"]], "left")
    c2.arrow([b7["bottom"], (b7["cx"], b8["cy"]), b8["left"]], "right")
    # B8 bottom branches -> VietQR and COD
    c2.arrow([(rx - 40, b8["y2"]), (rx - 40, 1020), (225, 1020), b9_qr["top"]], "down")
    c2.arrow([(rx + 40, b8["y2"]), (rx + 40, 1040), (515, 1040), b9_cod["top"]], "down")
    # Join into B10
    c2.arrow([b9_cod["bottom"], (b9_cod["cx"], b10["cy"] - 10), (b10["x1"], b10["cy"] - 10)], "right")
    c2.arrow([b9_qr["bottom"], (b9_qr["cx"], b10["cy"] + 12), (b10["x1"], b10["cy"] + 12)], "right")
    c2.arrow([b10["bottom"], b11["top"]], "down")
    c2.arrow([b11["bottom"], e], "down")
    c2.save("activity_4_mua_hang.png")


# ==============================================================================
# 5. ACTIVITY DIAGRAM: ĐẶT LỊCH CĂNG CƯỚC VỢT (LBS) (Giống Hình 15 WellFitness!)
# ==============================================================================
def draw_5_cang_cuoc():
    c = ActivityDiagramCanvas(1350, 1300, "Đặt lịch căng cước vợt (lbs)")
    lx, rx = c.L_CX - 30, c.R_CX + 30
    s = c.start(lx, 215)
    b1 = c.box(lx, 305, 260, 68, ["Chọn dịch vụ", "Căng cước vợt"], step="B1", step_side="left")
    b2 = c.box(rx, 395, 290, 72, ["Hiển thị form đặt lịch", "& Danh sách vợt/cước"], step="B2", step_side="right")
    b3 = c.box(lx, 495, 280, 72, ["Chọn loại cước (BG65/80),", "lực căng lbs & Kiểu đan"], step="B3", step_side="left")
    b4 = c.box(rx, 590, 310, 72, ["Tính chi phí & Lưu phiếu", "DICH_VU_DAN_CUOC"], step="B4", step_side="right")
    b5 = c.box(lx, 690, 260, 66, ["Chuyển sang trang", "thanh toán công nợ"], step="B5", step_side="left")
    b6 = c.box(rx, 785, 290, 70, ["Hiển thị mã VietQR", "thanh toán phí đan vợt"], step="B6", step_side="right")

    d1 = c.diamond(lx, 905, hw=28, hh=28, step="B7", step_side="left")
    b8 = c.box(rx, 905, 310, 72, ["Ghi nhận thanh toán", "& Thông báo Admin KTV"], step="B8", step_side="right")
    b9 = c.box(rx, 1045, 320, 74, ["Thông báo đặt lịch thành công", "& Cập nhật tiến độ đan"], step="B9", step_side="left")
    m1 = c.diamond(rx, 1145, hw=24, hh=24)
    e = c.end(rx, 1220)

    c.arrow([s, b1["top"]], "down")
    c.arrow([b1["right"], (rx, b1["cy"]), b2["top"]], "down")
    c.arrow([b2["left"], (lx, b2["cy"]), b3["top"]], "down")
    c.arrow([b3["right"], (rx, b3["cy"]), b4["top"]], "down")
    c.arrow([b4["left"], (lx, b4["cy"]), b5["top"]], "down")
    c.arrow([b5["right"], (rx, b5["cy"]), b6["top"]], "down")
    c.arrow([b6["left"], (lx, b6["cy"]), d1["top"]], "down")
    c.arrow([d1["right"], b8["left"]], "right", guard="Xác nhận thanh toán", guard_pos=(lx + 150, d1["cy"] + 24))
    c.arrow([b8["bottom"], b9["top"]], "down")
    c.arrow([b9["bottom"], m1["top"]], "down")
    c.arrow([d1["bottom"], (lx, m1["cy"]), m1["left"]], "right", guard="Hủy", guard_pos=(lx - 32, d1["cy"] + 55))
    c.arrow([m1["bottom"], e], "down")
    c.save("activity_5_dat_lich_cang_cuoc.png")


# ==============================================================================
# 6. ACTIVITY DIAGRAM: TRA CỨU BẢO HÀNH LASER & HÓA ĐƠN VAT FRS
# ==============================================================================
def draw_6_bao_hanh_hoa_don():
    draw_validation_loop_diagram(
        filename="activity_6_bao_hanh_hoa_don.png",
        title="Tra cứu Bảo hành Laser & Hóa đơn VAT",
        b1_lines=["Chọn Tra cứu Bảo hành", "hoặc Hóa đơn VAT"],
        b2_lines=["Hiển thị form nhập", "Serial Laser / Mã FRS"],
        b3_lines=["Nhập Serial nón vợt", "hoặc Mã tra cứu FRS"],
        b4_lines=["Thông báo không", "tìm thấy hồ sơ"],
        b5_lines=["Hiển thị Bảo hành 12T", "& Cho xuất Hóa đơn .DOCX"],
        b3_w=300,
        b5_w=330,
    )


# ==============================================================================
# 7. ACTIVITY DIAGRAM: QUẢN TRỊ SẢN PHẨM (ADMIN CRUD 100 VỢT)
# ==============================================================================
def draw_7_quan_tri_san_pham():
    draw_validation_loop_diagram(
        filename="activity_7_quan_tri_san_pham.png",
        title="Quản trị Sản phẩm (CRUD)",
        left_lane="Quản trị viên",
        right_lane="Hệ thống",
        b1_lines=["Truy cập Quản lý", "Sản phẩm (/admin/products)"],
        b2_lines=["AuthFilter xác thực Admin", "& Hiển thị 100 vợt"],
        b3_lines=["Chọn Thêm mới / Cập nhật", "/ Xóa mềm (Soft Delete)"],
        b4_lines=["Thông báo lỗi", "Validate dữ liệu"],
        b5_lines=["ProductDAO thực thi CSDL", "(Atomic Ảnh & Soft Delete)"],
        b6_lines="Ghi Log & Làm mới danh sách",
        b3_w=310,
        b5_w=330,
    )


# ==============================================================================
# 8. ACTIVITY DIAGRAM: QUẢN TRỊ ĐƠN HÀNG & DUYỆT THANH TOÁN VIETQR (ADMIN)
# ==============================================================================
def draw_8_quan_tri_don_hang():
    c = ActivityDiagramCanvas(1480, 1140, "Quản trị Đơn hàng & Thanh toán", left_lane="Quản trị viên", right_lane="Hệ thống")
    lx, rx_main, rx_cancel = 370, 965, 1245
    s = c.start(lx, 225)
    b1 = c.box(lx, 320, 290, 68, ["Truy cập Đơn hàng /", "Thanh toán VietQR"], step="B1", step_side="left")
    b2 = c.box(1085, 420, 310, 72, ["Hiển thị Đơn hàng", "& Giao dịch chờ xác nhận"], step="B2", step_side="right")
    b3 = c.box(lx, 535, 310, 74, ["Chọn Duyệt chuyển khoản /", "Đổi trạng thái / Hủy đơn"], step="B3", step_side="left")

    d1 = c.diamond(rx_main, 675, hw=28, hh=28)
    b_ok = c.box(rx_main, 815, 310, 76, ["Cập nhật State Machine", "& Cộng điểm thưởng VIP"], step="B4", step_side="left")
    b_cancel = c.box(rx_cancel, 675, 210, 76, ["Hoàn tồn kho &", "Rollback Voucher"], step="B5", step_side="right")
    b_noti = c.box(rx_main, 945, 310, 68, ["Gửi Thông báo Khách hàng", "& Lưu Audit Log"], step="B6", step_side="left")
    m1 = c.diamond(rx_cancel, 945, hw=24, hh=24)
    e = c.end(rx_cancel, 1050)

    c.arrow([s, b1["top"]], "down")
    c.arrow([b1["right"], (1085, b1["cy"]), b2["top"]], "down")
    c.arrow([b2["left"], (lx, b2["cy"]), b3["top"]], "down")
    c.arrow([b3["bottom"], (lx, d1["cy"]), d1["left"]], "right", guard="Kiểm tra", guard_pos=((c.mid_x + d1["left"][0]) // 2, d1["cy"] - 18))
    c.arrow([d1["bottom"], b_ok["top"]], "down", guard="Duyệt / Giao", guard_pos=(d1["cx"] - 72, (d1["bottom"][1] + b_ok["top"][1]) // 2))
    c.arrow([d1["right"], b_cancel["left"]], "right", guard="Hủy đơn", guard_pos=((d1["right"][0] + b_cancel["left"][0]) // 2, d1["cy"] - 18))
    c.arrow([b_ok["bottom"], b_noti["top"]], "down")
    c.arrow([b_noti["right"], m1["left"]], "right")
    c.arrow([b_cancel["bottom"], m1["top"]], "down")
    c.arrow([m1["bottom"], e], "down")
    c.save("activity_8_quan_tri_don_hang_thanh_toan.png")


# ==============================================================================
# 9. ACTIVITY DIAGRAM: QUẢN TRỊ NHẬP KHO & BÁO CÁO TÀI CHÍNH PNL
# ==============================================================================
def draw_9_nhap_kho_pnl():
    draw_validation_loop_diagram(
        filename="activity_9_quan_tri_nhap_kho_pnl.png",
        title="Quản trị Nhập kho & Thống kê PnL",
        left_lane="Quản trị viên",
        right_lane="Hệ thống",
        b1_lines=["Chọn Nhập kho NCC", "hoặc Báo cáo Doanh thu"],
        b2_lines=["Hiển thị Phiếu nhập NCC", "/ Bộ lọc thống kê kỳ"],
        b3_lines=["Nhập chi tiết lô vợt nhập", "hoặc Chọn khoảng ngày PnL"],
        b4_lines=["Thông báo lỗi", "dữ liệu nhập"],
        b5_lines=["Cộng tồn kho SAN_PHAM /", "Gọi SP_THONG_KE_DOANH_THU"],
        b6_lines="Hiển thị Phiếu / Biểu đồ PnL",
        b3_w=320,
        b5_w=330,
    )


# ==============================================================================
# 10. ACTIVITY DIAGRAM: QUÊN MẬT KHẨU, ĐỔI MK & HỒ SƠ CÁ NHÂN
# ==============================================================================
def draw_10_quen_doi_mk_ho_so():
    draw_validation_loop_diagram(
        filename="activity_10_quen_doi_mat_khau_ho_so.png",
        title="Quên mật khẩu, Đổi MK & Hồ sơ",
        b1_lines=["Chọn Quên mật khẩu /", "Vào Hồ sơ (/profile)"],
        b2_lines=["Cấp Token Reset MK /", "Hiển thị Profile chống IDOR"],
        b3_lines=["Nhập Email/MK mới hoặc", "Sửa CCCD, Địa chỉ, Avatar"],
        b4_lines=["Lỗi Token hết hạn /", "Sai mật khẩu PBKDF2"],
        b5_lines=["Tiêu thụ Token nguyên tử /", "Lưu Profile & Mật khẩu mới"],
        b6_lines=["Ghi LOG_HE_THONG &", "Gửi Thông báo bảo mật"],
        b3_w=320,
        b5_w=340,
    )


# ==============================================================================
# 11. ACTIVITY DIAGRAM: SO SÁNH VỢT, YÊU THÍCH & TƯ VẤN AI COPILOT
# ==============================================================================
def draw_11_so_sanh_yeu_thich_ai():
    c = ActivityDiagramCanvas(1480, 1040, "So sánh, Yêu thích & AI Copilot")
    lx, rx_main, rx_sub = 370, 965, 1245
    s = c.start(lx, 225)
    b1 = c.box(lx, 320, 290, 68, ["Chọn So sánh, Yêu thích", "hoặc Hỏi AI Copilot"], step="B1", step_side="left")
    b2 = c.box(rx_main, 420, 320, 72, ["Kiểm tra Session/CSRF", "& RateLimit (30 req/60s)"], step="B2", step_side="right")
    d1 = c.diamond(rx_main, 540, hw=28, hh=28)
    b3_err = c.box(rx_sub, 540, 230, 68, ["Yêu cầu Đăng nhập /", "Vượt Rate Limit"], step="B3", step_side="right")
    b4 = c.box(lx, 665, 310, 74, ["Chọn tối đa 4 vợt / Sản phẩm", "/ Nhập câu hỏi tư vấn AI"], step="B4", step_side="left")
    b5 = c.box(rx_main, 785, 330, 76, ["ProductDAO, WishlistDAO", "& AICopilotService (NLP)"], step="B5", step_side="right")
    b6 = c.box(rx_main, 895, 320, 68, ["Hiện Bảng So sánh / Wishlist", "& Thẻ hành động AI Copilot"], step="B6", step_side="left")
    m1 = c.diamond(rx_sub, 895, hw=24, hh=24)
    e = c.end(rx_sub, 975)

    c.arrow([s, b1["top"]], "down")
    c.arrow([b1["right"], (rx_main, b1["cy"]), b2["top"]], "down")
    c.arrow([b2["bottom"], d1["top"]], "down")
    c.arrow(
        [d1["right"], b3_err["left"]],
        "right",
        guard="Không đạt",
        guard_pos=((d1["right"][0] + b3_err["left"][0]) // 2, d1["cy"] - 18),
    )
    c.arrow([d1["bottom"], (rx_main, 600), (lx, 600), b4["top"]], "down", guard="Hợp lệ", guard_pos=(rx_main - 48, 578))
    c.arrow([b4["right"], (rx_main, b4["cy"]), b5["top"]], "down")
    c.arrow([b5["bottom"], b6["top"]], "down")
    c.arrow([b3_err["bottom"], m1["top"]], "down")
    c.arrow([b6["right"], m1["left"]], "right")
    c.arrow([m1["bottom"], e], "down")
    c.save("activity_11_so_sanh_yeu_thich_ai_copilot.png")


# ==============================================================================
# 12. ACTIVITY DIAGRAM: THEO DÕI, HỦY ĐƠN KHÁCH HÀNG, ĐÁNH GIÁ & LIÊN HỆ
# ==============================================================================
def draw_12_theo_doi_huy_don_danh_gia_lien_he():
    draw_validation_loop_diagram(
        filename="activity_12_theo_doi_huy_don_danh_gia_lien_he.png",
        title="Theo dõi, Hủy đơn, Đánh giá & Liên hệ",
        b1_lines=["Vào Lịch sử đơn hàng /", "Đánh giá SP / Liên hệ"],
        b2_lines=["Hiển thị Chi tiết đơn,", "Form Đánh giá & CSKH"],
        b3_lines=["Hủy đơn / Đánh giá 1-5*", "hoặc Gửi Liên hệ CSKH"],
        b4_lines=["Từ chối (Đã giao /", "Chưa mua / Sai SĐT)"],
        b5_lines=["Hoàn kho cancelByCustomer /", "Lọc XSS & Lưu Đánh giá/LH"],
        b6_lines=["Cập nhật trạng thái &", "Ghi LOG_HE_THONG"],
        b3_w=310,
        b5_w=340,
    )


# ==============================================================================
# 13. ACTIVITY DIAGRAM: KỸ THUẬT VIÊN CĂNG CƯỚC & THẨM ĐỊNH BẢO HÀNH
# ==============================================================================
def draw_13_ktv_dan_vot_bao_hanh():
    c = ActivityDiagramCanvas(1480, 1140, "Kỹ thuật viên Đan vợt & Bảo hành", left_lane="Kỹ thuật viên", right_lane="Hệ thống")
    lx, rx_main, rx_sub = 370, 965, 1245
    s = c.start(lx, 225)
    b1 = c.box(lx, 320, 290, 68, ["Truy cập Bàn làm việc", "KTV (/technician)"], step="B1", step_side="left")
    b2 = c.box(1085, 420, 320, 72, ["AuthFilter KTV/Admin &", "Hiện phiếu đan / Bảo hành"], step="B2", step_side="right")
    b3 = c.box(lx, 535, 310, 74, ["Nhận phiếu lên máy căng lbs", "hoặc Giám định bảo hành"], step="B3", step_side="left")

    d1 = c.diamond(rx_main, 675, hw=28, hh=28)
    b4 = c.box(rx_main, 815, 320, 76, ["Cập nhật kg, kiểu đan", "(DANG_DAN -> HOAN_THANH)"], step="B4", step_side="left")
    b5 = c.box(rx_sub, 675, 210, 76, ["Lưu kết luận BH", "& Ngày hẹn trả vợt"], step="B5", step_side="right")
    m1 = c.diamond(rx_sub, 815, hw=24, hh=24)
    b6 = c.box(rx_sub, 935, 290, 70, ["Gửi THONG_BAO đồng bộ", "Khách hàng & Admin + Log"], step="B6", step_side="left")
    e = c.end(rx_sub, 1045)

    c.arrow([s, b1["top"]], "down")
    c.arrow([b1["right"], (1085, b1["cy"]), b2["top"]], "down")
    c.arrow([b2["left"], (lx, b2["cy"]), b3["top"]], "down")
    c.arrow([b3["bottom"], (lx, d1["cy"]), d1["left"]], "right", guard="Phân loại", guard_pos=((c.mid_x + d1["left"][0]) // 2, d1["cy"] - 18))
    c.arrow([d1["bottom"], b4["top"]], "down", guard="Căng cước", guard_pos=(d1["cx"] - 64, (d1["bottom"][1] + b4["top"][1]) // 2))
    c.arrow([d1["right"], b5["left"]], "right", guard="Bảo hành", guard_pos=((d1["right"][0] + b5["left"][0]) // 2, d1["cy"] - 18))
    c.arrow([b4["right"], m1["left"]], "right")
    c.arrow([b5["bottom"], m1["top"]], "down")
    c.arrow([m1["bottom"], b6["top"]], "down")
    c.arrow([b6["bottom"], e], "down")
    c.save("activity_13_ky_thuat_vien_dan_vot_bao_hanh.png")


# ==============================================================================
# 14. ACTIVITY DIAGRAM: QUẢN TRỊ NGƯỜI DÙNG & PHÂN QUYỀN RBAC
# ==============================================================================
def draw_14_quan_tri_nguoi_dung_phan_quyen():
    draw_validation_loop_diagram(
        filename="activity_14_quan_tri_nguoi_dung_phan_quyen.png",
        title="Quản trị Người dùng & Phân quyền RBAC",
        left_lane="Quản trị viên",
        right_lane="Hệ thống",
        b1_lines=["Truy cập Quản lý User", "(/admin/users) & Audit Log"],
        b2_lines=["AuthFilter Admin & Hiện DS", "User (Admin / Customer)"],
        b3_lines=["Thêm/Sửa, Đổi Vai trò,", "Khóa/Mở khóa hoặc Xóa"],
        b4_lines=["Lỗi trùng Email/SĐT", "hoặc Tự xóa mình"],
        b5_lines=["Cập nhật NGUOI_DUNG &", "Đồng bộ AuthFilter (60s)"],
        b6_lines=["Ghi LOG_HE_THONG &", "Làm mới danh sách"],
        b3_w=310,
        b5_w=320,
    )


# ==============================================================================
# 15. ACTIVITY DIAGRAM: QUẢN TRỊ DANH MỤC, VOUCHER, ĐIỂM VIP & CSKH
# ==============================================================================
def draw_15_quan_tri_danh_muc_voucher_cskh():
    draw_validation_loop_diagram(
        filename="activity_15_quan_tri_danh_muc_voucher_cskh.png",
        title="Quản trị Danh mục, Voucher, VIP & CSKH",
        left_lane="Quản trị viên",
        right_lane="Hệ thống",
        b1_lines=["Chọn QL Danh mục, Mã giảm,", "Điểm VIP hoặc CSKH/Review"],
        b2_lines=["Hiển thị Thương hiệu,", "Voucher, VIP & CSKH"],
        b3_lines=["Thêm/Sửa DM, Flash Sale,", "Đồng bộ VIP hoặc Duyệt CSKH"],
        b4_lines=["Lỗi ràng buộc dữ liệu", "/ FK đang liên kết"],
        b5_lines=["CategoryDAO / DiscountDAO /", "LoyaltyService / ReviewDAO"],
        b6_lines=["Cập nhật CSDL, Thông báo", "& Lưu LOG_HE_THONG"],
        b3_w=320,
        b5_w=330,
    )


if __name__ == "__main__":
    draw_1_dang_ky()
    draw_2_dang_nhap()
    draw_3_tim_kiem_loc()
    draw_4_mua_hang()
    draw_5_cang_cuoc()
    draw_6_bao_hanh_hoa_don()
    draw_7_quan_tri_san_pham()
    draw_8_quan_tri_don_hang()
    draw_9_nhap_kho_pnl()
    draw_10_quen_doi_mk_ho_so()
    draw_11_so_sanh_yeu_thich_ai()
    draw_12_theo_doi_huy_don_danh_gia_lien_he()
    draw_13_ktv_dan_vot_bao_hanh()
    draw_14_quan_tri_nguoi_dung_phan_quyen()
    draw_15_quan_tri_danh_muc_voucher_cskh()
    print("=== GENERATED ALL 15 WELLFITNESS-STYLE ACTIVITY DIAGRAMS ===")
