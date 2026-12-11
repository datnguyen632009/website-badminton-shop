# -*- coding: utf-8 -*-
"""
Script tái tạo hoàn chỉnh tài liệu báo cáo LAB2.docx và BAO_CAO_LAB_2_DU_AN_JAVA_1.md:
1. Sơ đồ ERD Level 1 (erd_level_1_conceptual.png): Đầy đủ 33 thực thể theo Database/database.sql,
   đường nối trực giao thẳng tắp, nhãn rõ ràng (1-1, 1-N, N-N).
2. Sơ đồ ERD Level 2 (erd_level_2_physical_part1.png & part2.png): 100% tiếng Việt chuẩn hóa theo database.sql,
   tên bảng in hoa, PK/FK/Crow's Foot, ghép liền 2 phần qua 4 trục liên kết dọc.
3. Phần 2.3 Từ điển Dữ liệu (Data Dictionary): Đồng bộ đầy đủ 33 bảng thực thể (từ 2.3.1 đến 2.3.33)
   từ Báo Cáo JAVA1.docx với chuẩn 5 cột (Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả).
4. BÀI 4 (2 ĐIỂM) Xây dựng mô hình triển khai:
   - Sử dụng hình ảnh mo_hinh_trien_khai_3_tier.png từ LAB1.
   - Thỏa mãn 100% cả 4 yêu cầu của đề bài Lab 2:
     (1) Mô hình triển khai Web Browser – Web Server – Database
     (2) Công nghệ từng lớp (Browser: HTML/CSS/JS, Server: Java Servlet/JSP, JDBC, Tomcat, Database: SQL Server)
     (3) Luồng giao tiếp Request / Response hai chiều
     (4) Lưu đồ (Flowchart): flowchart_luu_do_request_response.png
"""

import importlib.util
import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

OUT_DIR = "docs/LAB2"
OUT_DOCX = os.path.join(OUT_DIR, "LAB2.docx")
OUT_MD = os.path.join(OUT_DIR, "BAO_CAO_LAB_2_DU_AN_JAVA_1.md")


def load_entities_schema():
    """Load the authoritative 33-entity schema directly from update_java1_ch2.py (Single Source of Truth)."""
    ch2_path = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Báo Cáo", "update_java1_ch2.py"))
    spec = importlib.util.spec_from_file_location("update_java1_ch2", ch2_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Không thể nạp schema 33 thực thể từ: {ch2_path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    schema = mod.ENTITIES_SCHEMA
    assert len(schema) == 33, f"Kỳ vọng 33 thực thể từ JAVA1, nhận được {len(schema)}"
    return schema


ENTITIES_SCHEMA = load_entities_schema()

def set_table_borders(table, color="B0C4DE", sz="4"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>\n'
        f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="2E75B6"/>\n'
        f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="2E75B6"/>\n'
        f'  <w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>\n'
        f'  <w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>\n'
        f'  <w:left w:val="single" w:sz="6" w:space="0" w:color="2E75B6"/>\n'
        f'  <w:right w:val="single" w:sz="6" w:space="0" w:color="2E75B6"/>\n'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>\n'
        f'  <w:top w:w="{top}" w:type="dxa"/>\n'
        f'  <w:bottom w:w="{bottom}" w:type="dxa"/>\n'
        f'  <w:left w:w="{left}" w:type="dxa"/>\n'
        f'  <w:right w:w="{right}" w:type="dxa"/>\n'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def build_lab2_word_doc():
    doc = docx.Document()

    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)
    normal_style.paragraph_format.line_spacing = 1.2
    normal_style.paragraph_format.space_after = Pt(4)

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(14)
        run.font.color.rgb = RGBColor(0, 51, 102)
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(153, 0, 0)
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(0, 70, 140)
        return p

    def add_image_with_caption(img_path, caption_text, width_inches=6.5):
        if not os.path.exists(img_path):
            print(f"WARNING: Image not found {img_path}")
            return
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(8)
        p_img.paragraph_format.space_after = Pt(4)
        p_img.paragraph_format.keep_with_next = True
        run_img = p_img.add_run()
        run_img.add_picture(img_path, width=Inches(width_inches))

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(10)
        run_cap = p_cap.add_run(caption_text)
        run_cap.bold = True
        run_cap.font.name = 'Times New Roman'
        run_cap.font.size = Pt(11)
        run_cap.font.color.rgb = RGBColor(0, 0, 0)

    def add_joined_images_with_caption(img_paths, caption_text, width_inches=6.5):
        for idx_i, img_path in enumerate(img_paths):
            if not os.path.exists(img_path):
                print(f"WARNING: Image not found {img_path}")
                return
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(8 if idx_i == 0 else 0)
            p_img.paragraph_format.space_after = Pt(0)
            p_img.paragraph_format.line_spacing = 1.0
            p_img.paragraph_format.keep_with_next = True
            p_img.add_run().add_picture(img_path, width=Inches(width_inches))

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(4)
        p_cap.paragraph_format.space_after = Pt(10)
        run_cap = p_cap.add_run(caption_text)
        run_cap.bold = True
        run_cap.font.name = 'Times New Roman'
        run_cap.font.size = Pt(11)
        run_cap.font.color.rgb = RGBColor(0, 0, 0)

    # HEADER & THÔNG TIN DỰ ÁN
    p_title1 = doc.add_paragraph()
    p_title1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title1.paragraph_format.space_after = Pt(2)
    r1 = p_title1.add_run("BÁO CÁO THỰC HÀNH LAB 2 - DỰ ÁN JAVA 1 (JAV102)")
    r1.bold = True
    r1.font.size = Pt(16)
    r1.font.color.rgb = RGBColor(0, 51, 102)

    p_title2 = doc.add_paragraph()
    p_title2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title2.paragraph_format.space_after = Pt(12)
    r2 = p_title2.add_run("ĐỀ TÀI: WEBSITE BÁN VỢT CẦU LÔNG VÀ DỊCH VỤ KỸ THUẬT (BADMINTON SHOP)")
    r2.bold = True
    r2.font.size = Pt(13)
    r2.font.color.rgb = RGBColor(180, 0, 0)

    # Bảng thông tin dự án
    meta_table = doc.add_table(rows=4, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(meta_table, "CCCCCC", "4")

    meta_data = [
        ("Môn học & Mã môn:", "Dự án Java 1 - JAV102 (Học kỳ Fall 2026)"),
        ("Kiến trúc triển khai:", "Mô hình 3 tầng (3-Tier) - Web Server Tomcat 10+ - SQL Server Database"),
        ("Cơ sở dữ liệu:", "Microsoft SQL Server 2022 (BadmintonShopDB - 33 bảng vật lý chuẩn 3NF)"),
        ("Công nghệ & Framework:", "Java 21, Jakarta Servlet 6.0 / JSP 3.1 / JSTL 3.0.1, HikariCP 5.1.0, mssql-jdbc 13.4.0, PBKDF2WithHmacSHA256, JSON UTF-8 thuần, VietQR API")
    ]

    col_widths_meta = [Inches(2.2), Inches(4.4)]
    for i, (k, v) in enumerate(meta_data):
        row = meta_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = col_widths_meta[0]
        c1.width = col_widths_meta[1]
        set_cell_background(c0, "F0F4F8")
        
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(k)
        r0.bold = True
        r0.font.size = Pt(11)
        r0.font.color.rgb = RGBColor(0, 51, 102)

        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(v)
        r1.font.size = Pt(11)

    p_sp1 = doc.add_paragraph()
    p_sp1.paragraph_format.space_before = Pt(8)
    p_sp1.paragraph_format.space_after = Pt(2)
    r_sp1 = p_sp1.add_run("DANH SÁCH THÀNH VIÊN NHÓM THỰC HIỆN:")
    r_sp1.bold = True
    r_sp1.font.color.rgb = RGBColor(0, 51, 102)

    # Bảng thành viên nhóm 4 cột, 4 dòng
    team_table = doc.add_table(rows=4, cols=4)
    team_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(team_table, "CCCCCC", "4")

    headers_team = ["STT", "Chức vụ", "MSSV", "Họ Và Tên"]
    team_rows = [
        ["1", "Nhóm Trưởng", "TD 01666", "Nguyễn Tiến Đạt"],
        ["2", "Thành Viên", "TD 01725", "Nguyễn Tấn Hưng"],
        ["3", "Thành Viên", "TD 01722", "Nguyễn Văn Phong"]
    ]

    col_widths_team = [Inches(0.8), Inches(1.8), Inches(1.6), Inches(2.5)]

    for j, h_text in enumerate(headers_team):
        cell = team_table.rows[0].cells[j]
        cell.width = col_widths_team[j]
        set_cell_background(cell, "2E75B6")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.space_before = Pt(3)
        run = p.add_run(h_text)
        run.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)
        run.font.size = Pt(11)

    for i, row_data in enumerate(team_rows):
        for j, val in enumerate(row_data):
            cell = team_table.rows[i + 1].cells[j]
            cell.width = col_widths_team[j]
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(2)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if j < 3 else WD_ALIGN_PARAGRAPH.LEFT
            run = p.add_run(val)
            run.font.size = Pt(11)
            if j == 1 and val == "Nhóm Trưởng":
                run.bold = True

    p_loc = doc.add_paragraph()
    p_loc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_loc.paragraph_format.space_before = Pt(16)
    p_loc.paragraph_format.space_after = Pt(4)
    r_loc = p_loc.add_run("TP. HỒ CHÍ MINH, THÁNG 11 NĂM 2026")
    r_loc.bold = True
    r_loc.font.size = Pt(11)
    r_loc.font.color.rgb = RGBColor(0, 51, 102)

    doc.add_page_break()

    # BÀI 1: XÁC ĐỊNH ENTITY & RELATIONSHIP
    add_h1("BÀI 1 (2 ĐIỂM): XÁC ĐỊNH ENTITY & RELATIONSHIP")
    p = doc.add_paragraph()
    p.add_run("Dựa trên đề xuất phân tích nghiệp vụ thực tế của hệ thống Website Bán Vợt Cầu Lông Badminton Shop và mã nguồn cơ sở dữ liệu Microsoft SQL Server (database.sql), nhóm tiến hành xác định danh mục các thực thể cốt lõi, thuộc tính chuẩn hóa và các mối quan hệ nghiệp vụ hai chiều:")

    add_h2("1.1. Danh sách các Thực thể (Entities) chính và Thuộc tính chi tiết (5 - 7 thuộc tính/entity)")

    entities_info = [
        ("1. NGUOI_DUNG / USERS (Tài khoản người dùng hệ thống)", [
            ("MaNguoiDung", "int identity", "PK - Mã định danh duy nhất của người dùng."),
            ("Email", "varchar(100) unique", "Email đăng nhập, ràng buộc UNIQUE, định dạng Regex chuẩn."),
            ("MatKhau", "varchar(255)", "Mật khẩu băm một chiều PBKDF2WithHmacSHA256 kèm Salt ngẫu nhiên."),
            ("HoTen", "nvarchar(100)", "Họ và tên đầy đủ của khách hàng hoặc quản trị viên."),
            ("SoDienThoai", "varchar(15)", "Số điện thoại liên hệ (UserDAO kiểm tra trùng khi đăng ký Customer)."),
            ("VaiTro", "nvarchar(50)", "Phân quyền RBAC chuẩn CSDL: 'Admin', 'Customer' (Admin kiêm /technician)."),
            ("TrangThai", "nvarchar(20)", "Trạng thái tài khoản: 'Active' (Hoạt động), 'Locked' (Khóa)."),
            ("DiemThuong", "int", "Điểm tích lũy khi mua sắm để quy đổi quà/giảm giá.")
        ]),
        ("2. DANH_MUC / CATEGORIES (Danh mục phân loại dụng cụ cầu lông)", [
            ("MaDanhMuc", "int identity", "PK - Mã định danh danh mục hàng hóa."),
            ("TenDanhMuc", "nvarchar(100)", "Tên danh mục: Vợt Cầu Lông Yonex, Victor, Li-Ning, Mizuno, Apacs."),
            ("MoTa", "nvarchar(500)", "Mô tả chi tiết phân loại và chính sách bảo hành theo nhóm.")
        ]),
        ("3. SAN_PHAM / PRODUCTS (Kho 100 mẫu vợt cầu lông thực chiến)", [
            ("MaSanPham", "int identity", "PK - Mã định danh sản phẩm vợt/phụ kiện."),
            ("TenSanPham", "nvarchar(200)", "Tên thương mại: Yonex Astrox 100ZZ, Victor Auraspeed, Apacs Z Ziggler..."),
            ("Gia", "decimal(18,2)", "Giá bán niêm yết chính hãng (VND)."),
            ("SoLuongTon", "int", "Số lượng vợt tồn kho thực tế sẵn sàng xuất bán."),
            ("ThuongHieu", "nvarchar(100)", "Thương hiệu sản xuất: Yonex, Victor, Li-Ning, Mizuno, Apacs."),
            ("TrongLuong", "nvarchar(50)", "Thông số trọng lượng thực chiến: 3U (85-89g), 4U (80-84g), 5U (75-79g)."),
            ("DoCung", "nvarchar(50)", "Độ cứng đũa vợt: Dẻo, Trung bình, Cứng, Siêu cứng."),
            ("LoaiVot", "nvarchar(50)", "Lối chơi phù hợp: Thiên công, Thiên thủ, Cân bằng."),
            ("DacTinhThucChien", "nvarchar(max)", "Mô tả đặc tính công thủ, lực căng an toàn và độ ổn định khung vợt."),
            ("MaDanhMuc", "int", "FK - Tham chiếu đến bảng DANH_MUC(MaDanhMuc).")
        ]),
        ("4. DON_HANG / ORDERS (Đơn đặt hàng mua sắm)", [
            ("MaDonHang", "int identity", "PK - Mã định danh duy nhất của đơn hàng."),
            ("TongTien", "decimal(18,2)", "Tổng giá trị thanh toán của đơn sau khi trừ khuyến mãi."),
            ("TrangThaiDonHang", "nvarchar(50)", "Trạng thái: 'Chờ xác nhận', 'Đang xử lý', 'Đang giao hàng', 'Hoàn thành', 'Đã hủy'."),
            ("DiaChiGiaoHang", "nvarchar(255)", "Địa chỉ chi tiết nhận hàng (theo 34 đơn vị cấp tỉnh mới)."),
            ("SoDienThoaiNhan", "varchar(15)", "Số điện thoại người nhận hàng."),
            ("PhuongThucThanhToan", "nvarchar(50)", "Hình thức: 'COD', 'Chuyển khoản QR'."),
            ("TrangThaiThanhToan", "nvarchar(50)", "Tình trạng tiền: 'Chưa thanh toán', 'Chờ xác nhận', 'Đã thanh toán', 'Từ chối'."),
            ("NgayDat", "datetime", "Thời điểm đặt hàng thành công."),
            ("MaNguoiDung", "int", "FK - Tham chiếu người mua NGUOI_DUNG(MaNguoiDung)."),
            ("MaGiamGia", "int", "FK - Tham chiếu voucher MA_GIAM_GIA(MaGiamGia), cho phép NULL.")
        ]),
        ("5. CHI_TIET_DON_HANG / ORDER_DETAILS (Chi tiết các mặt hàng trong đơn)", [
            ("MaChiTietDonHang", "int identity", "PK - Mã dòng chi tiết đơn hàng."),
            ("SoLuong", "int", "Số lượng vợt đặt mua (ràng buộc CHECK SoLuong > 0)."),
            ("GiaBan", "decimal(18,2)", "Giá bán tại thời điểm mua (Snapshot Price - tránh sai lệch sau này)."),
            ("MaDonHang", "int", "FK - Tham chiếu bảng DON_HANG(MaDonHang) ON DELETE CASCADE."),
            ("MaSanPham", "int", "FK - Tham chiếu bảng SAN_PHAM(MaSanPham).")
        ]),
        ("6. THANH_TOAN / PAYMENTS (Giao dịch tài chính thanh toán)", [
            ("MaThanhToan", "int identity", "PK - Mã định danh giao dịch thanh toán."),
            ("MaGiaoDich", "varchar(100)", "Mã tra cứu giao dịch ngân hàng / VietQR Transfer ID."),
            ("PhuongThucThanhToan", "nvarchar(50)", "Kênh thanh toán thực tế (VietQR, COD, Chuyển khoản, Ví)."),
            ("TrangThai", "nvarchar(50)", "Trạng thái giao dịch: 'Chưa thanh toán', 'Đã thanh toán', 'Thất bại'."),
            ("ThoiGianThanhToan", "datetime", "Thời điểm giao dịch thành công."),
            ("MaDonHang", "int", "FK, UNIQUE - Tham chiếu 1-1 với đơn hàng DON_HANG(MaDonHang).")
        ]),
        ("7. HOA_DON / INVOICES (Hóa đơn điện tử chuẩn FRS)", [
            ("MaHoaDon", "int identity", "PK - Mã định danh hóa đơn GTGT."),
            ("SoHoaDon", "varchar(50) unique", "Số hóa đơn chính thức (UNIQUE, tăng tuần tự)."),
            ("MauSo", "varchar(20)", "Ký hiệu mẫu số hóa đơn điện tử: '01GTKT0/001'."),
            ("KyHieu", "varchar(20)", "Ký hiệu phát hành hóa đơn: 'SM/26E'."),
            ("MaTraCuu", "varchar(50) unique", "Mã bảo mật tra cứu hóa đơn trực tuyến trên cổng FRS."),
            ("TenKhachHang", "nvarchar(100)", "Họ tên khách hàng ghi trên hóa đơn."),
            ("SoDienThoaiKhachHang", "varchar(20)", "Số điện thoại người mua trên hóa đơn."),
            ("MaDonHang", "int", "FK, UNIQUE - Ràng buộc 1-1 với DON_HANG(MaDonHang).")
        ]),
        ("8. BAO_HANH_SAN_PHAM / WARRANTIES (Bảo hành điện tử mã khắc Laser FRS)", [
            ("MaBaoHanh", "int identity", "PK - Mã hồ sơ bảo hành điện tử."),
            ("SerialVot", "varchar(100) unique", "Mã khắc Laser trên nón vợt (Cone Code FRS) - UNIQUE chống giả."),
            ("TenSanPham", "nvarchar(200)", "Tên cây vợt được kích hoạt bảo hành."),
            ("NgayKichHoat", "datetime", "Thời điểm kích hoạt bảo hành điện tử chính hãng."),
            ("ThoiHanThang", "int", "Thời gian bảo hành theo tháng (12 tháng tiêu chuẩn)."),
            ("TrangThai", "nvarchar(50)", "Trạng thái: 'HIEU_LUC', 'DANG_XU_LY', 'DUOC_BAO_HANH', 'TU_CHOI_BAO_HANH' / 'TU_CHOI_DO_VA_CHAM', 'HET_HAN'."),
            ("MaSanPham", "int", "FK - Tham chiếu mẫu vợt SAN_PHAM(MaSanPham)."),
            ("MaDonHang", "int", "FK - Tham chiếu đơn hàng DON_HANG(MaDonHang).")
        ]),
        ("9. DICH_VU_DAN_CUOC / STRINGING_SERVICES (Dịch vụ kỹ thuật căng cước vợt theo lbs)", [
            ("MaPhieuDan", "int identity", "PK - Mã phiếu tiếp nhận căng cước."),
            ("TenKhachHang", "nvarchar(150)", "Họ tên khách hàng yêu cầu đan vợt."),
            ("SoDienThoai", "varchar(20)", "Số điện thoại khách hàng nhận tin thông báo."),
            ("TenVot", "nvarchar(200)", "Tên cây vợt mang tới đan."),
            ("LoaiCuoc", "nvarchar(100)", "Loại cước lựa chọn: Yonex BG65, BG65Ti, BG80, BG66 Ultimax."),
            ("SoKyCangKg", "decimal(4,1)", "Lực căng quy đổi theo kilogam (VD: 10.5 kg)."),
            ("SoKyCangLbs", "decimal(4,1)", "Lực căng chuẩn lbs quy đổi từ kg (1 kg = 2.20462 lbs)."),
            ("KieuDan", "nvarchar(50)", "Kỹ thuật đan: '4 Nút' hoặc '2 Nút'."),
            ("TongChiPhi", "decimal(18,2)", "Tiền công đan + tiền cước."),
            ("TrangThai", "nvarchar(50)", "Trạng thái: 'CHO_BAO_GIA', 'CHO_THANH_TOAN', 'DA_THANH_TOAN', 'TIEP_NHAN', 'DANG_DAN', 'HOAN_THANH', 'DA_TRA_KHACH'."),
            ("MaKhachHang", "int", "FK - Tham chiếu khách hàng NGUOI_DUNG(MaNguoiDung).")
        ]),
        ("10. MA_GIAM_GIA / VOUCHERS (Voucher khuyến mãi)", [
            ("MaGiamGia", "int identity", "PK - Mã voucher trong hệ thống."),
            ("MaCode", "varchar(50) unique", "Mã coupon nhập lúc thanh toán: 'YONEX2026', 'TRIANVIP'."),
            ("GiaTriGiam", "decimal(18,2)", "Giá trị tiền mặt giảm hoặc % giảm giá."),
            ("LoaiGiamGia", "int", "0: Giảm trừ tiền mặt trực tiếp (VND), 1: Giảm theo phần trăm (%)."),
            ("DonToiThieu", "decimal(18,2)", "Giá trị đơn hàng tối thiểu để được áp dụng voucher."),
            ("SoLuongDung", "int", "Số lượt đã áp dụng thành công."),
            ("NgayHetHan", "datetime", "Thời hạn kết thúc hiệu lực của chương trình khuyến mãi.")
        ]),
        ("11. NHA_CUNG_CAP / SUPPLIERS (Nhà phân phối cung ứng)", [
            ("MaNCC", "int identity", "PK - Mã nhà phân phối ủy quyền."),
            ("MaNhaCungCap", "nvarchar(50) unique", "Mã ký hiệu nhà cung ứng (VD: 'NCC-YONEX-VN')."),
            ("TenNCC", "nvarchar(255)", "Tên nhà phân phối chính thức: Sunrise Sports, Lining VN..."),
            ("SoDienThoai", "varchar(20)", "Đường dây nóng đại diện kinh doanh."),
            ("Email", "varchar(100)", "Email đặt hàng nhập khẩu chính ngạch."),
            ("DiaChi", "nvarchar(500)", "Địa chỉ trụ sở văn phòng nhà phân phối.")
        ]),
        ("12. PHIEU_NHAP_KHO / IMPORT_RECEIPTS (Quản lý nhập hàng và giá vốn)", [
            ("MaPhieuNhap", "int identity", "PK - Mã phiếu nhập kho."),
            ("NgayNhap", "datetime", "Thời điểm nhập kho hàng hóa."),
            ("TongTienNhap", "decimal(18,2)", "Tổng chi phí vốn nhập kho lô vợt."),
            ("TrangThaiThanhToan", "varchar(50)", "Tình trạng thanh toán: 'DA_THANH_TOAN', 'CHUA_THANH_TOAN'."),
            ("MaNCC", "int", "FK - Tham chiếu đối tác cung cấp NHA_CUNG_CAP(MaNCC).")
        ])
    ]

    for ename, attrs in entities_info:
        p_ent = doc.add_paragraph()
        p_ent.paragraph_format.space_before = Pt(6)
        p_ent.paragraph_format.space_after = Pt(2)
        r_ent = p_ent.add_run(f"• {ename}:")
        r_ent.bold = True
        r_ent.font.color.rgb = RGBColor(0, 51, 102)

        for col, dtype, desc in attrs:
            p_att = doc.add_paragraph()
            p_att.paragraph_format.left_indent = Inches(0.3)
            p_att.paragraph_format.space_after = Pt(1)
            r_c = p_att.add_run(f"- {col} ")
            r_c.bold = True
            r_t = p_att.add_run(f"({dtype}): ")
            r_t.italic = True
            r_d = p_att.add_run(desc)

    add_h2("1.2. Xác định Mối quan hệ giữa các Thực thể (Relationships: 1-1, 1-N, N-N)")
    p = doc.add_paragraph()
    p.add_run("Toàn bộ các mối quan hệ nghiệp vụ giữa các thực thể chính được xác định rõ ràng:")

    relationships_list = [
        ("NGUOI_DUNG - DON_HANG", "Quan hệ 1 - N", "Một người dùng có thể thực hiện đặt nhiều đơn hàng trong lịch sử mua sắm; mỗi đơn hàng thuộc về đúng 1 người mua."),
        ("DON_HANG - CHI_TIET_DON_HANG", "Quan hệ 1 - N", "Một đơn hàng bao gồm nhiều dòng chi tiết sản phẩm; mỗi dòng chi tiết gắn chặt với đúng 1 đơn hàng xác định."),
        ("SAN_PHAM - CHI_TIET_DON_HANG", "Quan hệ 1 - N", "Một sản phẩm vợt có thể xuất hiện trong nhiều dòng chi tiết của nhiều đơn hàng khác nhau."),
        ("DON_HANG - SAN_PHAM", "Quan hệ N - N (Nhiều - Nhiều)", "Được phân rã thông qua thực thể kết hợp trung gian CHI_TIET_DON_HANG để đảm bảo chuẩn hóa 3NF."),
        ("DANH_MUC - SAN_PHAM", "Quan hệ 1 - N", "Một danh mục (Vợt cầu lông, Cước, Túi vợt) chứa nhiều sản phẩm; mỗi sản phẩm thuộc về duy nhất 1 danh mục chính."),
        ("DON_HANG - THANH_TOAN", "Quan hệ 1 - 1", "Mỗi đơn hàng có đúng 1 bản ghi xác nhận giao dịch thanh toán tài chính (COD hoặc Chuyển khoản QR)."),
        ("DON_HANG - HOA_DON", "Quan hệ 1 - 1", "Mỗi đơn hàng hoàn thành được xuất duy nhất 1 hóa đơn điện tử hợp lệ mang mã tra cứu FRS."),
        ("MA_GIAM_GIA - DON_HANG", "Quan hệ 1 - N", "Một voucher có thể áp dụng cho nhiều đơn hàng; mỗi đơn hàng chỉ được sử dụng tối đa 1 mã giảm giá."),
        ("SAN_PHAM - BAO_HANH_SAN_PHAM", "Quan hệ 1 - N", "Một mẫu vợt có nhiều cây vợt xuất xưởng, mỗi cây vợt mang 1 mã khắc Laser nón vợt (SerialVot) và phiếu bảo hành riêng."),
        ("SAN_PHAM - DANH_GIA", "Quan hệ 1 - N", "Một cây vợt có thể nhận được nhiều bài đánh giá và chấm sao từ cộng đồng người chơi cầu lông."),
        ("NGUOI_DUNG - DICH_VU_DAN_CUOC", "Quan hệ 1 - N", "Một khách hàng có thể gửi căng cước cho nhiều cây vợt khác nhau theo nhiều đợt hẹn."),
        ("NGUOI_DUNG - GIO_HANG", "Quan hệ 1 - 1", "Mỗi người dùng sở hữu duy nhất 1 giỏ hàng cá nhân lưu trữ các món hàng dự kiến mua."),
        ("GIO_HANG - CHI_TIET_GIO_HANG", "Quan hệ 1 - N", "Một giỏ hàng chứa nhiều món hàng dự kiến mua."),
        ("NHA_CUNG_CAP - PHIEU_NHAP_KHO", "Quan hệ 1 - N", "Một đối tác phân phối cung cấp nhiều lô hàng theo các đợt nhập kho khác nhau."),
        ("PHIEU_NHAP_KHO - CHI_TIET_PHIEU_NHAP", "Quan hệ 1 - N", "Một phiếu nhập kho chứa nhiều dòng sản phẩm nhập; mỗi dòng chi tiết thuộc đúng 1 phiếu nhập.")
    ]

    for rel_name, rel_type, rel_desc in relationships_list:
        p_rel = doc.add_paragraph()
        p_rel.paragraph_format.left_indent = Inches(0.2)
        p_rel.paragraph_format.space_after = Pt(2)
        r_rn = p_rel.add_run(f"• {rel_name} [ {rel_type} ]: ")
        r_rn.bold = True
        r_rn.font.color.rgb = RGBColor(0, 51, 102)
        p_rel.add_run(rel_desc)

    add_h2("1.3. Biện luận Thiết kế Quan hệ CSDL (Rationale & Justification)")
    p = doc.add_paragraph()
    p.add_run("Việc thiết lập các mối quan hệ trên được chứng minh dựa trên các nguyên tắc khoa học dữ liệu và yêu cầu nghiệp vụ thực tế:\n"
              "1. Triệt tiêu quan hệ Nhiều - Nhiều (N - N): Các mối quan hệ N-N kinh điển giữa Đơn hàng - Sản phẩm và Phiếu nhập kho - Sản phẩm đều được hóa giải bằng hai thực thể kết hợp trung gian là CHI_TIET_DON_HANG và CHI_TIET_PHIEU_NHAP. Thiết kế này tuân thủ chuẩn hóa dạng 3 (3NF), ngăn chặn triệt để hiện tượng dư thừa dữ liệu lặp lại.\n"
              "2. Bảo toàn lịch sử tài chính bằng kỹ thuật Snapshot Giá: Giá bán tại thời điểm mua (GiaBan) được lưu độc lập tại CHI_TIET_DON_HANG, không dùng phép tham chiếu động `SAN_PHAM.Gia`. Nhờ đó, khi cửa hàng điều chỉnh giá niêm yết trong tương lai, toàn bộ báo cáo doanh thu và lịch sử đơn hàng cũ vẫn chính xác 100%.\n"
              "3. Tách biệt Hóa đơn và Thanh toán độc lập: Đơn hàng (DON_HANG) đóng vai trò trung tâm nghiệp vụ. Thực thể THANH_TOAN quản lý trạng thái luồng tiền ngân hàng/VietQR, trong khi HOA_DON phục vụ nghĩa vụ thuế GTGT và xuất hóa đơn Word (DOCX). Tách biệt hai thực thể này giúp hệ thống dễ dàng mở rộng thêm các cổng thanh toán mới mà không làm xáo trộn cấu trúc hóa đơn điện tử.")

    # BÀI 2: VẼ ERD LEVEL 1 & LEVEL 2
    add_h1("BÀI 2 (2 ĐIỂM): VẼ SƠ ĐỒ ERD LEVEL 1 & LEVEL 2")
    p = doc.add_paragraph()
    p.add_run("Nhóm tiến hành thiết kế và kết xuất trực quan toàn bộ cấu trúc cơ sở dữ liệu hệ thống Website Bán Vợt Cầu Lông Badminton Shop theo chuẩn phong cách Microsoft SQL Server Designer (viền đen sắc nét trên nền trắng kèm lưới mờ chuẩn giáo trình):")

    add_h2("2.1. Sơ đồ ERD Level 1: Mức Khái niệm (Conceptual Entity Relationship Diagram)")
    p = doc.add_paragraph()
    p.add_run("Sơ đồ ERD Level 1 bao phủ đầy đủ toàn bộ 33 thực thể của hệ thống BadmintonShopDB (đồng bộ 100% với Database/database.sql) theo bố cục 6 cột cân đối, tối ưu hóa các đường liên kết trực giao vuông góc, tuyệt đối không cắt qua thân bất kỳ khối thực thể nào. Toàn bộ nhãn quan hệ (1-1, 1-N, thực thể nối N-N) và mô tả nghiệp vụ tiếng Việt được thể hiện mạch lạc:")

    add_image_with_caption("docs/LAB2/erd_level_1_conceptual.png", "Hình 2.1: erd_level_1_conceptual.png - Sơ đồ Thực thể Quan hệ Mức Khái niệm - ERD Level 1 (Đầy đủ 33 thực thể - Quan hệ 1-1, 1-N, N-N)", width_inches=6.5)

    add_h2("2.2. Sơ đồ ERD Level 2: Mức Vật lý (Physical Relational Database Schema)")
    p = doc.add_paragraph()
    p.add_run("Sơ đồ ERD Level 2 được chuyển đổi 100% sang danh xưng tiếng Việt chuẩn mực, khớp tuyệt đối với toàn bộ 33 bảng trong mã nguồn CSDL Microsoft SQL Server thực tế (database.sql):\n"
              "• Tên bảng in hoa chuẩn CSDL: Đủ 33 bảng vật lý (16 bảng thương mại điện tử/dịch vụ ở Phần 1 và 17 bảng kho vận NCC/CMS/bảo mật/Admin Cockpit ở Phần 2).\n"
              "• Thuộc tính và kiểu dữ liệu tiếng Việt chính xác: Đầy đủ 100% cột PK, FK, kiểu dữ liệu, ràng buộc UNIQUE/IDENTITY theo đúng database.sql.\n"
              "• Bản số chuẩn hóa 1-1, 1-N, N-N (Crow's Foot Notation & Badge trực quan):\n"
              "  + Quan hệ 1 - 1 (Một - Một): Vạch kép (||) kèm nhãn đỏ [ 1 ] ở cả hai đầu liên kết (NGUOI_DUNG ↔ NGUOI_DUNG_PROFILE, NGUOI_DUNG ↔ GIO_HANG, DON_HANG ↔ THANH_TOAN, DON_HANG ↔ HOA_DON).\n"
              "  + Quan hệ 1 - N (Một - Nhiều): Vạch kép (||) kèm nhãn đỏ [ 1 ] ở đầu PK và chân quạ (>|) kèm nhãn xanh [ N ] ở đầu FK.\n"
              "  + Quan hệ N - N (Nhiều - Nhiều): Phân rã chuẩn 3NF thành 2 quan hệ 1-N thông qua 6 bảng trung gian (CHI_TIET_DON_HANG, CHI_TIET_GIO_HANG, HOA_DON_CHI_TIET, CHI_TIET_PHIEU_NHAP, SAN_PHAM_YEU_THICH, DANH_GIA).\n"
              "  + Quy ước nét vẽ trực quan: Nét liền thể hiện FK vật lý, nét đứt thể hiện liên kết logic theo ID nghiệp vụ.\n"
              "• Tách 2 ảnh liên kết dọc trực tiếp: Lược đồ tổng thể 33 bảng được cắt ngang qua 4 trục khóa ngoại nối thẳng từ cạnh dưới Phần 1 xuống cạnh trên Phần 2, giữ chữ lớn, sắc nét trên khổ trang A4:")

    add_joined_images_with_caption(
        ["docs/LAB2/erd_level_2_physical_part1.png", "docs/LAB2/erd_level_2_physical_part2.png"],
        "Hình 2.2: Sơ đồ Cơ sở Dữ liệu Quan hệ Mức Vật lý - ERD Level 2 (BadmintonShopDB - 33 bảng chuẩn 3NF)",
        width_inches=6.5,
    )

    # 2.3 TỪ ĐIỂN DỮ LIỆU - DATA DICTIONARY (ĐẦY ĐỦ 33 BẢNG ĐỒNG BỘ BÁO CÁO JAVA1)
    add_h2("2.3. Mô tả Chi tiết Cấu trúc các Bảng CSDL (Từ điển Dữ liệu - Data Dictionary)")
    p = doc.add_paragraph()
    p.add_run("Dưới đây là đặc tả chi tiết đầy đủ toàn bộ 33 bảng thực thể của cơ sở dữ liệu BadmintonShopDB từ mục 2.3.1 đến mục 2.3.33 (đồng bộ 100% với Báo Cáo JAVA1.docx và Database/database.sql), gồm 5 cột chuẩn (Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả):")

    # Tổng chiều rộng 9600 dxa (6.667" <= 6.67" vùng in A4 lề 0.8"), đảm bảo 3 cột đầu luôn nằm gọn 1 dòng
    col_widths_dict_dxa = (2400, 1920, 1260, 1720, 2300)
    headers_dict = ("Thuộc tính", "Kiểu dữ liệu", "Bắt buộc", "Ràng buộc", "Mô tả")

    for idx, (tbl_name, tbl_desc, cols_rows) in enumerate(ENTITIES_SCHEMA, start=1):
        add_h3(f"2.3.{idx}. Thực thể {tbl_name}")
        p_desc = doc.add_paragraph()
        p_desc.paragraph_format.space_after = Pt(3)
        p_desc.paragraph_format.keep_with_next = True
        prefix = f"{tbl_name}:"
        if tbl_desc.startswith(prefix):
            r_prefix = p_desc.add_run(f"• {prefix}")
            r_prefix.bold = True
            p_desc.add_run(tbl_desc[len(prefix):])
        else:
            p_desc.add_run(f"• {tbl_desc}")

        tbl_word = doc.add_table(rows=len(cols_rows) + 1, cols=5)
        tbl_word.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl_word.autofit = False
        set_table_borders(tbl_word, "B0C4DE", "4")

        tblPr = tbl_word._tbl.tblPr
        for tag in ("w:tblW", "w:tblLayout", "w:tblInd"):
            old = tblPr.find(qn(tag))
            if old is not None:
                tblPr.remove(old)
        tblW = OxmlElement("w:tblW")
        tblW.set(qn("w:w"), str(sum(col_widths_dict_dxa)))
        tblW.set(qn("w:type"), "dxa")
        tblPr.append(tblW)
        tblLayout = OxmlElement("w:tblLayout")
        tblLayout.set(qn("w:type"), "fixed")
        tblPr.append(tblLayout)

        tblGrid = tbl_word._tbl.tblGrid
        for gc in list(tblGrid):
            tblGrid.remove(gc)
        for w_dxa in col_widths_dict_dxa:
            gc = OxmlElement("w:gridCol")
            gc.set(qn("w:w"), str(w_dxa))
            tblGrid.append(gc)

        def _set_cell_w_dxa(cell, w_dxa):
            tcPr = cell._tc.get_or_add_tcPr()
            old_w = tcPr.find(qn("w:tcW"))
            if old_w is not None:
                tcPr.remove(old_w)
            tcW = OxmlElement("w:tcW")
            tcW.set(qn("w:w"), str(w_dxa))
            tcW.set(qn("w:type"), "dxa")
            tcPr.append(tcW)

        header_row = tbl_word.rows[0]
        trPr = header_row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

        for j, htext in enumerate(headers_dict):
            cell = header_row.cells[j]
            _set_cell_w_dxa(cell, col_widths_dict_dxa[j])
            set_cell_background(cell, "2E75B6")
            set_cell_margins(cell, top=80, bottom=80, left=45, right=45)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p_cell = cell.paragraphs[0]
            p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cell.paragraph_format.space_before = Pt(2)
            p_cell.paragraph_format.space_after = Pt(2)
            run = p_cell.add_run(htext)
            run.bold = True
            run.font.name = "Times New Roman"
            run.font.size = Pt(10)
            run.font.color.rgb = RGBColor(255, 255, 255)

        total_data = len(cols_rows)
        for r_idx, (attr, dtype, nullable, constraint, desc) in enumerate(cols_rows):
            row = tbl_word.rows[r_idx + 1]
            trPr_r = row._tr.get_or_add_trPr()
            trPr_r.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

            bg_color = "F9FBFC" if (r_idx % 2 == 1) else "FFFFFF"
            is_last_row = (r_idx == total_data - 1)
            is_key_cst = ("Khóa" in constraint) or ("UNIQUE" in constraint) or ("CHECK" in constraint)
            cell_vals = [
                (attr, True, RGBColor(0, 51, 102), WD_ALIGN_PARAGRAPH.LEFT),
                (dtype, False, RGBColor(30, 41, 59), WD_ALIGN_PARAGRAPH.LEFT),
                (nullable, False, RGBColor(30, 41, 59), WD_ALIGN_PARAGRAPH.CENTER),
                (constraint, False, RGBColor(153, 0, 0) if is_key_cst else RGBColor(30, 41, 59), WD_ALIGN_PARAGRAPH.LEFT),
                (desc, False, RGBColor(0, 0, 0), WD_ALIGN_PARAGRAPH.LEFT),
            ]

            for j, (text_val, is_bold, text_color, align) in enumerate(cell_vals):
                cell = row.cells[j]
                _set_cell_w_dxa(cell, col_widths_dict_dxa[j])
                set_cell_background(cell, bg_color)
                set_cell_margins(cell, top=55, bottom=55, left=45, right=45)
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                p_cell = cell.paragraphs[0]
                p_cell.alignment = align
                p_cell.paragraph_format.space_before = Pt(1)
                p_cell.paragraph_format.space_after = Pt(1)
                p_cell.paragraph_format.line_spacing = 1.08
                if is_last_row:
                    p_cell.paragraph_format.keep_with_next = True
                run = p_cell.add_run(text_val)
                run.bold = is_bold
                run.font.name = "Times New Roman"
                run.font.size = Pt(10)
                run.font.color.rgb = text_color

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(3)
        p_cap.paragraph_format.space_after = Pt(8)
        r_cap = p_cap.add_run(f"Bảng {idx}: Thực thể {tbl_name}")
        r_cap.italic = True
        r_cap.bold = True
        r_cap.font.name = "Times New Roman"
        r_cap.font.size = Pt(10.5)

    # BÀI 3: DÙNG CHATGPT HỖ TRỢ PHÂN TÍCH VÀ CẢI TIẾN
    add_h1("BÀI 3 (2 ĐIỂM): DÙNG CHATGPT / AI HỖ TRỢ PHÂN TÍCH VÀ TỐI ƯU HÓA CSDL")
    p = doc.add_paragraph()
    p.add_run("Để nâng cao chất lượng và độ bền vững của kiến trúc cơ sở dữ liệu, nhóm đã ứng dụng mô hình trí tuệ nhân tạo (AI / ChatGPT) đóng vai trò Chuyên gia Kiến trúc CSDL Cấp cao (Senior Database Architect) nhằm phản biện, rà soát lỗ hổng và đề xuất phương án cải tiến thiết kế:")

    add_h2("3.1. Dữ liệu đầu vào và Prompt chuyên gia gửi AI phân tích")
    p = doc.add_paragraph()
    p.add_run("Nhóm đã trích xuất toàn bộ cấu trúc DDL của các bảng từ sơ đồ ERD Level 2 và gửi kèm câu lệnh prompt chuyên sâu sau:\n")
    
    p_prompt = doc.add_paragraph()
    p_prompt.paragraph_format.left_indent = Inches(0.4)
    p_prompt.paragraph_format.right_indent = Inches(0.4)
    p_prompt.paragraph_format.space_before = Pt(4)
    p_prompt.paragraph_format.space_after = Pt(4)
    r_pr = p_prompt.add_run(
        "\"Bạn là Chuyên gia Kiến trúc Cơ sở Dữ liệu Cấp cao (Senior Database Architect). Dưới đây là lược đồ thiết kế CSDL quan hệ (ERD Level 2) cho hệ thống Website Bán Vợt Cầu Lông & Dịch vụ Kỹ thuật Badminton Shop chạy trên Microsoft SQL Server và Java Servlet MVC. "
        "Hãy đóng vai trò kiểm thử chất lượng dữ liệu: Rà soát toàn bộ các bảng, chỉ ra tối thiểu 5 điểm nghẽn hoặc lỗ hổng thiết kế (về tính toàn vẹn dữ liệu, rủi ro mất mát lịch sử tài chính, thiếu sót ràng buộc logic, hiệu năng truy vấn và bảo mật). Đề xuất giải pháp khắc phục chi tiết chuẩn 3NF để nhóm cải tiến hệ thống.\""
    )
    r_pr.italic = True
    r_pr.font.size = Pt(11)

    add_h2("3.2. Phản hồi của AI: Liệt kê 5 lỗi và điểm nghẽn thiết kế được phát hiện")
    p = doc.add_paragraph()
    p.add_run("Dưới đây là 5 phát hiện phản biện sắc bén từ AI mà nhóm đã tiếp nhận và ghi nhận:")

    ai_bugs = [
        ("Lỗ hổng 1: Sai lệch Doanh thu Lịch sử khi thay đổi Giá niêm yết (Price Drift Anomaly)",
         "Nếu bảng CHI_TIET_DON_HANG chỉ lưu MaSanPham và số lượng mà không lưu trường GiaBan (và không tách riêng HOA_DON / HOA_DON_CHI_TIET Snapshot), thì mỗi khi quản trị viên cập nhật giá vợt mới, tổng tiền các đơn hàng và hóa đơn GTGT trong quá khứ sẽ bị tính sai lệch, làm hỏng báo cáo PnL."),
        ("Lỗ hổng 2: Thiếu Non-Clustered Index trên các cột tra cứu tần suất cao",
         "Các truy vấn tra cứu đơn hàng theo MaNguoiDung/TrangThaiDonHang, lọc sản phẩm theo MaDanhMuc/Gia, tra cứu hóa đơn theo MaTraCuu và lọc thông báo chưa đọc diễn ra liên tục. Nếu thiếu các Non-Clustered Index chuyên dụng và UNIQUE Index trên NGUOI_DUNG(Email) / BAO_HANH_SAN_PHAM(SerialVot), SQL Server sẽ phải Table Scan gây nghẽn I/O."),
        ("Lỗ hổng 3: Thiếu ràng buộc CHECK ở tầng CSDL và kiểm soát dữ liệu biên",
         "Các cột nhạy cảm như VaiTro tài khoản, SoDiemDanhGia (1..5), SoLuong/DonGia chi tiết hóa đơn cần ràng buộc CHECK trực tiếp trong DDL SQL Server (kết hợp kiểm soát nghiệp vụ biên độ lực căng lbs/kg ở tầng Java Service/Servlet) để ngăn dữ liệu dị biệt lọt vào DB."),
        ("Lỗ hổng 4: Rủi ro Cascade Delete trên tài khoản người dùng làm mất vết giao dịch tài chính",
         "Nếu thiết lập `ON DELETE CASCADE` từ bảng NGUOI_DUNG xuống DON_HANG và HOA_DON, khi một tài khoản bị xóa sẽ kéo theo việc xóa sạch chứng từ đơn hàng và hóa đơn GTGT, vi phạm nguyên tắc kiểm toán tài chính."),
        ("Lỗ hổng 5: Rủi ro Race Condition khi trừ tồn kho và lượt sử dụng Voucher Flash Sale",
         "Khi nhiều khách hàng cùng bấm đặt mua cùng một mẫu vợt cuối cùng hoặc cùng sử dụng 1 mã Flash Sale trong MA_GIAM_GIA, nếu kiểm tra và cập nhật tách rời nhau sẽ xảy ra tình trạng bán âm tồn kho hoặc vượt quá SoLuongDung.")
    ]

    for bname, bdesc in ai_bugs:
        p_b = doc.add_paragraph()
        p_b.paragraph_format.left_indent = Inches(0.2)
        p_b.paragraph_format.space_after = Pt(2)
        rbn = p_b.add_run(f"• {bname}: ")
        rbn.bold = True
        rbn.font.color.rgb = RGBColor(153, 0, 0)
        p_b.add_run(bdesc)

    add_h2("3.3. Phương án cải tiến và hiệu chỉnh ERD Level 2 dựa trên góp ý của AI")
    p = doc.add_paragraph()
    p.add_run("Tiếp thu các khuyến nghị chuyên môn của AI, nhóm đã đối chiếu và triển khai đầy đủ các cơ chế chuẩn hóa trực tiếp vào Database/database.sql và tầng DAO:\n"
              "1. Áp dụng Snapshot Giá & Chứng từ: Bổ sung `GiaBan DECIMAL(18,2) NOT NULL` tại `CHI_TIET_DON_HANG`, đóng băng toàn bộ Snapshot người bán/người mua tại `HOA_DON` và `DonGia`/`TenSanPhamSnapshot` tại `HOA_DON_CHI_TIET` (cùng `DonGiaNhap` tại `CHI_TIET_PHIEU_NHAP`).\n"
              "2. Tối ưu 22 Non-Clustered Index trong `database.sql`: Bổ sung hệ thống chỉ mục `IX_NGUOI_DUNG_Username`, `IX_SAN_PHAM_MaDanhMuc`, `IX_SAN_PHAM_Gia`, `IX_DON_HANG_MaNguoiDung`, `IX_DON_HANG_TrangThai`, `IX_HOA_DON_MaTraCuu`, `IX_PASSWORD_RESET_TOKEN_Hash`... kết hợp các chỉ mục `UNIQUE` tự động trên `NGUOI_DUNG(Email)` và `BAO_HANH_SAN_PHAM(SerialVot)`.\n"
              "3. Thiết lập ràng buộc CHECK chuẩn SQL Server: Khai báo `CHECK (VaiTro IN ('Admin', 'Customer'))` trên `NGUOI_DUNG`, `CHECK(SoDiemDanhGia BETWEEN 1 AND 5)` trên `DANH_GIA`, `CHECK(SoLuong > 0 / DonGia >= 0 / ThanhTien >= 0)` trên `HOA_DON_CHI_TIET`, kết hợp kiểm soát biên độ lực căng `kg/lbs` tại tầng Java Service/Servlet (`DichVuDanCuoc`).\n"
              "4. Kiểm soát luật toàn vẹn tham chiếu (Referential Integrity): Áp dụng `ON DELETE NO ACTION` (mặc định SQL Server) từ `NGUOI_DUNG` sang `DON_HANG` và `HOA_DON` (kết hợp Soft Delete `TrangThai = 'Locked'` / `'Hidden'`); chỉ dùng `ON DELETE CASCADE` cho thực thể phụ thuộc trực tiếp (`GIO_HANG`, `CHI_TIET_GIO_HANG`, `CHI_TIET_DON_HANG`, `THANH_TOAN`, `HOA_DON_CHI_TIET`, `THONG_BAO`) và `ON DELETE SET NULL` cho nhật ký (`TIN_NHAN_ADMIN`, `ADMIN_REACT_AUDIT_LOG`).\n"
              "5. Khóa đồng thời nguyên tử (Atomic Concurrency & Idempotency): Trong `OrderDAO.placeOrder()`, thực thi cập nhật có điều kiện trong một ACID Transaction duy nhất (`UPDATE SAN_PHAM SET SoLuongTon = SoLuongTon - ? WHERE MaSanPham = ? AND SoLuongTon >= ?` và `UPDATE MA_GIAM_GIA SET SoLuongDung = SoLuongDung - 1 WHERE MaGiamGia = ? AND SoLuongDung > 0`), kết hợp `checkoutToken` chống gửi trùng đơn.")

    add_h2("3.4. Báo cáo đánh giá: “AI đã giúp nhóm cải thiện thiết kế CSDL như thế nào?”")
    p = doc.add_paragraph()
    p.add_run(
        "Việc ứng dụng trí tuệ nhân tạo (AI) trong quá trình thiết kế cơ sở dữ liệu đã mang lại cho nhóm sinh viên những giá trị đột phá vượt xa phương pháp tự học truyền thống:\n\n"
        "Thứ nhất, nâng cao góc nhìn kiến trúc chuyên nghiệp: Sinh viên thường chỉ tập trung vào việc tạo đủ bảng và nối được khóa ngoại sao cho ứng dụng chạy được (functional perspective). AI đã đóng vai trò như một kiến trúc sư trưởng kỳ cựu, buộc nhóm phải nhìn nhận CSDL dưới lăng kính bảo toàn dữ liệu lịch sử tài chính, an toàn giao dịch đồng thời và phòng vệ các tình huống biên (edge cases) mà một người mới học rất dễ bỏ qua.\n\n"
        "Thứ hai, phát hiện sớm các lỗ hổng tốn kém: Những lỗi thiết kế như thiếu trường Snapshot Giá hay Cascade Delete sai vị trí là những lỗi cực kỳ nguy hiểm. Nếu không phát hiện ở giai đoạn thiết kế CSDL này mà để đến khi hệ thống đã đi vào vận hành thực tế mới phát hiện, chi phí tái cấu trúc mã nguồn Java và chuyển đổi dữ liệu (data migration) sẽ vô cùng tốn kém và phức tạp. AI đã giúp nhóm 'sửa sai ở chi phí rẻ nhất'.\n\n"
        "Thứ ba, chuẩn hóa tư duy lập trình và thiết kế dữ liệu: Nhờ sự phản biện của AI, các thành viên trong nhóm đã nắm vững bản chất vì sao cần đặt ràng buộc CHECK ở tầng cơ sở dữ liệu thay vì chỉ kiểm tra ở tầng JavaScript Client, hiểu rõ cơ chế hoạt động của Non-Clustered Index trên SQL Server và nâng cao năng lực chuẩn hóa dữ liệu 3NF chuẩn mực phục vụ bảo vệ đồ án tốt nghiệp sau này."
    )

    # BÀI 4: MÔ HÌNH TRIỂN KHAI VÀ LƯU ĐỒ (FLOWCHART) - ĐẦY ĐỦ 4 YÊU CẦU ĐỀ BÀI
    add_h1("BÀI 4 (2 ĐIỂM): XÂY DỰNG MÔ HÌNH TRIỂN KHAI VÀ LƯU ĐỒ (FLOWCHART)")
    p = doc.add_paragraph()
    p.add_run("Mô hình kiến trúc triển khai hệ thống Website Bán Vợt Cầu Lông Badminton Shop được quy hoạch theo chuẩn Enterprise 3 tầng (3-Tier Deployment Architecture), đảm bảo sự phân tách độc lập giữa tầng giao diện, tầng xử lý nghiệp vụ và tầng lưu trữ dữ liệu an toàn:")

    add_h2("4.1. Vẽ mô hình triển khai Web Browser – Web Server – Database")
    add_image_with_caption("docs/LAB2/mo_hinh_trien_khai_3_tier.png", "Hình 4.1: mo_hinh_trien_khai_3_tier.png - Mô hình Kiến trúc Triển khai Dự án 3 Tầng (Client Web Browser - Web Server Tomcat - Database SQL Server)", width_inches=6.5)

    add_h2("4.2. Chỉ rõ công nghệ ở từng lớp (Browser – Server – Database)")
    p_tech = doc.add_paragraph()
    p_tech.add_run(
        "Cấu hình công nghệ chi tiết được định danh chính xác tại từng tầng kiến trúc:\n\n"
        "1. Tầng Trình Diễn (Browser - Client Tier):\n"
        "• Thiết bị & Trình duyệt: Máy tính để bàn (PC), Laptop, Điện thoại thông minh chạy các trình duyệt web hiện đại (Google Chrome, Microsoft Edge, Safari, Firefox).\n"
        "• Công nghệ Frontend: HTML5 Semantic chuẩn cấu trúc SEO, CSS3 Modular kết hợp hệ thống lưới Bootstrap 5 Grid System tạo giao diện Responsive thích ứng đa kích thước màn hình.\n"
        "• JavaScript ES6: Module hóa mã nguồn với `cart-manager.js` (quản lý giỏ hàng và đồng bộ Server), `app-error.js` (xử lý lỗi biên chuẩn hóa) cùng 143 trang giao diện `.jsp` (`client/`, `admin/`, `technician/`).\n"
        "• Tương tác bất đồng bộ: Kỹ thuật AJAX & Fetch API trao đổi JSON UTF-8 thuần không cần tải lại toàn bộ trang (lọc 100 mẫu vợt tức thì, tạo mã VietQR động, tra cứu công nợ, trợ lý AI Copilot).\n\n"
        "2. Tầng Ứng Dụng (Server - Application Tier):\n"
        "• Máy chủ ứng dụng (Web Container): Apache Tomcat 10.1+ vận hành trên nền tảng Java 21 (Jakarta Servlet 6.0 / JSP 3.1 / JSTL 3.0.1).\n"
        "• Chuỗi bộ lọc an ninh (Filter Chain): 8 Filter kết hợp `XSSRequestWrapper` (9 lớp trong `com.javaweb.filter`): `EncodingFilter` (UTF-8), `SecurityFilter` (HTTP security headers), `CSRFFilter` (token chống giả mạo request), `XSSFilter` (lọc mã độc qua `XSSRequestWrapper`), `RateLimitFilter` (chống spam/DoS), `AuthFilter` (kiểm soát phân quyền RBAC `Admin`/`Customer` và route `/technician`), `RequestTracingFilter` và `VersionRoutingFilter`.\n"
        "• Bộ điều khiển Controllers (64 Servlets): Gồm 61 Servlet trong `com.javaweb.servlet` (26 Admin Servlets) và 3 Servlet trong `com.javaweb.controller` (`NewsServlet`, `WishlistServlet`, `WishlistsServlet`). Tiêu biểu: Xác thực (`LoginServlet`, `RegisterServlet`), Bán hàng & Công nợ (`ProductListServlet`, `CheckoutServlet`, `CustomerDebtServlet`), Kỹ thuật & Xuất chứng từ (`TechnicianServlet`, `InvoiceDocxExportServlet`), AI (`AICopilotServlet`).\n"
        "• Tầng dịch vụ (Service Layer): 11 lớp Service, tiêu biểu `PasswordUtil` (băm mật khẩu PBKDF2WithHmacSHA256 với 210.000 vòng lặp & salt 16 byte), `LoginSecurityManager` (khóa tạm 5 phút sau 5 lần sai), `DocxInvoiceService` (xuất hóa đơn `.docx` bằng `ZipOutputStream` + OpenXML), `ProvinceService` (chuẩn hóa 34 đơn vị cấp tỉnh & 3.321 đơn vị cấp xã sau sáp nhập 01/07/2025) và `AICopilotService`.\n"
        "• Cơ chế kết nối JDBC: Hồ bơi kết nối `HikariCP 5.1.0` kết hợp driver `mssql-jdbc 13.4.0` được quản lý vòng đời qua `DBConnection` và `DBConnectionPoolListener`, tái sử dụng kết nối an toàn.\n\n"
        "3. Tầng Dữ Liệu (Database - Data Tier):\n"
        "• Hệ quản trị CSDL quan hệ: Microsoft SQL Server 2022 (`BadmintonShopDB`, cổng TCP/IP 1433 tiêu chuẩn; `localhost:51173` tại môi trường local).\n"
        "• Cấu trúc thực thể: 33 bảng quan hệ tiếng Việt chuẩn hóa 3NF (16 bảng cốt lõi và 17 bảng kho vận/CMS/bảo mật/Admin), kết hợp 22 Non-Clustered Index, 2 Triggers, 2 Views và 2 Stored Procedures.\n"
        "• Tầng truy cập dữ liệu (DAO Pattern): 23 lớp DAO chuyên trách thực thi câu lệnh SQL qua `PreparedStatement` ngăn chặn SQL Injection.\n"
        "• Cơ chế toàn vẹn & Transaction: ACID Transactions (`setAutoCommit(false)`) đảm bảo trừ tồn kho, cập nhật lượt voucher và tạo đơn hàng/chi tiết/thanh toán đồng thời trong một giao dịch."
    )

    add_h2("4.3. Ghi rõ luồng giao tiếp Request / Response hai chiều chi tiết")
    p = doc.add_paragraph()
    p.add_run(
        "Chu trình luân chuyển dữ liệu giữa các tầng trong hệ thống diễn ra theo 6 bước chuẩn mực:\n"
        "1. Khởi tạo Request tại Client: Khi người dùng thao tác trên trình duyệt (ví dụ: bấm nút 'Xác nhận Đặt hàng'), trình duyệt đóng gói HTTP POST Request gửi tới URL `/checkout` kèm Cookie Session ID (`JSESSIONID`) và CSRF Token.\n"
        "2. Kiểm duyệt an ninh tại Filter Chain: Tomcat 10.1+ tiếp nhận request và đẩy qua chuỗi 8 Filter: `EncodingFilter` thiết lập UTF-8, `SecurityFilter` gắn security headers, `RateLimitFilter` kiểm tra tần suất, `CSRFFilter` xác thực token chống giả mạo, `XSSFilter` bọc `XSSRequestWrapper` làm sạch dữ liệu và `AuthFilter` kiểm tra phiên đăng nhập/quyền truy cập.\n"
        "3. Xử lý nghiệp vụ tại Servlet & Service: Request hợp lệ được chuyển giao cho `CheckoutServlet`. Servlet kiểm tra dữ liệu đầu vào, đọc giỏ hàng và tính toán tổng tiền/voucher, chuẩn bị thông tin giao dịch VietQR hoặc COD.\n"
        "4. Tương tác CSDL qua DAO & HikariCP: `OrderDAO.placeOrder()` mượn một kết nối từ `DBConnection` (hồ bơi `HikariCP 5.1.0`), mở ACID Transaction `conn.setAutoCommit(false)`, thực thi Atomic Stock Update, Atomic Coupon Usage Update và ghi nhận vào `DON_HANG`, `CHI_TIET_DON_HANG`, `THANH_TOAN` qua `PreparedStatement`, sau đó `commit()` và trả kết nối về pool.\n"
        "5. Đóng gói và phản hồi Response: Servlet tiếp nhận kết quả từ DAO, gắn thông tin đơn hàng vào `request` rồi điều hướng sang trang `checkout_success_v1.jsp` / `checkout_success_v2.jsp` (hoặc kết xuất JSON UTF-8 thuần đối với API bất đồng bộ `/api/ai-copilot`, `/api/provinces`). Tomcat kết xuất HTTP 200 OK gửi về trình duyệt.\n"
        "6. Cập nhật giao diện: Trình duyệt nhận mã HTML/JSON, cập nhật DOM giao diện, làm sạch giỏ hàng và hiển thị thông báo thành công kèm mã VietQR (tại `/customer/debt`) hoặc hóa đơn điện tử GTGT."
    )

    add_h2("4.4. Đính kèm lưu đồ (Flowchart) mô tả chu trình xử lý Request / Response")
    p = doc.add_paragraph()
    p.add_run("Lưu đồ dưới đây trực quan hóa từng bước di chuyển của dữ liệu từ Client qua chuỗi kiểm duyệt an ninh của Server Tomcat đến Database SQL Server và đường phản hồi View về cho người dùng:")

    add_image_with_caption("docs/LAB2/flowchart_luu_do_request_response.png", "Hình 4.2: flowchart_luu_do_request_response.png - Lưu đồ Xử lý Luồng Giao tiếp Request / Response (Flowchart)", width_inches=6.5)

    doc.save(OUT_DOCX)
    print(f"Đã cập nhật thành công tài liệu Word: {OUT_DOCX}")

def build_lab2_markdown_doc():
    md = []
    md.append("# BÁO CÁO THỰC HÀNH LAB 2 - DỰ ÁN JAVA 1 (JAV102)")
    md.append("## ĐỀ TÀI: WEBSITE BÁN VỢT CẦU LÔNG VÀ DỊCH VỤ KỸ THUẬT (BADMINTON SHOP)\n")
    
    md.append("| Thuộc tính | Chi tiết cấu hình |")
    md.append("| :--- | :--- |")
    md.append("| **Môn học & Mã môn:** | Dự án Java 1 - JAV102 (Học kỳ Fall 2026) |")
    md.append("| **Kiến trúc triển khai:** | Mô hình 3 tầng (3-Tier) - Web Server Tomcat 10.1+ - SQL Server 2022 Database |")
    md.append("| **Cơ sở dữ liệu:** | Microsoft SQL Server 2022 (BadmintonShopDB - 33 bảng vật lý chuẩn 3NF, 22 Indexes, 2 Triggers, 2 Views, 2 Stored Procedures) |")
    md.append("| **Công nghệ & Framework:** | Java 21, Jakarta Servlet 6.0 / JSP 3.1 / JSTL 3.0.1, HikariCP 5.1.0, mssql-jdbc 13.4.0, PBKDF2WithHmacSHA256, JSON UTF-8 thuần, VietQR API |\n")

    md.append("### DANH SÁCH THÀNH VIÊN NHÓM THỰC HIỆN:\n")
    md.append("| STT | Chức vụ | MSSV | Họ Và Tên |")
    md.append("| :---: | :---: | :---: | :--- |")
    md.append("| 1 | **Nhóm Trưởng** | TD 01666 | Nguyễn Tiến Đạt |")
    md.append("| 2 | Thành Viên | TD 01725 | Nguyễn Tấn Hưng |")
    md.append("| 3 | Thành Viên | TD 01722 | Nguyễn Văn Phong |\n")
    md.append("---\n")

    md.append("## BÀI 1 (2 ĐIỂM): XÁC ĐỊNH ENTITY & RELATIONSHIP\n")
    md.append("Dựa trên đề xuất phân tích nghiệp vụ thực tế của hệ thống Website Bán Vợt Cầu Lông Badminton Shop và mã nguồn cơ sở dữ liệu Microsoft SQL Server (database.sql), nhóm tiến hành xác định danh mục các thực thể cốt lõi, thuộc tính chuẩn hóa và các mối quan hệ nghiệp vụ hai chiều:\n")
    
    md.append("### 1.1. Danh sách các Thực thể (Entities) chính và Thuộc tính chi tiết (5 - 7 thuộc tính/entity)\n")
    md.append("• **1. NGUOI_DUNG / USERS (Tài khoản người dùng hệ thống):**\n"
              "  - `MaNguoiDung` (*int identity*): PK - Mã định danh duy nhất của người dùng.\n"
              "  - `Email` (*varchar(100) unique*): Email đăng nhập, ràng buộc UNIQUE, định dạng Regex chuẩn.\n"
              "  - `MatKhau` (*varchar(255)*): Mật khẩu băm một chiều an toàn bằng thuật toán PBKDF2WithHmacSHA256 (210.000 vòng lặp, salt 16 byte).\n"
              "  - `HoTen` (*nvarchar(100)*): Họ và tên đầy đủ của khách hàng hoặc quản trị viên.\n"
              "  - `SoDienThoai` (*varchar(15)*): Số điện thoại liên hệ nhận hàng/bàn giao vợt.\n"
              "  - `VaiTro` (*nvarchar(50)*): Phân quyền RBAC theo `CHECK (VaiTro IN ('Admin', 'Customer'))` (Admin kiêm vận hành phân hệ Kỹ thuật `/technician` qua `isTechnicianOrAdmin()`).\n"
              "  - `TrangThai` (*nvarchar(20)*): Trạng thái tài khoản: 'Active' (Hoạt động), 'Locked' (Khóa).\n"
              "  - `DiemThuong` (*int*): Điểm tích lũy khi mua sắm để quy đổi quà/giảm giá.\n")

    md.append("• **2. DANH_MUC / CATEGORIES (Danh mục phân loại dụng cụ cầu lông):**\n"
              "  - `MaDanhMuc` (*int identity*): PK - Mã định danh danh mục hàng hóa.\n"
              "  - `TenDanhMuc` (*nvarchar(100)*): 5 danh mục chính hãng: Vợt Cầu Lông Yonex, Victor, Li-Ning, Mizuno, Apacs.\n"
              "  - `MoTa` (*nvarchar(500)*): Mô tả chi tiết phân loại và chính sách bảo hành theo nhóm.\n")

    md.append("• **3. SAN_PHAM / PRODUCTS (Kho 100 mẫu vợt cầu lông thực chiến):**\n"
              "  - `MaSanPham` (*int identity*): PK - Mã định danh sản phẩm vợt/phụ kiện.\n"
              "  - `TenSanPham` (*nvarchar(200)*): Tên thương mại: Yonex Astrox 100ZZ, Victor Thruster K, Li-Ning Axforce, Apacs...\n"
              "  - `Gia` (*decimal(18,2)*): Giá bán niêm yết chính hãng (VND).\n"
              "  - `SoLuongTon` (*int*): Số lượng vợt tồn kho thực tế sẵn sàng xuất bán.\n"
              "  - `ThuongHieu` (*nvarchar(100)*): Thương hiệu sản xuất: Yonex, Victor, Li-Ning, Mizuno, Apacs.\n"
              "  - `TrongLuong` (*nvarchar(50)*): Thông số trọng lượng thực chiến: 3U (88g), 4U (83g), 5U (78g).\n"
              "  - `DoCung` (*nvarchar(50)*): Độ cứng đũa vợt: Dẻo, Trung bình, Cứng.\n"
              "  - `LoaiVot` (*nvarchar(50)*): Lối chơi phù hợp: Công thủ toàn diện, Tấn công uy lực, Phản tạt.\n"
              "  - `DacTinhThucChien` (*nvarchar(max)*): Phân tích điểm cân bằng mm và độ ổn định khung vợt.\n"
              "  - `MaDanhMuc` (*int*): FK - Tham chiếu đến bảng DANH_MUC(MaDanhMuc).\n")

    md.append("• **4. DON_HANG / ORDERS (Đơn đặt hàng mua sắm):**\n"
              "  - `MaDonHang` (*int identity*): PK - Mã định danh duy nhất của đơn hàng.\n"
              "  - `TongTien` (*decimal(18,2)*): Tổng giá trị thanh toán của đơn sau khi trừ khuyến mãi.\n"
              "  - `TrangThaiDonHang` (*nvarchar(50)*): Trạng thái: 'Chờ xác nhận', 'Đang xử lý', 'Đang giao', 'Hoàn tất'.\n"
              "  - `DiaChiGiaoHang` (*nvarchar(255)*): Địa chỉ chi tiết nhận hàng của khách.\n"
              "  - `SoDienThoaiNhan` (*varchar(15)*): Số điện thoại người nhận hàng.\n"
              "  - `PhuongThucThanhToan` (*nvarchar(50)*): Hình thức: 'COD', 'Chuyển khoản QR'.\n"
              "  - `TrangThaiThanhToan` (*nvarchar(50)*): Tình trạng tiền: 'Chưa thanh toán', 'Đã thanh toán'.\n"
              "  - `NgayDat` (*datetime*): Thời điểm đặt hàng thành công.\n"
              "  - `MaNguoiDung` (*int*): FK - Tham chiếu người mua NGUOI_DUNG(MaNguoiDung).\n"
              "  - `MaGiamGia` (*int*): FK - Tham chiếu voucher MA_GIAM_GIA(MaGiamGia), cho phép NULL.\n")

    md.append("• **5. CHI_TIET_DON_HANG / ORDER_DETAILS (Chi tiết các mặt hàng trong đơn):**\n"
              "  - `MaChiTietDonHang` (*int identity*): PK - Mã dòng chi tiết đơn hàng.\n"
              "  - `SoLuong` (*int*): Số lượng vợt đặt mua (ràng buộc CHECK SoLuong > 0).\n"
              "  - `GiaBan` (*decimal(18,2)*): Giá bán tại thời điểm mua (Snapshot Price - tránh sai lệch sau này).\n"
              "  - `MaDonHang` (*int*): FK - Tham chiếu bảng DON_HANG(MaDonHang) ON DELETE CASCADE.\n"
              "  - `MaSanPham` (*int*): FK - Tham chiếu bảng SAN_PHAM(MaSanPham).\n")

    md.append("• **6. THANH_TOAN / PAYMENTS (Giao dịch tài chính thanh toán):**\n"
              "  - `MaThanhToan` (*int identity*): PK - Mã định danh giao dịch thanh toán.\n"
              "  - `MaGiaoDich` (*varchar(100)*): Mã tra cứu giao dịch ngân hàng / VietQR Transfer ID.\n"
              "  - `PhuongThucThanhToan` (*nvarchar(50)*): Kênh thanh toán thực tế (VietQR, COD, Chuyển khoản, Ví).\n"
              "  - `TrangThai` (*nvarchar(50)*): Trạng thái giao dịch: 'Chưa thanh toán', 'Đã thanh toán', 'Thất bại'.\n"
              "  - `ThoiGianThanhToan` (*datetime*): Thời điểm giao dịch thành công.\n"
              "  - `MaDonHang` (*int*): FK, UNIQUE - Tham chiếu 1-1 với đơn hàng DON_HANG(MaDonHang).\n")

    md.append("• **7. HOA_DON / INVOICES (Hóa đơn điện tử chuẩn FRS):**\n"
              "  - `MaHoaDon` (*int identity*): PK - Mã định danh hóa đơn GTGT.\n"
              "  - `SoHoaDon` (*varchar(50) unique*): Số hóa đơn chính thức (UNIQUE, tăng tuần tự).\n"
              "  - `MauSo` (*varchar(20)*): Ký hiệu mẫu số hóa đơn điện tử: '01GTKT0/001'.\n"
              "  - `KyHieu` (*varchar(20)*): Ký hiệu phát hành hóa đơn: 'SM/26E'.\n"
              "  - `MaTraCuu` (*varchar(50) unique*): Mã bảo mật tra cứu hóa đơn trực tuyến trên cổng FRS.\n"
              "  - `TenKhachHang` (*nvarchar(100)*): Họ tên khách hàng ghi trên hóa đơn.\n"
              "  - `SoDienThoaiKhachHang` (*varchar(20)*): Số điện thoại người mua trên hóa đơn.\n"
              "  - `MaDonHang` (*int*): FK, UNIQUE - Ràng buộc 1-1 với DON_HANG(MaDonHang).\n")

    md.append("• **8. BAO_HANH_SAN_PHAM / WARRANTIES (Bảo hành điện tử theo mã khắc Laser FRS):**\n"
              "  - `MaBaoHanh` (*int identity*): PK - Mã hồ sơ bảo hành điện tử.\n"
              "  - `SerialVot` (*varchar(100) unique*): Mã khắc Laser trên nón vợt (Cone Code FRS) - UNIQUE chống giả.\n"
              "  - `TenSanPham` (*nvarchar(200)*): Tên cây vợt được kích hoạt bảo hành.\n"
              "  - `NgayKichHoat` (*datetime*): Thời điểm kích hoạt bảo hành điện tử chính hãng.\n"
              "  - `ThoiHanThang` (*int*): Thời gian bảo hành theo tháng (12 tháng tiêu chuẩn).\n"
              "  - `TrangThai` (*nvarchar(50)*): Trạng thái: 'HIEU_LUC', 'HET_HAN', 'TU_CHOI_BAO_HANH'.\n"
              "  - `MaSanPham` (*int*): FK - Tham chiếu mẫu vợt SAN_PHAM(MaSanPham).\n"
              "  - `MaDonHang` (*int*): FK - Tham chiếu đơn hàng DON_HANG(MaDonHang).\n")

    md.append("• **9. DICH_VU_DAN_CUOC / STRINGING_SERVICES (Dịch vụ kỹ thuật căng cước vợt theo lbs):**\n"
              "  - `MaPhieuDan` (*int identity*): PK - Mã phiếu tiếp nhận căng cước.\n"
              "  - `TenKhachHang` (*nvarchar(150)*): Họ tên khách hàng yêu cầu đan vợt.\n"
              "  - `SoDienThoai` (*varchar(20)*): Số điện thoại khách hàng nhận tin thông báo.\n"
              "  - `TenVot` (*nvarchar(200)*): Tên cây vợt mang tới đan.\n"
              "  - `LoaiCuoc` (*nvarchar(100)*): Loại cước lựa chọn: Yonex BG65, BG65Ti, BG80, BG66 Ultimax.\n"
              "  - `SoKyCangKg` (*decimal(4,1)*): Lực căng quy đổi theo kilogam (VD: 10.5 kg).\n"
              "  - `SoKyCangLbs` (*decimal(4,1)*): Lực căng chuẩn lbs quốc tế (20.0 - 30.0 lbs, ví dụ: 24.5 lbs).\n"
              "  - `KieuDan` (*nvarchar(50)*): Kỹ thuật đan: '4 Nút Yonex chuẩn giải', '2 Nút truyền thống'.\n"
              "  - `TongChiPhi` (*decimal(18,2)*): Tiền công đan + tiền cước.\n"
              "  - `TrangThai` (*nvarchar(50)*): Trạng thái: 'TIEP_NHAN', 'DANG_DAN', 'HOAN_THANH', 'DA_TRA_KHACH'.\n"
              "  - `MaKhachHang` (*int*): FK - Tham chiếu khách hàng NGUOI_DUNG(MaNguoiDung).\n")

    md.append("• **10. MA_GIAM_GIA / VOUCHERS (Voucher khuyến mãi):**\n"
              "  - `MaGiamGia` (*int identity*): PK - Mã voucher trong hệ thống.\n"
              "  - `MaCode` (*varchar(50) unique*): Mã coupon nhập lúc thanh toán: 'YONEX2026', 'TRIANVIP'.\n"
              "  - `GiaTriGiam` (*decimal(18,2)*): Giá trị tiền mặt giảm hoặc % giảm giá.\n"
              "  - `LoaiGiamGia` (*int*): 0: Giảm trừ tiền mặt trực tiếp (VND), 1: Giảm theo phần trăm (%).\n"
              "  - `DonToiThieu` (*decimal(18,2)*): Giá trị đơn hàng tối thiểu để được áp dụng voucher.\n"
              "  - `SoLuongDung` (*int*): Số lượt đã áp dụng thành công.\n"
              "  - `NgayHetHan` (*datetime*): Thời hạn kết thúc hiệu lực của chương trình khuyến mãi.\n")

    md.append("• **11. NHA_CUNG_CAP / SUPPLIERS (Nhà phân phối cung ứng):**\n"
              "  - `MaNCC` (*int identity*): PK - Mã nhà phân phối ủy quyền.\n"
              "  - `MaNhaCungCap` (*nvarchar(50) unique*): Mã ký hiệu nhà cung ứng (VD: 'NCC-YONEX-VN').\n"
              "  - `TenNCC` (*nvarchar(255)*): Tên nhà phân phối chính thức: Sunrise Sports, Lining VN...\n"
              "  - `SoDienThoai` (*varchar(20)*): Đường dây nóng đại diện kinh doanh.\n"
              "  - `Email` (*varchar(100)*): Email đặt hàng nhập khẩu chính ngạch.\n"
              "  - `DiaChi` (*nvarchar(500)*): Địa chỉ trụ sở văn phòng nhà phân phối.\n")

    md.append("• **12. PHIEU_NHAP_KHO / IMPORT_RECEIPTS (Quản lý nhập hàng và giá vốn):**\n"
              "  - `MaPhieuNhap` (*int identity*): PK - Mã phiếu nhập kho.\n"
              "  - `NgayNhap` (*datetime*): Thời điểm nhập kho hàng hóa.\n"
              "  - `TongTienNhap` (*decimal(18,2)*): Tổng chi phí vốn nhập kho lô vợt.\n"
              "  - `TrangThaiThanhToan` (*varchar(50)*): Tình trạng thanh toán: 'DA_THANH_TOAN', 'CHUA_THANH_TOAN'.\n"
              "  - `MaNCC` (*int*): FK - Tham chiếu đối tác cung cấp NHA_CUNG_CAP(MaNCC).\n")

    md.append("### 1.2. Xác định Mối quan hệ giữa các Thực thể (Relationships: 1-1, 1-N, N-N)\n")
    for rel_name, rel_type, rel_desc in [
        ("NGUOI_DUNG - DON_HANG", "Quan hệ 1 - N", "Một người dùng có thể thực hiện đặt nhiều đơn hàng trong lịch sử mua sắm; mỗi đơn hàng thuộc về đúng 1 người mua."),
        ("DON_HANG - CHI_TIET_DON_HANG", "Quan hệ 1 - N", "Một đơn hàng bao gồm nhiều dòng chi tiết sản phẩm; mỗi dòng chi tiết gắn chặt với đúng 1 đơn hàng xác định."),
        ("SAN_PHAM - CHI_TIET_DON_HANG", "Quan hệ 1 - N", "Một sản phẩm vợt có thể xuất hiện trong nhiều dòng chi tiết của nhiều đơn hàng khác nhau."),
        ("DON_HANG - SAN_PHAM", "Quan hệ N - N (Nhiều - Nhiều)", "Được phân rã thông qua thực thể kết hợp trung gian CHI_TIET_DON_HANG để đảm bảo chuẩn hóa 3NF."),
        ("DANH_MUC - SAN_PHAM", "Quan hệ 1 - N", "Một danh mục (Vợt cầu lông, Cước, Túi vợt) chứa nhiều sản phẩm; mỗi sản phẩm thuộc về duy nhất 1 danh mục chính."),
        ("DON_HANG - THANH_TOAN", "Quan hệ 1 - 1", "Mỗi đơn hàng có đúng 1 bản ghi xác nhận giao dịch thanh toán tài chính (COD hoặc Chuyển khoản QR)."),
        ("DON_HANG - HOA_DON", "Quan hệ 1 - 1", "Mỗi đơn hàng hoàn thành được xuất duy nhất 1 hóa đơn điện tử hợp lệ mang mã tra cứu FRS."),
        ("MA_GIAM_GIA - DON_HANG", "Quan hệ 1 - N", "Một voucher có thể áp dụng cho nhiều đơn hàng; mỗi đơn hàng chỉ được sử dụng tối đa 1 mã giảm giá."),
        ("SAN_PHAM - BAO_HANH_SAN_PHAM", "Quan hệ 1 - N", "Một mẫu vợt có nhiều cây vợt xuất xưởng, mỗi cây vợt mang 1 mã khắc Laser nón vợt (SerialVot) và phiếu bảo hành riêng."),
        ("SAN_PHAM - DANH_GIA", "Quan hệ 1 - N", "Một cây vợt có thể nhận được nhiều bài đánh giá và chấm sao từ cộng đồng người chơi cầu lông."),
        ("NGUOI_DUNG - DICH_VU_DAN_CUOC", "Quan hệ 1 - N", "Một khách hàng có thể gửi căng cước cho nhiều cây vợt khác nhau theo nhiều đợt hẹn."),
        ("NGUOI_DUNG - GIO_HANG", "Quan hệ 1 - 1", "Mỗi người dùng sở hữu duy nhất 1 giỏ hàng cá nhân lưu trữ các món hàng dự kiến mua."),
        ("GIO_HANG - CHI_TIET_GIO_HANG", "Quan hệ 1 - N", "Một giỏ hàng chứa nhiều món hàng dự kiến mua."),
        ("NHA_CUNG_CAP - PHIEU_NHAP_KHO", "Quan hệ 1 - N", "Một đối tác phân phối cung cấp nhiều lô hàng theo các đợt nhập kho khác nhau."),
        ("PHIEU_NHAP_KHO - CHI_TIET_PHIEU_NHAP", "Quan hệ 1 - N", "Một phiếu nhập kho chứa nhiều dòng sản phẩm nhập; mỗi dòng chi tiết thuộc đúng 1 phiếu nhập.")
    ]:
        md.append(f"• **{rel_name} [ {rel_type} ]:** {rel_desc}\n")

    md.append("### 1.3. Biện luận Thiết kế Quan hệ CSDL (Rationale & Justification)\n"
              "Việc thiết lập các mối quan hệ trên được chứng minh dựa trên các nguyên tắc khoa học dữ liệu và yêu cầu nghiệp vụ thực tế:\n"
              "1. **Triệt tiêu quan hệ Nhiều - Nhiều (N - N):** Các mối quan hệ N-N kinh điển giữa Đơn hàng - Sản phẩm và Phiếu nhập kho - Sản phẩm đều được hóa giải bằng hai thực thể kết hợp trung gian là `CHI_TIET_DON_HANG` và `CHI_TIET_PHIEU_NHAP`. Thiết kế này tuân thủ chuẩn hóa dạng 3 (3NF), ngăn chặn triệt để hiện tượng dư thừa dữ liệu lặp lại.\n"
              "2. **Bảo toàn lịch sử tài chính bằng kỹ thuật Snapshot Giá:** Giá bán tại thời điểm mua (`GiaBan`) được lưu độc lập tại `CHI_TIET_DON_HANG`, không dùng phép tham chiếu động `SAN_PHAM.Gia`. Nhờ đó, khi cửa hàng điều chỉnh giá niêm yết trong tương lai, toàn bộ báo cáo doanh thu và lịch sử đơn hàng cũ vẫn chính xác 100%.\n"
              "3. **Tách biệt Hóa đơn và Thanh toán độc lập:** Đơn hàng (`DON_HANG`) đóng vai trò trung tâm nghiệp vụ. Thực thể `THANH_TOAN` quản lý trạng thái luồng tiền ngân hàng/VietQR, trong khi `HOA_DON` phục vụ nghĩa vụ thuế GTGT và xuất hóa đơn Word (DOCX). Tách biệt hai thực thể này giúp hệ thống dễ dàng mở rộng thêm các cổng thanh toán mới mà không làm xáo trộn cấu trúc hóa đơn điện tử.\n")
    md.append("---\n")

    md.append("## BÀI 2 (2 ĐIỂM): VẼ SƠ ĐỒ ERD LEVEL 1 & LEVEL 2\n")
    md.append("Nhóm tiến hành thiết kế và kết xuất trực quan toàn bộ cấu trúc cơ sở dữ liệu hệ thống Website Bán Vợt Cầu Lông Badminton Shop theo chuẩn phong cách Microsoft SQL Server Designer (viền đen sắc nét trên nền trắng kèm lưới mờ chuẩn giáo trình):\n")

    md.append("### 2.1. Sơ đồ ERD Level 1: Mức Khái niệm (Conceptual Entity Relationship Diagram)\n")
    md.append("Sơ đồ ERD Level 1 bao phủ đầy đủ toàn bộ 33 thực thể của hệ thống BadmintonShopDB (đồng bộ 100% với `Database/database.sql`) theo bố cục 6 cột cân đối, tối ưu hóa các đường liên kết trực giao vuông góc, tuyệt đối không cắt qua thân bất kỳ khối thực thể nào:\n")
    md.append("![erd_level_1_conceptual.png](file:///d:/website%20badminton/docs/LAB2/erd_level_1_conceptual.png)")
    md.append("<p align=\"center\"><b>Hình 2.1: erd_level_1_conceptual.png - Sơ đồ Thực thể Quan hệ Mức Khái niệm - ERD Level 1 (Đầy đủ 33 thực thể - Quan hệ 1-1, 1-N, N-N)</b></p>\n")

    md.append("### 2.2. Sơ đồ ERD Level 2: Mức Vật lý (Physical Relational Database Schema)\n")
    md.append("Sơ đồ ERD Level 2 được chuyển đổi 100% sang danh xưng tiếng Việt chuẩn mực, khớp tuyệt đối với toàn bộ 33 bảng trong mã nguồn CSDL Microsoft SQL Server thực tế (database.sql):\n"
              "* **Tên bảng in hoa chuẩn CSDL:** Đủ 33 bảng vật lý (16 bảng thương mại điện tử/dịch vụ ở Phần 1 và 17 bảng kho vận NCC/CMS/bảo mật/Admin Cockpit ở Phần 2).\n"
              "* **Thuộc tính và kiểu dữ liệu tiếng Việt chính xác:** Đầy đủ 100% cột PK, FK, kiểu dữ liệu, ràng buộc UNIQUE/IDENTITY theo đúng `database.sql`.\n"
              "* **Bản số chuẩn hóa 1-1, 1-N, N-N (Crow's Foot Notation & Badge trực quan):**\n"
              "  - **Quan hệ 1 - 1 (Một - Một):** Vạch kép (`||`) kèm nhãn đỏ `[ 1 ]` ở cả hai đầu liên kết (`NGUOI_DUNG` ↔ `NGUOI_DUNG_PROFILE`, `NGUOI_DUNG` ↔ `GIO_HANG`, `DON_HANG` ↔ `THANH_TOAN`, `DON_HANG` ↔ `HOA_DON`).\n"
              "  - **Quan hệ 1 - N (Một - Nhiều):** Vạch kép (`||`) kèm nhãn đỏ `[ 1 ]` ở đầu PK và chân quạ (`>|`) kèm nhãn xanh `[ N ]` ở đầu FK.\n"
              "  - **Quan hệ N - N (Nhiều - Nhiều):** Phân rã chuẩn 3NF thành 2 quan hệ 1-N thông qua 6 bảng trung gian (`CHI_TIET_DON_HANG`, `CHI_TIET_GIO_HANG`, `HOA_DON_CHI_TIET`, `CHI_TIET_PHIEU_NHAP`, `SAN_PHAM_YEU_THICH`, `DANH_GIA`).\n"
              "  - **Quy ước nét vẽ trực quan:** Nét liền thể hiện FK vật lý, nét đứt thể hiện liên kết logic theo ID nghiệp vụ.\n"
              "* **Tách 2 ảnh liên kết dọc trực tiếp:** Lược đồ tổng thể 33 bảng được cắt ngang qua 4 trục khóa ngoại nối thẳng từ cạnh dưới Phần 1 xuống cạnh trên Phần 2, giữ chữ lớn, sắc nét trên khổ trang A4:\n")
    md.append("![erd_level_2_physical_part1.png](file:///d:/website%20badminton/docs/LAB2/erd_level_2_physical_part1.png)")
    md.append("![erd_level_2_physical_part2.png](file:///d:/website%20badminton/docs/LAB2/erd_level_2_physical_part2.png)")
    md.append("<p align=\"center\"><b>Hình 2.2: Sơ đồ Cơ sở Dữ liệu Quan hệ Mức Vật lý - ERD Level 2 (BadmintonShopDB - 33 bảng chuẩn 3NF)</b></p>\n")

    md.append("### 2.3. Mô tả Chi tiết Cấu trúc các Bảng CSDL (Từ điển Dữ liệu - Data Dictionary)\n")
    md.append("Dưới đây là đặc tả chi tiết đầy đủ toàn bộ 33 bảng thực thể của cơ sở dữ liệu BadmintonShopDB từ mục 2.3.1 đến mục 2.3.33 (đồng bộ 100% với `Báo Cáo JAVA1.docx` và `Database/database.sql`):\n")

    for idx, (tbl_name, tbl_desc, cols_rows) in enumerate(ENTITIES_SCHEMA, start=1):
        md.append(f"#### 2.3.{idx}. Thực thể `{tbl_name}`")
        md.append(f"• {tbl_desc}\n")
        md.append("| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |")
        md.append("| :--- | :--- | :---: | :--- | :--- |")
        for attr, dtype, nullable, constraint, desc in cols_rows:
            cst_md = constraint if constraint else "—"
            md.append(f"| **{attr}** | `{dtype}` | {nullable} | {cst_md} | {desc} |")
        md.append(f"\n*Bảng {idx}: Thực thể {tbl_name}*\n")

    md.append("---\n")

    md.append("## BÀI 3 (2 ĐIỂM): DÙNG CHATGPT / AI HỖ TRỢ PHÂN TÍCH VÀ TỐI ƯU HÓA CSDL\n")
    md.append("Để nâng cao chất lượng và độ bền vững của kiến trúc cơ sở dữ liệu, nhóm đã ứng dụng mô hình trí tuệ nhân tạo (AI / ChatGPT) đóng vai trò Chuyên gia Kiến trúc CSDL Cấp cao (Senior Database Architect) nhằm phản biện, rà soát lỗ hổng và đề xuất phương án cải tiến thiết kế:\n")
    md.append("### 3.1. Dữ liệu đầu vào và Prompt chuyên gia gửi AI phân tích\n")
    md.append("Nhóm đã trích xuất toàn bộ cấu trúc DDL của các bảng từ sơ đồ ERD Level 2 và gửi kèm câu lệnh prompt chuyên sâu sau:\n")
    md.append("> *\"Bạn là Chuyên gia Kiến trúc Cơ sở Dữ liệu Cấp cao (Senior Database Architect). Dưới đây là lược đồ thiết kế CSDL quan hệ (ERD Level 2) cho hệ thống Website Bán Vợt Cầu Lông & Dịch vụ Kỹ thuật Badminton Shop chạy trên Microsoft SQL Server và Java Servlet MVC. "
              "Hãy đóng vai trò kiểm thử chất lượng dữ liệu: Rà soát toàn bộ các bảng, chỉ ra tối thiểu 5 điểm nghẽn hoặc lỗ hổng thiết kế (về tính toàn vẹn dữ liệu, rủi ro mất mát lịch sử tài chính, thiếu sót ràng buộc logic, hiệu năng truy vấn và bảo mật). Đề xuất giải pháp khắc phục chi tiết chuẩn 3NF để nhóm cải tiến hệ thống.\"*\n")

    md.append("### 3.2. Phản hồi của AI: Liệt kê 5 lỗi và điểm nghẽn thiết kế được phát hiện\n")
    md.append("Dưới đây là 5 phát hiện phản biện sắc bén từ AI mà nhóm đã tiếp nhận và ghi nhận:\n")
    md.append("1. **Lỗ hổng 1: Sai lệch Doanh thu Lịch sử khi thay đổi Giá niêm yết (Price Drift Anomaly):** Nếu bảng `CHI_TIET_DON_HANG` chỉ lưu `MaSanPham` và số lượng mà không lưu trường `GiaBan` (và không tách riêng `HOA_DON` / `HOA_DON_CHI_TIET` Snapshot), thì mỗi khi quản trị viên cập nhật giá vợt mới, tổng tiền các đơn hàng và hóa đơn GTGT trong quá khứ sẽ bị tính toán lại sai lệch, làm hỏng toàn bộ báo cáo tài chính PnL.\n"
              "2. **Lỗ hổng 2: Thiếu Non-Clustered Index trên các cột tra cứu tần suất cao:** Các truy vấn lọc đơn hàng theo `MaNguoiDung`/`TrangThaiDonHang`, lọc sản phẩm theo `MaDanhMuc`/`Gia`, tra cứu hóa đơn theo `MaTraCuu` và lọc thông báo chưa đọc diễn ra liên tục. Nếu thiếu các Non-Clustered Index chuyên dụng và UNIQUE Index trên `NGUOI_DUNG(Email)` / `BAO_HANH_SAN_PHAM(SerialVot)`, máy chủ SQL Server sẽ phải Table Scan gây nghẽn I/O.\n"
              "3. **Lỗ hổng 3: Thiếu ràng buộc CHECK ở tầng CSDL và kiểm soát dữ liệu biên:** Các cột nhạy cảm như `VaiTro` tài khoản, `SoDiemDanhGia` (1..5), `SoLuong`/`DonGia`/`ThanhTien` chi tiết hóa đơn cần ràng buộc `CHECK` trực tiếp trong DDL SQL Server (kết hợp kiểm soát nghiệp vụ biên độ lực căng `kg`/`lbs` ở tầng Java Servlet/Service) để ngăn dữ liệu dị biệt lọt vào DB.\n"
              "4. **Lỗ hổng 4: Rủi ro Cascade Delete trên tài khoản người dùng làm mất vết giao dịch tài chính:** Nếu thiết lập `ON DELETE CASCADE` từ bảng `NGUOI_DUNG` xuống `DON_HANG` và `HOA_DON`, khi một tài khoản bị xóa sẽ kéo theo việc xóa sạch toàn bộ dữ liệu đơn hàng và hóa đơn GTGT liên quan, vi phạm nguyên tắc kiểm toán tài chính.\n"
              "5. **Lỗ hổng 5: Rủi ro Race Condition khi trừ tồn kho và lượt sử dụng Voucher Flash Sale:** Khi nhiều khách cùng bấm đặt mua cùng một mẫu vợt cuối cùng hoặc cùng dùng 1 mã giảm giá trong `MA_GIAM_GIA` đồng thời, nếu kiểm tra và cập nhật tách rời nhau sẽ xảy ra tình trạng bán âm tồn kho hoặc dùng vượt hạn mức voucher.\n")

    md.append("### 3.3. Phương án cải tiến và hiệu chỉnh ERD Level 2 dựa trên góp ý của AI\n")
    md.append("Tiếp thu 100% các khuyến nghị chuyên môn của AI, nhóm đã đối chiếu và triển khai trực tiếp vào `Database/database.sql` và tầng DAO:\n"
              "1. **Áp dụng Snapshot Giá & Chứng từ:** Bổ sung `GiaBan decimal(18,2) NOT NULL` tại `CHI_TIET_DON_HANG`, đóng băng toàn bộ Snapshot người bán/người mua tại `HOA_DON` và `DonGia`/`TenSanPhamSnapshot` tại `HOA_DON_CHI_TIET` (cùng `DonGiaNhap` tại `CHI_TIET_PHIEU_NHAP`).\n"
              "2. **Tối ưu 22 Non-Clustered Index trong `database.sql`:** Bổ sung hệ thống chỉ mục `IX_NGUOI_DUNG_Username`, `IX_SAN_PHAM_MaDanhMuc`, `IX_SAN_PHAM_Gia`, `IX_DON_HANG_MaNguoiDung`, `IX_DON_HANG_TrangThai`, `IX_HOA_DON_MaTraCuu`, `IX_PASSWORD_RESET_TOKEN_Hash`... kết hợp các ràng buộc `UNIQUE` tự động trên `NGUOI_DUNG(Email)` và `BAO_HANH_SAN_PHAM(SerialVot)`.\n"
              "3. **Thiết lập ràng buộc CHECK chuẩn SQL Server:** Khai báo `CHECK (VaiTro IN ('Admin', 'Customer'))` trên `NGUOI_DUNG`, `CHECK (SoDiemDanhGia BETWEEN 1 AND 5)` trên `DANH_GIA`, `CHECK (SoLuong > 0)` / `DonGia >= 0` / `ThanhTien >= 0` trên `HOA_DON_CHI_TIET`, kết hợp kiểm soát biên độ lực căng `kg`/`lbs` ở tầng Java.\n"
              "4. **Kiểm soát luật toàn vẹn tham chiếu (Referential Integrity):** Áp dụng `ON DELETE NO ACTION` (mặc định SQL Server) từ `NGUOI_DUNG` sang `DON_HANG` và `HOA_DON` (kết hợp Soft Delete `TrangThai = 'Locked'` / `'Hidden'`); chỉ dùng `ON DELETE CASCADE` cho thực thể phụ thuộc trực tiếp (`GIO_HANG`, `CHI_TIET_GIO_HANG`, `CHI_TIET_DON_HANG`, `THANH_TOAN`, `HOA_DON_CHI_TIET`, `THONG_BAO`) và `ON DELETE SET NULL` cho nhật ký (`TIN_NHAN_ADMIN`, `ADMIN_REACT_AUDIT_LOG`).\n"
              "5. **Khóa đồng thời nguyên tử trong ACID Transaction:** Trong `OrderDAO.placeOrder()`, thực thi cập nhật tồn kho nguyên tử (Atomic Stock Update) và cập nhật lượt voucher có điều kiện (Atomic Coupon Usage Update) bên trong cùng một transaction `setAutoCommit(false)` trước khi ghi nhận đơn hàng, ngăn chặn bán âm tồn kho và dùng vượt voucher.\n")

    md.append("### 3.4. Báo cáo đánh giá: “AI đã giúp nhóm cải thiện thiết kế CSDL như thế nào?”\n")
    md.append("Việc ứng dụng trí tuệ nhân tạo (AI) trong quá trình thiết kế cơ sở dữ liệu đã mang lại cho nhóm sinh viên những giá trị đột phá vượt xa phương pháp tự học truyền thống:\n\n"
              "Thứ nhất, nâng cao góc nhìn kiến trúc chuyên nghiệp: Sinh viên thường chỉ tập trung vào việc tạo đủ bảng và nối được khóa ngoại sao cho ứng dụng chạy được (functional perspective). AI đã đóng vai trò như một kiến trúc sư trưởng kỳ cựu, buộc nhóm phải nhìn nhận CSDL dưới lăng kính bảo toàn dữ liệu lịch sử tài chính, an toàn giao dịch đồng thời và phòng vệ các tình huống biên (edge cases) mà một người mới học rất dễ bỏ qua.\n\n"
              "Thứ hai, phát hiện sớm các lỗ hổng tốn kém: Những lỗi thiết kế như thiếu trường Snapshot Giá hay Cascade Delete sai vị trí là những lỗi cực kỳ nguy hiểm. Nếu không phát hiện ở giai đoạn thiết kế CSDL này mà để đến khi hệ thống đã đi vào vận hành thực tế mới phát hiện, chi phí tái cấu trúc mã nguồn Java và chuyển đổi dữ liệu (data migration) sẽ vô cùng tốn kém và phức tạp. AI đã giúp nhóm 'sửa sai ở chi phí rẻ nhất'.\n\n"
              "Thứ ba, chuẩn hóa tư duy lập trình và thiết kế dữ liệu: Nhờ sự phản biện của AI, các thành viên trong nhóm đã nắm vững bản chất vì sao cần đặt ràng buộc CHECK ở tầng cơ sở dữ liệu thay vì chỉ kiểm tra ở tầng JavaScript Client, hiểu rõ cơ chế hoạt động của Non-Clustered Index trên SQL Server và nâng cao năng lực chuẩn hóa dữ liệu 3NF chuẩn mực phục vụ bảo vệ đồ án tốt nghiệp sau này.\n")
    md.append("---\n")

    md.append("## BÀI 4 (2 ĐIỂM): XÂY DỰNG MÔ HÌNH TRIỂN KHAI VÀ LƯU ĐỒ (FLOWCHART)\n")
    md.append("Mô hình kiến trúc triển khai hệ thống Website Bán Vợt Cầu Lông Badminton Shop được quy hoạch theo chuẩn Enterprise 3 tầng (3-Tier Deployment Architecture), đảm bảo sự phân tách độc lập giữa tầng giao diện, tầng xử lý nghiệp vụ và tầng lưu trữ dữ liệu an toàn:\n")

    md.append("### 4.1. Vẽ mô hình triển khai Web Browser – Web Server – Database\n")
    md.append("![mo_hinh_trien_khai_3_tier.png](file:///d:/website%20badminton/docs/LAB2/mo_hinh_trien_khai_3_tier.png)")
    md.append("<p align=\"center\"><b>Hình 4.1: mo_hinh_trien_khai_3_tier.png - Mô hình Kiến trúc Triển khai Dự án 3 Tầng (Client Web Browser - Web Server Tomcat - Database SQL Server)</b></p>\n")

    md.append("### 4.2. Chỉ rõ công nghệ ở từng lớp (Browser – Server – Database)\n")
    md.append("Cấu hình công nghệ chi tiết được định danh chính xác tại từng tầng kiến trúc:\n\n"
              "1. **Tầng Trình Diễn (Browser - Client Tier):**\n"
              "   - Thiết bị & Trình duyệt: Máy tính để bàn (PC), Laptop, Điện thoại thông minh chạy các trình duyệt web hiện đại (Google Chrome, Microsoft Edge, Safari, Firefox).\n"
              "   - Công nghệ Frontend: HTML5 Semantic chuẩn cấu trúc SEO, CSS3 Modular kết hợp hệ thống lưới Bootstrap 5 Grid System tạo giao diện Responsive thích ứng đa kích thước màn hình.\n"
              "   - JavaScript ES6: Module hóa mã nguồn với `cart-manager.js`, `app-error.js` cùng 143 trang giao diện `.jsp` (`client/`, `admin/`, `technician/`).\n"
              "   - Tương tác bất đồng bộ: Kỹ thuật AJAX & Fetch API trao đổi JSON UTF-8 thuần không cần tải lại toàn bộ trang (lọc 100 mẫu vợt tức thì, tạo mã VietQR động, tra cứu công nợ, trợ lý AI Copilot).\n\n"
              "2. **Tầng Ứng Dụng (Server - Application Tier):**\n"
              "   - Máy chủ ứng dụng (Web Container): Apache Tomcat 10.1+ vận hành trên nền tảng Java 21 (Jakarta Servlet 6.0 / JSP 3.1 / JSTL 3.0.1).\n"
              "   - Chuỗi bộ lọc an ninh (Filter Chain): 8 Filter kết hợp `XSSRequestWrapper` (9 lớp trong `com.javaweb.filter`): `EncodingFilter`, `SecurityFilter`, `CSRFFilter`, `XSSFilter`, `RateLimitFilter`, `AuthFilter` (phân quyền RBAC `Admin`/`Customer` & `/technician`), `RequestTracingFilter` và `VersionRoutingFilter`.\n"
              "   - Bộ điều khiển Controllers (64 Servlets): Gồm 61 Servlet trong `com.javaweb.servlet` (26 Admin Servlets) và 3 Servlet trong `com.javaweb.controller` (`NewsServlet`, `WishlistServlet`, `WishlistsServlet`). Tiêu biểu: `LoginServlet`, `RegisterServlet`, `ProductListServlet`, `CheckoutServlet`, `CustomerDebtServlet`, `TechnicianServlet`, `InvoiceDocxExportServlet`, `AICopilotServlet`.\n"
              "   - Tầng dịch vụ (Service Layer): 11 lớp Service (`PasswordUtil` dùng `PBKDF2WithHmacSHA256` 210.000 vòng lặp & salt 16 byte, `LoginSecurityManager` khóa tạm 5 phút sau 5 lần sai, `DocxInvoiceService` xuất hóa đơn `.docx` bằng `ZipOutputStream` + OpenXML, `ProvinceService` xác thực 34 đơn vị cấp tỉnh & 3.321 đơn vị cấp xã, `AICopilotService`).\n"
              "   - Cơ chế kết nối JDBC: Hồ bơi kết nối `HikariCP 5.1.0` kết hợp `mssql-jdbc 13.4.0` được quản lý qua `DBConnection` và `DBConnectionPoolListener`.\n\n"
              "3. **Tầng Dữ Liệu (Database - Data Tier):**\n"
              "   - Hệ quản trị CSDL quan hệ: Microsoft SQL Server 2022 (`BadmintonShopDB`, cổng TCP/IP 1433 tiêu chuẩn; `localhost:51173` tại môi trường local).\n"
              "   - Cấu trúc thực thể: 33 bảng quan hệ tiếng Việt chuẩn hóa 3NF (16 bảng cốt lõi và 17 bảng mở rộng/quản trị), kết hợp 22 Non-Clustered Index, 2 Triggers, 2 Views và 2 Stored Procedures.\n"
              "   - Tầng truy cập dữ liệu (DAO Pattern): 23 lớp DAO chuyên trách thực thi câu lệnh SQL qua `PreparedStatement` ngăn chặn SQL Injection.\n"
              "   - Cơ chế toàn vẹn & Transaction: ACID Transactions (`setAutoCommit(false)`) đảm bảo trừ tồn kho, cập nhật lượt voucher và ghi nhận đơn hàng đồng thời.\n")

    md.append("### 4.3. Ghi rõ luồng giao tiếp Request / Response hai chiều chi tiết\n")
    md.append("Chu trình luân chuyển dữ liệu giữa các tầng trong hệ thống diễn ra theo 6 bước chuẩn mực:\n"
              "1. **Khởi tạo Request tại Client:** Khi người dùng thao tác trên trình duyệt (ví dụ: bấm nút 'Xác nhận Đặt hàng'), trình duyệt đóng gói HTTP POST Request gửi tới URL `/checkout` kèm Cookie Session ID (`JSESSIONID`) và CSRF Token.\n"
              "2. **Kiểm duyệt an ninh tại Filter Chain:** Tomcat 10.1+ tiếp nhận request và đẩy qua chuỗi 8 Filter: `EncodingFilter` thiết lập UTF-8, `SecurityFilter` gắn security headers, `RateLimitFilter` kiểm tra tần suất, `CSRFFilter` xác thực token chống giả mạo, `XSSFilter` bọc `XSSRequestWrapper` làm sạch dữ liệu và `AuthFilter` kiểm tra phiên đăng nhập/quyền truy cập.\n"
              "3. **Xử lý nghiệp vụ tại Servlet & Service:** Request hợp lệ được chuyển giao cho `CheckoutServlet`. Servlet kiểm tra dữ liệu đầu vào, đọc giỏ hàng và tính toán tổng tiền/voucher, chuẩn bị thông tin giao dịch VietQR hoặc COD.\n"
              "4. **Tương tác CSDL qua DAO & HikariCP:** `OrderDAO.placeOrder()` mượn một kết nối từ `DBConnection` (hồ bơi `HikariCP 5.1.0`), mở ACID Transaction `conn.setAutoCommit(false)`, thực thi Atomic Stock Update, Atomic Coupon Usage Update và ghi nhận vào `DON_HANG`, `CHI_TIET_DON_HANG`, `THANH_TOAN` qua `PreparedStatement`, sau đó `commit()` và trả kết nối về pool.\n"
              "5. **Đóng gói và phản hồi Response:** Servlet gắn thông tin đơn hàng vào `request.setAttribute(...)` và điều hướng sang JSP View (hoặc trả JSON UTF-8 thuần đối với AJAX/API). Tomcat kết xuất phản hồi HTTP 200 OK gửi về trình duyệt.\n"
              "6. **Cập nhật giao diện:** Trình duyệt hiển thị trang xác nhận đơn hàng thành công kèm mã thanh toán VietQR (hoặc thông tin công nợ) và cập nhật trạng thái giỏ hàng.\n")

    md.append("### 4.4. Đính kèm lưu đồ (Flowchart) mô tả chu trình xử lý Request / Response\n")
    md.append("Lưu đồ dưới đây trực quan hóa từng bước di chuyển của dữ liệu từ Client qua chuỗi kiểm duyệt an ninh của Server Tomcat đến Database SQL Server và đường phản hồi View về cho người dùng:\n")
    md.append("![flowchart_luu_do_request_response.png](file:///d:/website%20badminton/docs/LAB2/flowchart_luu_do_request_response.png)")
    md.append("<p align=\"center\"><b>Hình 4.2: flowchart_luu_do_request_response.png - Lưu đồ Xử lý Luồng Giao tiếp Request / Response (Flowchart)</b></p>\n")

    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    print(f"Đã cập nhật thành công tài liệu Markdown: {OUT_MD}")

if __name__ == "__main__":
    build_lab2_word_doc()
    build_lab2_markdown_doc()
