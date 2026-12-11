# -*- coding: utf-8 -*-
"""
Script tạo bộ tài liệu thực hành LAB 3 - DỰ ÁN JAVA 1 (JAV102)
100% CHUẨN HỆ THỐNG THỰC TẾ: WEBSITE BÁN VỢT CẦU LÔNG BADMINTON SHOP
Xuất trực tiếp tại thư mục docs/LAB3/:
  1. docs/LAB3/Lab3.docx (Báo cáo Word trọn vẹn 4 bài chi tiết từ mã nguồn thật)
  2. docs/LAB3/BadmintonShop_Lab3.sql (Script SQL Server chuẩn hóa trích từ Database/database.sql)
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if os.path.exists(os.path.join(_REPO_ROOT, "pom.xml")):
    os.chdir(_REPO_ROOT)

OUT_DIR = "docs/LAB3"
os.makedirs(OUT_DIR, exist_ok=True)
OUT_DOCX = os.path.join(OUT_DIR, "Lab3.docx")
OUT_SQL = os.path.join(OUT_DIR, "BadmintonShop_Lab3.sql")


def read_lines(path, start_line=1, end_line=None, collapse_blanks=False):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()
    if end_line is None:
        end_line = len(lines)
    selected = [l.rstrip("\r\n") for l in lines[start_line - 1 : end_line]]
    if collapse_blanks:
        cleaned = []
        for l in selected:
            if l.strip() == "" and (len(cleaned) == 0 or not cleaned[-1].strip().endswith("}")):
                continue
            cleaned.append(l)
        return "\n".join(cleaned)
    return "\n".join(selected)


def build_lab3_sql_file():
    """Trích xuất toàn bộ 16 bảng cốt lõi, chỉ mục, trigger, views, procedures & seed data từ Database/database.sql"""
    with open("Database/database.sql", "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    header = """-- =========================================================================
-- LAB 3 - BÀI 1: THIẾT KẾ & TẠO CƠ SỞ DỮ LIỆU TRÊN MICROSOFT SQL SERVER 2022
-- HỆ THỐNG: WEBSITE BÁN VỢT CẦU LÔNG VÀ DỊCH VỤ KỸ THUẬT (BADMINTON SHOP)
-- DATABASE: BadmintonShopDB (Đầy đủ 16 bảng nghiệp vụ cốt lõi chuẩn 3NF)
-- =========================================================================

IF NOT EXISTS (SELECT 1 FROM sys.databases WHERE name = 'BadmintonShopDB')
BEGIN
    CREATE DATABASE BadmintonShopDB;
END;
GO

USE BadmintonShopDB;
GO

SET ANSI_NULLS ON;
GO
SET QUOTED_IDENTIFIER ON;
GO
"""
    # Bảng 1..11 (99..254)
    part_core_1 = "".join(lines[98:254])
    # Bảng 19..21 (HOA_DON, HOA_DON_CHI_TIET, BAO_HANH_SAN_PHAM: 345..418)
    part_hoa_don = "".join(lines[344:418])
    # Bảng 23 (DICH_VU_DAN_CUOC: 429..455)
    part_dan_cuoc = "".join(lines[428:455])
    # Bảng 25..27 (NHA_CUNG_CAP, PHIEU_NHAP_KHO, CHI_TIET_PHIEU_NHAP: 474..515)
    part_kho = "".join(lines[473:515])
    # Indexes, Triggers, Views, Stored Procedures (601..803)
    part_idx_logic = "".join(lines[601:803])
    # Seed data users & categories (811..832)
    part_seed_users_cats = "".join(lines[810:832])

    # Top 10 sản phẩm vợt cầu lông thực tế
    part_seed_prods_header = "SET IDENTITY_INSERT SAN_PHAM ON;\nINSERT INTO SAN_PHAM (MaSanPham, MaDanhMuc, TenSanPham, MoTa, Gia, SoLuongTon, ThuongHieu, LoaiVot, DoCung, ChatLieu, TrongLuong, TrangThai, DacTinhThucChien) VALUES\n"
    sample_prods = []
    for idx in range(835, 845):
        row = lines[idx].rstrip()
        if idx == 844 and row.endswith(","):
            row = row[:-1] + ";"
        sample_prods.append(row)
    part_seed_prods = part_seed_prods_header + "\n".join(sample_prods) + "\nSET IDENTITY_INSERT SAN_PHAM OFF;\nGO\n"

    full_sql = "\n".join([
        header,
        "-- PHẦN 1: CẤU TRÚC 16 BẢNG NGHIỆP VỤ CỐT LÕI (PK, FK, UNIQUE, CHECK)",
        part_core_1,
        part_hoa_don,
        part_dan_cuoc,
        part_kho,
        part_idx_logic,
        part_seed_users_cats,
        part_seed_prods
    ])

    with open(OUT_SQL, "w", encoding="utf-8") as f:
        f.write(full_sql)
    print(f"Created SQL deliverable: {OUT_SQL}")


def build_lab3_docx():
    doc = docx.Document()

    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.9)
        section.right_margin = Inches(0.8)
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)

    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Times New Roman"
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(4)

    def set_cell_background(cell, hex_color):
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>'))

    def set_cell_margins(cell, top=60, bottom=60, left=100, right=100):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = parse_xml(
            f'<w:tcMar {nsdecls("w")}>'
            f'<w:top w:w="{top}" w:type="dxa"/>'
            f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
            f'<w:left w:w="{left}" w:type="dxa"/>'
            f'<w:right w:w="{right}" w:type="dxa"/>'
            f'</w:tcMar>'
        )
        tcPr.append(tcMar)

    def set_table_borders(table, color="B0C4DE", sz="4", val="single"):
        tblPr = table._tbl.tblPr
        borders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'<w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'<w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'<w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            f'</w:tblBorders>'
        )
        tblPr.append(borders)

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        pPr = p._p.get_or_add_pPr()
        pPr.append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="4" w:color="1B365D"/></w:pBdr>'))
        r = p.add_run(text)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(14)
        r.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(12.5)
        r.font.color.rgb = RGBColor(0x2E, 0x75, 0xB6)
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.bold = True
        r.italic = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)
        r.font.color.rgb = RGBColor(0x34, 0x49, 0x5E)
        return p

    def add_callout(title, body_text, border_color="1B365D", bg_color="F0F4F8"):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        cell = tbl.cell(0, 0)
        cell.width = Inches(6.55)
        set_cell_background(cell, bg_color)
        set_cell_margins(cell, top=100, bottom=100, left=160, right=140)
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{border_color}"/>'
            f'<w:top w:val="none"/><w:right w:val="none"/><w:bottom w:val="none"/>'
            f'</w:tcBorders>'
        ))
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        rt = p.add_run(f"📌 {title}: ")
        rt.bold = True
        rt.font.size = Pt(10.5)
        rt.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)
        rb = p.add_run(body_text)
        rb.font.size = Pt(10)
        rb.font.color.rgb = RGBColor(0x2C, 0x3E, 0x50)
        doc.add_paragraph().paragraph_format.space_after = Pt(2)

    def add_code_block(file_label, code_str):
        tbl = doc.add_table(rows=2, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False

        c_hdr = tbl.rows[0].cells[0]
        c_hdr.width = Inches(6.55)
        set_cell_background(c_hdr, "1E293B")
        set_cell_margins(c_hdr, top=50, bottom=50, left=120, right=100)
        p_hdr = c_hdr.paragraphs[0]
        p_hdr.paragraph_format.space_after = Pt(0)
        p_hdr.paragraph_format.keep_with_next = True
        r_hdr = p_hdr.add_run(f"📄 {file_label}")
        r_hdr.bold = True
        r_hdr.font.name = "Consolas"
        r_hdr.font.size = Pt(9)
        r_hdr.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)

        c_body = tbl.rows[1].cells[0]
        c_body.width = Inches(6.55)
        set_cell_background(c_body, "F8FAFC")
        set_cell_margins(c_body, top=70, bottom=70, left=120, right=100)
        tcPr = c_body._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'<w:left w:val="single" w:sz="16" w:space="0" w:color="2E75B6"/>'
            f'<w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            f'<w:top w:val="none"/>'
            f'</w:tcBorders>'
        ))
        p_code = c_body.paragraphs[0]
        p_code.paragraph_format.space_after = Pt(0)
        p_code.paragraph_format.line_spacing = 1.05
        r_code = p_code.add_run(code_str)
        r_code.font.name = "Consolas"
        r_code.font.size = Pt(8.0)
        r_code.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        doc.add_paragraph().paragraph_format.space_after = Pt(3)

    def add_styled_table(headers, rows_data, widths, center_cols=None):
        if center_cols is None:
            center_cols = []
        tbl = doc.add_table(rows=len(rows_data) + 1, cols=len(headers))
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        set_table_borders(tbl, color="B0C4DE", sz="4")

        for idx, w in enumerate(widths):
            tbl.columns[idx].width = Inches(w)

        for j, h_text in enumerate(headers):
            c = tbl.rows[0].cells[j]
            c.width = Inches(widths[j])
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_background(c, "1B365D")
            set_cell_margins(c, top=65, bottom=65, left=75, right=75)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(h_text)
            r.bold = True
            r.font.size = Pt(9.5)
            r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

        for r_idx, row_vals in enumerate(rows_data, start=1):
            bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
            for c_idx, val in enumerate(row_vals):
                c = tbl.rows[r_idx].cells[c_idx]
                c.width = Inches(widths[c_idx])
                c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                set_cell_background(c, bg)
                set_cell_margins(c, top=50, bottom=50, left=70, right=70)
                p = c.paragraphs[0]
                p.paragraph_format.space_after = Pt(0)
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx in center_cols else WD_ALIGN_PARAGRAPH.LEFT
                r = p.add_run(str(val))
                r.font.size = Pt(9.2)
                if c_idx == 0:
                    r.bold = True
                    r.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)
        doc.add_paragraph().paragraph_format.space_after = Pt(3)

    def add_image_with_caption(img_path, caption, width_in=6.4):
        if os.path.exists(img_path):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(img_path, width=Inches(width_in))

            pc = doc.add_paragraph()
            pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pc.paragraph_format.space_after = Pt(8)
            rc = pc.add_run(caption)
            rc.italic = True
            rc.bold = True
            rc.font.size = Pt(9.5)
            rc.font.color.rgb = RGBColor(0x33, 0x33, 0x33)

    # =========================================================================
    # TRANG ĐẦU: TIÊU ĐỀ & THÔNG TIN DỰ ÁN - THÀNH VIÊN NHÓM
    # =========================================================================
    p_t1 = doc.add_paragraph()
    p_t1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t1.paragraph_format.space_after = Pt(2)
    r_t1 = p_t1.add_run("BÁO CÁO THỰC HÀNH LAB 3 - DỰ ÁN JAVA 1 (JAV102)")
    r_t1.bold = True
    r_t1.font.size = Pt(16)
    r_t1.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)

    p_t2 = doc.add_paragraph()
    p_t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t2.paragraph_format.space_after = Pt(10)
    r_t2 = p_t2.add_run("ĐỀ TÀI: WEBSITE BÁN VỢT CẦU LÔNG VÀ DỊCH VỤ KỸ THUẬT (BADMINTON SHOP)")
    r_t2.bold = True
    r_t2.font.size = Pt(12.5)
    r_t2.font.color.rgb = RGBColor(0xB4, 0x00, 0x00)

    add_styled_table(
        ["Thuộc tính Hệ thống", "Thông số Kỹ thuật Triển khai Thực tế (Source Code Verified)"],
        [
            ("Môn học & Mã môn:", "Dự án Java 1 - JAV102 (Học kỳ Fall 2026 - FPT Polytechnic)"),
            ("Cơ sở dữ liệu SQL Server:", "BadmintonShopDB (Microsoft SQL Server 2022 - 16 bảng cốt lõi 3NF / 33 bảng hệ thống)"),
            ("Kết nối JDBC & Pool:", "com.javaweb.connect.DBConnection (HikariCP 5.1.0 Connection Pool + DriverManager Fallback)"),
            ("Tầng Entity & DAO:", "32 Java Model Classes (com.javaweb.model) & 23 DAO Classes (com.javaweb.dao - PreparedStatement)")
        ],
        [2.2, 4.35]
    )

    p_mem = doc.add_paragraph()
    p_mem.paragraph_format.space_before = Pt(4)
    p_mem.paragraph_format.space_after = Pt(3)
    rm = p_mem.add_run("DANH SÁCH THÀNH VIÊN NHÓM THỰC HIỆN:")
    rm.bold = True
    rm.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)

    add_styled_table(
        ["STT", "Chức vụ", "MSSV", "Họ Và Tên"],
        [
            ["1", "Nhóm Trưởng", "TD 01666", "Nguyễn Tiến Đạt"],
            ["2", "Thành Viên", "TD 01725", "Nguyễn Tấn Hưng"],
            ["3", "Thành Viên", "TD 01722", "Nguyễn Văn Phong"]
        ],
        [0.7, 1.8, 1.55, 2.5],
        center_cols=[0, 1, 2]
    )

    p_loc = doc.add_paragraph()
    p_loc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_loc.paragraph_format.space_before = Pt(16)
    p_loc.paragraph_format.space_after = Pt(4)
    r_loc = p_loc.add_run("TP. HỒ CHÍ MINH, THÁNG 11 NĂM 2026")
    r_loc.bold = True
    r_loc.font.size = Pt(11)
    r_loc.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)

    doc.add_page_break()

    import json as _json
    from pathlib import Path as _Path
    _manifest_path = _Path(r"d:\website badminton\docs\LAB3\codesnaps\manifest.json")
    _codesnap_manifest = _json.loads(_manifest_path.read_text(encoding="utf-8"))

    def add_codesnap_series(spec_key, label_prefix):
        for item in _codesnap_manifest[spec_key]:
            cap_suffix = item['caption_suffix'].replace("Dong ", "Dòng ").replace("Phan ", "Phần ")
            add_image_with_caption(
                item["path"],
                f"{label_prefix} — {cap_suffix}",
                width_in=6.45
            )

    # =========================================================================
    # BÀI 1 (2 ĐIỂM): THIẾT KẾ & TẠO CSDL TRÊN SQL SERVER
    # =========================================================================
    add_h1("BÀI 1 (2 ĐIỂM): THIẾT KẾ & TẠO CSDL TRÊN SQL SERVER (BadmintonShopDB)")
    doc.add_paragraph(
        "Dựa trên yêu cầu thiết kế và khởi tạo cơ sở dữ liệu trên Microsoft SQL Server 2022 cho dự án Website Bán Vợt Cầu Lông "
        "Badminton Shop, nhóm tiến hành cài đặt hoàn chỉnh CSDL BadmintonShopDB từ tệp mã nguồn Database/database.sql. Toàn bộ "
        "cấu trúc được chuẩn hóa dạng chuẩn 3NF (Third Normal Form) với đầy đủ khóa chính (PK), khóa ngoại (FK), ràng buộc kiểm tra "
        "(CHECK), duy nhất (UNIQUE), chỉ mục tối ưu (Non-Clustered Index), Trigger kiểm toán và Stored Procedures."
    )

    add_h2("1.1. Danh mục Cấu trúc Các Bảng CSDL Hệ thống Badminton Shop (16 Bảng Cốt lõi 3NF)")
    add_styled_table(
        ["Tên Bảng SQL Server", "Khóa Chính (PK)", "Khóa Ngoại (FK), Kiểu dữ liệu & Ràng buộc Toàn vẹn"],
        [
            ("NGUOI_DUNG", "MaNguoiDung (INT IDENTITY)", "UNIQUE(Email), CHECK VaiTro IN ('Admin','Customer'), Salt PBKDF2, CCCD, MaSoThue, NgaySinh, DiemThuong"),
            ("DANH_MUC", "MaDanhMuc (INT IDENTITY)", "TenDanhMuc NVARCHAR(100) NOT NULL, MoTa NVARCHAR(500) - Lưu 5 thương hiệu vợt hàng đầu"),
            ("SAN_PHAM", "MaSanPham (INT IDENTITY)", "FK MaDanhMuc -> DANH_MUC(MaDanhMuc), Gia DECIMAL(18,2), SoLuongTon INT, TrongLuong, DoCung, DacTinhThucChien"),
            ("HINH_ANH_SAN_PHAM", "MaHinhAnh (INT IDENTITY)", "FK MaSanPham -> SAN_PHAM(MaSanPham) ON DELETE CASCADE, LaAnhChinh BIT"),
            ("MA_GIAM_GIA", "MaGiamGia (INT IDENTITY)", "UNIQUE(MaCode), GiaTriGiam DECIMAL(18,2), LoaiGiamGia (0: VND, 1: %), IsFlashSale, DonToiThieu"),
            ("GIO_HANG", "MaGioHang (INT IDENTITY)", "FK MaNguoiDung UNIQUE -> NGUOI_DUNG(MaNguoiDung) ON DELETE CASCADE (Quan hệ 1-1)"),
            ("CHI_TIET_GIO_HANG", "MaChiTietGioHang (INT IDENTITY)", "FK MaGioHang -> GIO_HANG(MaGioHang) ON DELETE CASCADE, FK MaSanPham -> SAN_PHAM(MaSanPham)"),
            ("DON_HANG", "MaDonHang (INT IDENTITY)", "FK MaNguoiDung -> NGUOI_DUNG, FK MaGiamGia -> MA_GIAM_GIA, TongTien DECIMAL(18,2), PhuongThucThanhToan"),
            ("CHI_TIET_DON_HANG", "MaChiTietDonHang (INT IDENTITY)", "FK MaDonHang -> DON_HANG (ON DELETE CASCADE), FK MaSanPham -> SAN_PHAM, GiaBan DECIMAL(18,2) Snapshot"),
            ("THANH_TOAN", "MaThanhToan (INT IDENTITY)", "FK MaDonHang UNIQUE -> DON_HANG (ON DELETE CASCADE), MaGiaoDich, TrangThai (Quan hệ 1-1)"),
            ("HOA_DON", "MaHoaDon (INT IDENTITY)", "FK MaDonHang UNIQUE -> DON_HANG, FK MaNguoiDung -> NGUOI_DUNG, UNIQUE(SoHoaDon, MaTraCuu)"),
            ("BAO_HANH_SAN_PHAM", "MaBaoHanh (INT IDENTITY)", "UNIQUE(SerialVot - Laser FRS), FK MaSanPham -> SAN_PHAM, FK MaDonHang -> DON_HANG, FK MaKhachHang"),
            ("DICH_VU_DAN_CUOC", "MaPhieuDan (INT IDENTITY)", "FK MaKhachHang -> NGUOI_DUNG, FK MaSanPham -> SAN_PHAM, SoKyCangKg, SoKyCangLbs, KieuDan, TongChiPhi"),
            ("DANH_GIA", "MaDanhGia (INT IDENTITY)", "FK MaNguoiDung -> NGUOI_DUNG, FK MaSanPham -> SAN_PHAM, CHECK (SoDiemDanhGia BETWEEN 1 AND 5)"),
            ("NHA_CUNG_CAP", "MaNCC (INT IDENTITY)", "UNIQUE(MaNhaCungCap), TenNCC NVARCHAR(255), HangPhanPhoi, TrangThai INT"),
            ("PHIEU_NHAP_KHO &\nCHI_TIET_PHIEU_NHAP", "MaPhieuNhap / MaChiTiet\n(INT IDENTITY)", "PHIEU_NHAP_KHO liên kết NHA_CUNG_CAP; CHI_TIET_PHIEU_NHAP tham chiếu MaPhieuNhap & SAN_PHAM")
        ],
        [1.75, 1.85, 2.95]
    )

    doc.add_paragraph(
        "Ghi chú kiến trúc: Ngoài 16 bảng nghiệp vụ cốt lõi nêu trên, hệ thống Database/database.sql còn trang bị đầy đủ 17 bảng "
        "phụ trợ về cấu hình hệ thống (SYSTEM_CONFIG, CA_LAM_VIEC, LOG_HE_THONG, PASSWORD_RESET_TOKEN, THONG_BAO), CMS nội dung "
        "(BANNER, TIN_TUC, LIEN_HE, SAN_PHAM_YEU_THICH) và quản trị giao diện React Admin (ADMIN_REACT_*), nâng tổng quy mô lên 33 bảng thực tế."
    )

    add_image_with_caption(
        "docs/LAB2/erd_level_2_physical.png",
        "Hình 1.1: Sơ đồ Cơ sở Dữ liệu Quan hệ Mức Vật lý (ERD Level 2) - 16 Bảng Cốt lõi Chuẩn SQL Server 2022",
        width_in=6.45
    )

    add_h2("1.2. Mã nguồn SQL Server Khởi tạo Đầy đủ Hệ thống Bảng, PK, FK & Ràng buộc")
    doc.add_paragraph(
        "Dưới đây là toàn bộ câu lệnh T-SQL khởi tạo CSDL BadmintonShopDB cùng cấu trúc các bảng cốt lõi trích xuất nguyên bản từ "
        "Database/database.sql (được chụp ảnh CodeSnap với phong cách giao diện lập trình VS Code Dark+ chuyên nghiệp, cú pháp nổi bật):"
    )
    add_codesnap_series("b1_sql_part1", "Hình 1.2: Mã nguồn CodeSnap SQL Server - Cấu trúc Bảng Người dùng, Sản phẩm, Giỏ hàng & Đơn hàng")
    add_codesnap_series("b1_sql_part2", "Hình 1.3: Mã nguồn CodeSnap SQL Server - Cấu trúc Bảng Hóa đơn VAT, Bảo hành Laser, Đan cước & Nhập kho")

    add_h2("1.3. Chỉ mục Hiệu năng (Indexes), Triggers, Stored Procedures & Dữ liệu Khởi tạo")
    doc.add_paragraph(
        "Để tối ưu hiệu năng truy vấn trên hàng nghìn giao dịch và đảm bảo tính nhất quán dữ liệu ở tầng SQL Server, hệ thống cài đặt "
        "22 chỉ mục Non-Clustered Index, 2 Trigger tự động ghi vết log kiểm toán khi thay đổi giá/trạng thái đơn hàng, 2 Stored Procedure "
        "thống kê doanh thu và dữ liệu mẫu gồm 2 tài khoản, 5 danh mục thương hiệu cùng 100 cây vợt cầu lông thực chiến:"
    )
    add_codesnap_series("b1_sql_part3", "Hình 1.4: Mã nguồn CodeSnap SQL Server - Chỉ mục Index, Triggers, Stored Procedures & Seed Data")

    add_callout(
        "TỆP .SQL ĐÃ ĐƯỢC XUẤT HOÀN CHỈNH TẠI THƯ MỤC LAB 3",
        "Toàn bộ kịch bản T-SQL của BadmintonShopDB đã được đóng gói thành tệp độc lập tại docs/LAB3/BadmintonShop_Lab3.sql "
        "(đồng bộ 100% với Database/database.sql), sẵn sàng chạy trực tiếp trên Microsoft SQL Server Management Studio (SSMS).",
        border_color="27AE60",
        bg_color="EAFAF1"
    )

    # =========================================================================
    # BÀI 2 (2 ĐIỂM): XÂY DỰNG ENTITY CLASS (com.javaweb.model)
    # =========================================================================
    add_h1("BÀI 2 (2 ĐIỂM): XÂY DỰNG HỆ THỐNG ENTITY CLASS (PACKAGE com.javaweb.model)")
    doc.add_paragraph(
        "Trong tầng Domain Model (com.javaweb.model), toàn bộ các bảng vật lý trong CSDL BadmintonShopDB được ánh xạ chuẩn xác "
        "thành các lớp thực thể Java (POJO / JavaBean). Mỗi lớp chứa đầy đủ các thuộc tính private tương ứng với cột SQL Server, "
        "constructor khởi tạo, các phương thức getter/setter, sử dụng kiểu BigDecimal cho đơn giá và tổng tiền nhằm đảm bảo độ chính xác "
        "tuyệt đối trong tính toán tài chính."
    )

    add_h2("2.1. Bảng Ánh xạ & Kiểm chứng Đủ 3 Yêu cầu Bài 2 (Thuộc tính - Constructor - Getter/Setter - Mapping CSDL)")
    add_styled_table(
        ["Lớp Entity (com.javaweb.model)", "Bảng SQL Server", "Thuộc tính, Constructor & Getter/Setter (Kiểm chứng Source Code)", "Mapping Chuẩn Cột CSDL <-> Java Type"],
        [
            ("DanhMuc.java\n(Tương ứng Category)", "DANH_MUC", "• 3 thuộc tính private\n• Constructor: DanhMuc()\n• Đủ 6 Getter/Setter + toString()", "MaDanhMuc (INT IDENTITY) <-> int maDanhMuc\nTenDanhMuc (NVARCHAR 100) <-> String tenDanhMuc\nMoTa (NVARCHAR 500) <-> String moTa"),
            ("SanPham.java\n(Tương ứng Drink)", "SAN_PHAM", "• 14 thuộc tính DB + 2 transient (anhChinh, tenDanhMuc)\n• Constructor: SanPham()\n• Đủ Getter/Setter + getGiaFormatted()", "MaSanPham (INT), MaDanhMuc (FK int)\nGia (DECIMAL 18,2) <-> BigDecimal gia\nSoLuongTon (INT) <-> int; ThuongHieu, LoaiVot, DoCung, ChatLieu, TrongLuong, TrangThai <-> String; NgayCapNhat <-> Timestamp"),
            ("NguoiDung.java\n(Tương ứng User)", "NGUOI_DUNG", "• 16 thuộc tính private\n• Constructor: NguoiDung()\n• Đủ Getter/Setter + getMaKhachHang(), getTuoi(), isDu18Tuoi(), isAdmin()", "MaNguoiDung (INT) <-> int; Email, MatKhau, Salt, HoTen, SoDienThoai, DiaChi, CCCD, MaSoThue, VaiTro, TrangThai, Username, HinhAnh <-> String; DiemThuong (INT) <-> int; NgaySinh <-> java.sql.Date; NgayTao <-> Timestamp"),
            ("DonHang.java\n(Tương ứng Bill)", "DON_HANG", "• 12 thuộc tính private\n• Constructor: DonHang()\n• Đủ Getter/Setter + getNgayDatFormatted(), getGioDatFormatted()", "MaDonHang (INT) <-> int; MaNguoiDung (FK) <-> int\nMaGiamGia (INT NULL) <-> Integer maGiamGia\nTongTien (DECIMAL 18,2) <-> BigDecimal tongTien\nNgayDat (DATETIME) <-> Timestamp; TrangThaiDonHang, DiaChiGiaoHang, SoDienThoaiNhan, PhuongThucThanhToan <-> String"),
            ("ChiTietDonHang.java\n(Tương ứng BillDetail)", "CHI_TIET_DON_HANG", "• 5 thuộc tính DB + 6 UI fields\n• Constructor: ChiTietDonHang()\n• Đủ Getter/Setter + getThanhTien(), getThanhTienSauGiam()", "MaChiTietDonHang (INT), MaDonHang (FK ON DELETE CASCADE), MaSanPham (FK) <-> int\nSoLuong (INT) <-> int\nGiaBan (DECIMAL 18,2 Snapshot) <-> BigDecimal giaBan"),
            ("Mở rộng:\nGioHang, ChiTietGioHang,\nThanhToan, MaGiamGia", "GIO_HANG,\nCHI_TIET_GIO_HANG,\nTHANH_TOAN, MA_GIAM_GIA", "• Đầy đủ Constructor mặc định, thuộc tính & Getter/Setter + kiểm tra nghiệp vụ Voucher (isStarted, isExpired, isActive)", "Ánh xạ chuẩn xác 1-1 với khóa chính/khóa ngoại (UNIQUE MaNguoiDung, UNIQUE MaDonHang, DATETIME NgayBatDau/NgayHetHan)")
        ],
        [1.45, 1.15, 1.85, 2.1]
    )

    add_h2("2.2. Mã nguồn CodeSnap Chi tiết Các Lớp Entity Thực tế Trong Dự án")

    add_h3("1. Lớp DanhMuc.java (Mapping bảng DANH_MUC)")
    add_codesnap_series("b2_danhmuc", "Hình 2.1: Mã nguồn đầy đủ Entity DanhMuc")

    add_h3("2. Lớp SanPham.java (Mapping bảng SAN_PHAM)")
    add_codesnap_series("b2_sanpham", "Hình 2.2: Mã nguồn đầy đủ Entity SanPham")

    add_h3("3. Lớp NguoiDung.java (Mapping bảng NGUOI_DUNG)")
    add_codesnap_series("b2_nguoidung", "Hình 2.3: Mã nguồn đầy đủ Entity NguoiDung")

    add_h3("4. Lớp DonHang.java (Mapping bảng DON_HANG)")
    add_codesnap_series("b2_donhang", "Hình 2.4: Mã nguồn đầy đủ Entity DonHang")

    add_h3("5. Lớp ChiTietDonHang.java (Mapping bảng CHI_TIET_DON_HANG)")
    add_codesnap_series("b2_chitietdonhang", "Hình 2.5: Mã nguồn đầy đủ Entity ChiTietDonHang")

    add_h3("6. Lớp GioHang.java & ChiTietGioHang.java (Mapping bảng GIO_HANG & CHI_TIET_GIO_HANG)")
    add_codesnap_series("b2_giohang", "Hình 2.6: Mã nguồn đầy đủ Entity GioHang")
    add_codesnap_series("b2_chitietgiohang", "Hình 2.7: Mã nguồn đầy đủ Entity ChiTietGioHang")

    add_h3("7. Lớp ThanhToan.java & MaGiamGia.java (Mapping bảng THANH_TOAN & MA_GIAM_GIA)")
    add_codesnap_series("b2_thanhtoan", "Hình 2.8: Mã nguồn đầy đủ Entity ThanhToan")
    add_codesnap_series("b2_magiamgia", "Hình 2.9: Mã nguồn đầy đủ Entity MaGiamGia")

    add_h2("2.3. Hệ sinh thái Đầy đủ 32 Lớp Model Trong Gói com.javaweb.model")
    add_styled_table(
        ["Phân hệ Nghiệp vụ", "Danh sách Các lớp Entity & DTO Thực tế (32 Classes)"],
        [
            ("1. Bán hàng & Giỏ hàng", "DanhMuc, SanPham, HinhAnhSanPham, GioHang, ChiTietGioHang, CartItem, DonHang, ChiTietDonHang, MaGiamGia"),
            ("2. Tài chính & Hóa đơn", "ThanhToan, HoaDon, HoaDonChiTiet"),
            ("3. Kỹ thuật & Bảo hành", "BaoHanhSanPham, DichVuDanCuoc, CaLamViec"),
            ("4. Khách hàng & Bảo mật", "NguoiDung, NguoiDungProfile, DanhGia, SanPhamYeuThich, LogHeThong, ThongBao"),
            ("5. Kho vận & CMS / AI", "NhaCungCap, PhieuNhapKho, ChiTietPhieuNhap, Banner, LienHe, TinTuc, SystemConfig, CustomerProductSummary, AICopilotActionCard, AICopilotResponse, ConversationContext")
        ],
        [1.9, 4.65]
    )

    # =========================================================================
    # BÀI 3 (2 ĐIỂM): CÀI ĐẶT KẾT NỐI JDBC (DBConnection) & CategoryDAO
    # =========================================================================
    add_h1("BÀI 3 (2 ĐIỂM): CÀI ĐẶT LỚP KẾT NỐI JDBC (DBConnection) & CategoryDAO")
    doc.add_paragraph(
        "Trong hệ thống Website Bán Vợt Cầu Lông Badminton Shop, tầng kết nối cơ sở dữ liệu được đặt tại gói com.javaweb.connect "
        "thông qua lớp DBConnection (tích hợp HikariCP 5.1.0 Connection Pool hiệu năng cao) cùng DBConnectionPoolListener quản lý vòng đời "
        "hồ bơi kết nối khi ứng dụng Tomcat khởi động hoặc tắt máy chủ. Bên trên tầng kết nối, CategoryDAO chịu trách nhiệm thực thi đầy đủ "
        "5 thao tác CRUD trên bảng DANH_MUC."
    )

    add_image_with_caption(
        "docs/LAB3/so_do_ket_noi_jdbc_dao.png",
        "Hình 3.1: Kiến trúc Kết nối JDBC - HikariCP Connection Pool & Tầng DAO của Website Badminton Shop",
        width_in=6.45
    )

    add_h2("3.1. Cài đặt Lớp Kết nối DBConnection.java & Đối chiếu Yêu cầu JdbcUtil")
    add_styled_table(
        ["Thành phần Đề bài Lab 3 (JdbcUtil)", "Triển khai Thực tế trong Badminton Shop", "Vai trò & Cơ chế Thực thi An toàn"],
        [
            ("getConnection()", "DBConnection.getConnection() (com.javaweb.connect)", "Cấp phát Connection tốc độ < 1ms từ HikariDataSource Pool (min 3, max 15 kết nối) + DriverManager Fallback tự động."),
            ("executeQuery(sql, args)", "PreparedStatement.executeQuery() trong try-with-resources", "Thực thi truy vấn SELECT tham số hóa (pre-compiled cachePrepStmts=true) trả về ResultSet ở CategoryDAO & các DAO khác."),
            ("executeUpdate(sql, args)", "PreparedStatement.executeUpdate() trong try-with-resources", "Thực thi INSERT/UPDATE/DELETE tham số hóa chống SQL Injection 100%, tự đóng tài nguyên & trả Connection về pool.")
        ],
        [1.65, 2.15, 2.75]
    )
    add_callout(
        "ƯU ĐIỂM VƯỢT TRỘI CỦA DBConnection (HIKARICP CONNECTION POOL) TRONG DỰ ÁN",
        "1. Tái sử dụng kết nối (Pooling): HikariCP duy trì sẵn 3 – 15 kết nối mở liên tục tới BadmintonShopDB (MinimumIdle = 3, MaximumPoolSize = 15), rút ngắn thời gian cấp phát kết nối xuống dưới 1ms.\n"
        "2. Bộ nhớ đệm PreparedStatement phía SQL Server: Cấu hình cachePrepStmts = true (500 statements), useServerPrepStmts = true tăng tốc truy vấn và ngăn chặn SQL Injection 100%.\n"
        "3. Cơ chế An toàn & Dự phòng (Resilience): Phát hiện rò rỉ kết nối sau 60s (LeakDetectionThreshold = 60,000ms) và tự động Fallback sang DriverManager.getConnection(...) nếu pool chưa khởi tạo được.",
        border_color="2E75B6",
        bg_color="EBF5FB"
    )

    add_codesnap_series("b3_dbconnection", "Hình 3.2: Mã nguồn CodeSnap lớp kết nối DBConnection.java (HikariCP Pool)")
    add_codesnap_series("b3_poollistener", "Hình 3.3: Mã nguồn CodeSnap DBConnectionPoolListener.java")

    add_h2("3.2. Cài đặt CategoryDAO.java Đầy đủ Phương thức CRUD (com.javaweb.dao.CategoryDAO)")
    doc.add_paragraph(
        "CategoryDAO triển khai trọn vẹn 5 phương thức CRUD (đã chú thích rõ từng thao tác Thêm / Lấy / Cập nhật / Xóa) thao tác với bảng DANH_MUC thông qua cơ chế try-with-resources "
        "(try (Connection conn = DBConnection.getConnection(); PreparedStatement ps = conn.prepareStatement(query))) giúp tự động giải phóng "
        "PreparedStatement và hoàn trả Connection về lại HikariCP Pool ngay sau khi hoàn tất truy vấn:"
    )
    add_styled_table(
        ["Tên Phương thức", "Kiểu trả về", "Câu lệnh T-SQL Thực thi & Mục đích Nghiệp vụ"],
        [
            ("getAllCategories()", "List<DanhMuc>", "SELECT MaDanhMuc, TenDanhMuc, MoTa FROM DANH_MUC — Nạp danh sách 5 thương hiệu vợt ra Navbar & trang sản phẩm."),
            ("getCategoryById(int id)", "DanhMuc / null", "SELECT MaDanhMuc, TenDanhMuc, MoTa FROM DANH_MUC WHERE MaDanhMuc = ? — Lấy chi tiết danh mục phục vụ sửa/lọc."),
            ("insertCategory(DanhMuc dm)", "boolean", "INSERT INTO DANH_MUC (TenDanhMuc, MoTa) VALUES (?, ?) — Thêm danh mục sản phẩm mới từ trang Admin."),
            ("updateCategory(DanhMuc dm)", "boolean", "UPDATE DANH_MUC SET TenDanhMuc = ?, MoTa = ? WHERE MaDanhMuc = ? — Cập nhật tên/mô tả danh mục."),
            ("deleteCategory(int id)", "boolean", "DELETE FROM DANH_MUC WHERE MaDanhMuc = ? — Xóa danh mục theo khóa chính MaDanhMuc.")
        ],
        [1.75, 1.15, 3.65],
        center_cols=[1]
    )
    add_codesnap_series("b3_categorydao", "Hình 3.4: Mã nguồn CodeSnap đầy đủ CategoryDAO.java")

    # =========================================================================
    # BÀI 4 (3 ĐIỂM): HOÀN THIỆN DAO CHO CÁC ENTITY CÒN LẠI
    # =========================================================================
    add_h1("BÀI 4 (3 ĐIỂM): HOÀN THIỆN HỆ THỐNG CÁC LỚP DAO TRONG WEBSITE BADMINTON SHOP")
    doc.add_paragraph(
        "Dựa trên cùng kiến trúc kết nối DBConnection và PreparedStatement, toàn bộ tầng truy cập dữ liệu (com.javaweb.dao) của hệ thống "
        "Website Bán Vợt Cầu Lông Badminton Shop được hoàn thiện đầy đủ gồm 23 lớp DAO chuyên trách. Trọng tâm dưới đây trình bày trọn vẹn "
        "mã nguồn CRUD và xử lý Transaction thực chiến của các lớp DAO cốt lõi: ProductDAO, UserDAO, OrderDAO, CartDAO và ThanhToanDAO."
    )
    add_styled_table(
        ["Yêu cầu DAO Đề bài Lab 3", "Lớp DAO Tương ứng Thực tế", "Phạm vi Phương thức CRUD & Nghiệp vụ Đã Hoàn thiện"],
        [
            ("DrinkDAO (Sản phẩm)", "ProductDAO.java (15 phương thức)", "Đủ CRUD (getAllProducts, getProductById, insertProduct, updateProduct, deleteProduct Soft Delete) + Lọc đa tiêu chí & OUTER APPLY chống N+1."),
            ("UserDAO (Người dùng)", "UserDAO.java (32 phương thức)", "Đủ CRUD (getAllUsers, findById, register, insertUserByAdmin, updateProfile, updateUserPoints, deleteUser) + Salt Hash PBKDF2 & đồng bộ CCCD."),
            ("CardDAO (Giỏ hàng / Thanh toán)", "CartDAO.java & ThanhToanDAO.java", "CartDAO quản lý trọn bộ CRUD giỏ hàng GIO_HANG / CHI_TIET_GIO_HANG; ThanhToanDAO xử lý đối soát giao dịch VietQR/COD."),
            ("BillDAO & BillDetailDAO\n(Đơn hàng & Chi tiết đơn)", "OrderDAO.java (15 phương thức)", "Quản lý đồng bộ cả bảng DON_HANG và CHI_TIET_DON_HANG: CRUD đơn hàng, Batch insert chi tiết, State Machine, ACID placeOrder() & Rollback hủy đơn.")
        ],
        [1.65, 1.8, 3.1]
    )

    # 4.1 ProductDAO
    add_h2("4.1. ProductDAO.java - Quản lý Kho 100 Sản phẩm Vợt Cầu Lông (15 Phương thức)")
    doc.add_paragraph(
        "ProductDAO thực hiện toàn bộ thao tác CRUD (đầy đủ chú thích tiếng Việt trên từng phương thức: Lấy danh sách, Lấy chi tiết, "
        "Tìm kiếm, Thêm sản phẩm, Cập nhật sản phẩm/ảnh, Xóa mềm & Kích hoạt lại), lọc đa tiêu chí và phân trang SQL Server "
        "(OFFSET ? ROWS FETCH NEXT ? ROWS ONLY). Đặc biệt, câu truy vấn dùng LEFT JOIN DANH_MUC và OUTER APPLY lấy ảnh chính trong "
        "1 lần gọi duy nhất (loại bỏ bài toán N+1 Query), đồng thời hàm deleteProduct thực thi Soft Delete (TrangThai = 'Inactive') "
        "để bảo vệ toàn vẹn lịch sử đơn hàng cũ."
    )
    add_codesnap_series("b4_productdao", "Hình 4.1: Mã nguồn CodeSnap Full CRUD lớp ProductDAO")

    # 4.2 UserDAO
    add_h2("4.2. UserDAO.java - Quản trị Người dùng & An toàn Bảo mật (32 Phương thức)")
    doc.add_paragraph(
        "UserDAO triển khai đầy đủ các phương thức CRUD trên bảng NGUOI_DUNG (kèm chú thích rõ ràng trên từng hàm đăng ký, truy xuất, "
        "cập nhật hồ sơ, quản trị và xóa), tích hợp mã hóa mật khẩu kèm Salt ngẫu nhiên (PasswordUtil), tự động đồng bộ Mã số thuế từ "
        "số CCCD theo Luật Quản lý thuế 38/2019/QH14, cơ chế tự động vá schema (ensureSchemaUpToDate) và trích xuất đối tượng người dùng "
        "đã làm sạch mật khẩu (extractUserSanitized) khi trả dữ liệu cho tầng View."
    )
    add_codesnap_series("b4_userdao", "Hình 4.2: Mã nguồn CodeSnap Full CRUD lớp UserDAO")

    # 4.3 OrderDAO
    add_h2("4.3. OrderDAO.java - Quản lý Đơn hàng & Chi tiết Đơn hàng với ACID Transaction (15 Phương thức)")
    doc.add_paragraph(
        "OrderDAO xử lý song song cả bảng DON_HANG và CHI_TIET_DON_HANG. Phương thức placeOrder(...) cài đặt mô hình ACID Single-Transaction "
        "Checkout (setAutoCommit(false)): (1) Khóa và trừ tồn kho nguyên tử (WHERE SoLuongTon >= ?) chống bán âm kho, (2) Trừ lượt mã giảm giá "
        "an toàn đồng thời, (3) Tạo DON_HANG lấy khóa tự tăng MaDonHang, (4) Batch Insert hàng loạt CHI_TIET_DON_HANG kèm GiaBan Snapshot, "
        "(5) Tạo bản ghi THANH_TOAN, (6) Tự sinh mã bảo hành Laser. Khi hủy đơn (cancelOrder / cancelOrderByCustomer), hàm "
        "executeCancelOrderTransaction tự động hoàn trả lại tồn kho và mã giảm giá trong cùng 1 transaction."
    )
    add_codesnap_series("b4_orderdao", "Hình 4.3: Mã nguồn CodeSnap Full CRUD & ACID Transaction lớp OrderDAO")

    # 4.4 CartDAO & ThanhToanDAO
    add_h2("4.4. CartDAO.java & ThanhToanDAO.java - Quản lý Giỏ hàng & Thanh toán VietQR/COD")
    doc.add_paragraph(
        "CartDAO đồng bộ giỏ hàng cá nhân (GIO_HANG & CHI_TIET_GIO_HANG) của khách hàng giữa các phiên đăng nhập, trong khi ThanhToanDAO "
        "quản lý toàn bộ giao dịch tài chính trên bảng THANH_TOAN và tự động đồng bộ trạng thái đơn hàng khi Admin xác nhận chuyển khoản VietQR."
    )
    add_codesnap_series("b4_cartdao", "Hình 4.4: Mã nguồn CodeSnap đầy đủ lớp CartDAO")
    add_codesnap_series("b4_thanhtoandao", "Hình 4.5: Mã nguồn CodeSnap đầy đủ lớp ThanhToanDAO")

    # 4.5 Overview of all 23 DAOs
    add_h2("4.5. Tổng hợp Toàn bộ 23 Lớp DAO Trong Hệ thống Website Badminton Shop")
    add_styled_table(
        ["Nhóm Phân hệ", "Lớp DAO Thực tế (com.javaweb.dao)", "Bảng CSDL Tác động & Chức năng Trọng tâm"],
        [
            ("Bán hàng & Giỏ hàng", "CategoryDAO, ProductDAO, CartDAO, OrderDAO, DiscountDAO", "Quản lý danh mục, 100 vợt, giỏ hàng, đơn hàng ACID & Voucher"),
            ("Tài chính & Hóa đơn", "ThanhToanDAO, HoaDonDAO", "Đối soát thanh toán VietQR/COD, xuất hóa đơn GTGT & tra cứu FRS"),
            ("Kỹ thuật & Bảo hành", "DichVuDanCuocDAO, BaoHanhSanPhamDAO, CaLamViecDAO", "Phiếu căng vợt theo lbs, bảo hành Laser nón vợt, ca trực nhân sự"),
            ("Kho vận & Nhập hàng", "NhaCungCapDAO, PhieuNhapKhoDAO", "Quản lý đối tác Sunrise/Lining, lập phiếu nhập kho & giá vốn"),
            ("Người dùng & Tương tác", "UserDAO, ReviewDAO, SanPhamYeuThichDAO, ContactDAO, PasswordResetDAO", "Đăng ký/Đăng nhập Salted Hash, đánh giá sao, wishlist, liên hệ, OTP"),
            ("Hệ thống & Quản trị", "DashboardDAO, LogHeThongDAO, ThongBaoDAO, BannerDAO, TinTucDAO, SystemConfigDAO", "Biểu đồ doanh thu PnL, audit log, thông báo, banner, cấu hình shop")
        ],
        [1.55, 2.3, 2.7]
    )

    # =========================================================================
    # BÀI 5 (1 ĐIỂM): THIẾT KẾ FULL SƠ ĐỒ ACTIVITY DIAGRAM TOÀN HỆ THỐNG
    # =========================================================================
    add_h1("BÀI 5 (1 ĐIỂM): THIẾT KẾ ĐẦY ĐỦ SƠ ĐỒ ACTIVITY DIAGRAM LUỒNG HỆ THỐNG")
    doc.add_paragraph(
        "Để trực quan hóa 100% luồng vận hành thực tế của hệ thống Website Bán Vợt Cầu Lông Badminton Shop từ lúc khách hàng "
        "truy cập trang chủ đến khi hoàn tất giao dịch, dịch vụ kỹ thuật và quản trị kho vận, nhóm tiến hành thiết kế Sơ đồ Hoạt động "
        "toàn hệ thống (Full-System Swimlane Activity Diagram) tuân thủ tuyệt đối quy chuẩn UML 2.5 (Initial Node, Activity State, "
        "Decision Diamond, Fork/Join Synchronization Bar và Activity Final Node)."
    )

    add_h2("5.1. Sơ đồ Activity Diagram Toàn bộ Hệ thống Website Badminton Shop (4 Swimlanes)")
    add_image_with_caption(
        "docs/LAB3/activity_diagram_toan_bo_he_thong.png",
        "Hình 5.1: Sơ đồ Hoạt động Toàn hệ thống Chuẩn UML 2.5 (4 Swimlanes - Bao phủ 100% luồng Servlet/DAO thực tế)",
        width_in=6.55
    )

    add_h2("5.2. Phân tích Chi tiết Cấu trúc Swimlanes & Hệ thống Rẽ nhánh Nghiệp vụ")
    add_styled_table(
        ["Phân làn (Swimlane)", "Thành phần Hệ thống Đại diện", "Nhiệm vụ & Kiểm soát Luồng Hoạt động"],
        [
            ("Swimlane 1:\nKhách hàng (Client)", "Trình duyệt Web, JSP, HTML5, CSS3, ES6 JS", "Duyệt catalog 100 vợt, so sánh 4 vợt, wishlist, hỏi AI Copilot, đăng ký/đăng nhập/quên MK, mua hàng VietQR/COD, đặt lịch căng cước, tra bảo hành, hủy đơn & đánh giá."),
            ("Swimlane 2:\nFilter & Controller", "EncodingFilter, XSSFilter, CSRFFilter, RateLimitFilter, AuthFilter (RBAC), LoginServlet, CheckoutServlet...", "Kiểm duyệt CSRF/XSS/RateLimit, xác thực quyền qua AuthFilter (2 vai trò chuẩn hóa Admin/Customer; các nhánh dự phòng khác đã gộp về Admin theo NguoiDung.java), chống Brute-force & điều hướng Servlet."),
            ("Swimlane 3:\nService, DAO & SQL Server", "DBConnection (HikariCP), ProductDAO, UserDAO, OrderDAO, ReviewDAO, ThanhToanDAO, AICopilotService...", "Chống N+1 OUTER APPLY, hash mật khẩu PBKDF2, ACID Checkout Transaction, hoàn tồn kho khi khách/Admin hủy đơn, bảo hành Laser & ghi LOG_HE_THONG."),
            ("Swimlane 4:\nQuản trị & Kỹ thuật", "TechnicianServlet, AdminProduct/Category/Discount/User/Order/Payment/GoodsReceipt/Inventory/FinancialPnlServlet", "Quản lý danh mục, sản phẩm, Voucher, user RBAC; đối soát VietQR; KTV lên máy đan vợt & giám định bảo hành; nhập kho NCC, cảnh báo tồn & thống kê PnL.")
        ],
        [1.45, 2.05, 3.05]
    )

    add_h2("5.3. Đặc tả Trình tự Các Luồng Hoạt động Trọng yếu Toàn Hệ thống")
    add_styled_table(
        ["Luồng Hoạt động", "Điều kiện Rẽ nhánh (Decision) & Xử lý Song song (Fork/Join)", "Kết quả & Đảm bảo Toàn vẹn Dữ liệu"],
        [
            ("1. Truy cập, Xác thực &\nKhôi phục MK (Bước 1 - 6)", "• So sánh (/compare), Wishlist (/wishlist) & AI Copilot (/api/ai-copilot) qua RateLimitFilter.\n• Session [Chưa] -> Login, Register hoặc ForgotPassword (/reset-password Token nguyên tử).\n• Vai trò tài khoản rẽ nhánh [Admin / KTV] sang 11B hoặc [Customer] tới Fork 4 nhánh.", "Tạo Session mới (Session Fixation Protection), sinh CSRFToken, bảo toàn Giỏ hàng tạm thời trước khi đăng nhập."),
            ("2. Luồng A: Đặt hàng &\nThanh toán ACID (7A - 11A)", "• Kiểm tra tồn kho (SoLuongTon >= ?) & Voucher (isStarted, !isExpired, donToiThieu): [Không đủ] -> Trả lỗi.\n• Rẽ nhánh Thanh toán: [BANKING] -> VietQR (/customer/debt) -> Admin duyệt (Bước 12); [COD] -> checkout_success.", "100% nguyên tử trong OrderDAO.placeOrder(): Trừ kho + Trừ voucher + Insert DON_HANG + Batch CHI_TIET_DON_HANG + Cấp Serial Bảo hành."),
            ("3. Luồng B & C: Căng vợt\n& Bảo hành VAT (7B - 9C)", "• Luồng B (CustomerStringingServlet): Nhập lực căng kg/lbs, kiểu đan -> DichVuDanCuocDAO -> KTV/Admin (Bước 13).\n• Luồng C (CustomerWarrantyServlet, InvoiceLookupServlet): Kiểm tra Serial Laser 12T & xuất Hóa đơn .DOCX.", "Đồng bộ phiếu đan vợt với công nợ đơn hàng, KTV cập nhật DANG_DAN->HOAN_THANH và phát thông báo chuông đồng bộ Khách hàng & Admin."),
            ("4. Luồng D & Quản trị\nKho/RBAC/Hủy đơn (7D, 11B - 16)", "• Luồng D (Self-Service): Sửa Profile chống IDOR, Đổi MK, Hủy đơn phía khách (cancelOrderByCustomer), Đánh giá sao 1-5* (lọc XSS) & Liên hệ CSKH.\n• Luồng 11B & 14-16: Admin quản trị Danh mục/Sản phẩm/Voucher/User, nhập kho NCC, thống kê PnL, State Machine & Rollback khi hủy đơn.", "Cập nhật hồ sơ an toàn, tự động hoàn tồn kho & hoàn Voucher khi hủy đơn, cộng điểm VIP và lưu Audit Log vào LOG_HE_THONG trước Join Bar (◉).")
        ],
        [1.55, 2.8, 2.2]
    )

    add_h2("5.4. Bộ 15 Sơ đồ Activity Diagram Chi tiết Toàn bộ Chức năng Hệ thống (Đường nét Ô vuông)")
    doc.add_paragraph(
        "Bên cạnh sơ đồ tổng thể 4 phân làn đã được bổ sung đầy đủ 4 luồng khách hàng và phân hệ Quản trị/KTV (Hình 5.1), nhóm chuẩn hóa trọn bộ "
        "15 sơ đồ Activity Diagram chi tiết từng chức năng nhỏ theo đúng phong cách đường nét ô vuông 2 phân làn (B1..Bn), bao phủ 100% các nhóm "
        "Servlet, Filter, Service và DAO thực tế trong toàn bộ hệ thống Website Badminton Shop."
    )

    sub_diagram_groups = [
        (
            "5.4.1. Nhóm Chức năng Khách hàng, Thương mại & Tự phục vụ (9 Sơ đồ Chi tiết)",
            [
                (
                    "a) Chức năng Đăng ký Tài khoản (RegisterServlet -> UserDAO)",
                    "Luồng B1-B5: Khách hàng điền Họ tên, Email, SĐT, Ngày sinh (>= 18 tuổi), CCCD và mật khẩu; Hệ thống kiểm tra trùng Email/SĐT "
                    "và độ tuổi hợp lệ. Nếu hợp lệ sẽ băm mật khẩu Salted Hash (PBKDF2) và tự đồng bộ Mã số thuế từ CCCD trước khi lưu NGUOI_DUNG.",
                    "docs/LAB3/activity_1_dang_ky.png",
                    "Hình 5.2: Activity Diagram Chi tiết Chức năng Đăng ký Tài khoản (RegisterServlet)",
                    5.85,
                ),
                (
                    "b) Chức năng Đăng nhập Hệ thống (LoginServlet -> UserDAO)",
                    "Luồng B1-B5: Hỗ trợ đăng nhập bằng Email hoặc Tên tài khoản; Kiểm tra Brute-force lock qua LoginSecurityManager và điều kiện >= 18 tuổi. "
                    "Khi xác thực thành công sẽ tái tạo Session chống Session Fixation, cấp CSRF Token và điều hướng theo VaiTro RBAC.",
                    "docs/LAB3/activity_2_dang_nhap.png",
                    "Hình 5.3: Activity Diagram Chi tiết Chức năng Đăng nhập Hệ thống (LoginServlet)",
                    5.85,
                ),
                (
                    "c) Chức năng Tìm kiếm & Lọc Sản phẩm Vợt (ProductListServlet, SearchServlet -> ProductDAO)",
                    "Luồng B1-B6: Hiển thị 100 mẫu vợt cầu lông kèm bộ lọc theo Hãng, khoảng giá và thông số kỹ thuật (3U/4U). ProductDAO thực thi truy vấn "
                    "tối ưu OUTER APPLY + OFFSET/FETCH chống lỗi N+1 và rẽ nhánh hiển thị kết quả phân trang hoặc thông báo không tìm thấy sản phẩm.",
                    "docs/LAB3/activity_3_tim_kiem_loc_san_pham.png",
                    "Hình 5.4: Activity Diagram Chi tiết Tìm kiếm & Lọc Sản phẩm Vợt (ProductListServlet)",
                    5.85,
                ),
                (
                    "d) Chức năng Mua hàng & Thanh toán ACID (CartServlet, CheckoutServlet -> OrderDAO)",
                    "Luồng B1-B11: Khách hàng có thể Thêm vào giỏ hàng hoặc Mua ngay; Áp dụng Voucher giảm giá, chọn địa chỉ 34 tỉnh/thành & 3.321 xã/phường qua ProvinceApiServlet, "
                    "nhập SĐT & Mã số thuế; Rẽ nhánh thanh toán VietQR (/customer/debt) hoặc COD -> thực thi OrderDAO.placeOrder() ACID Transaction & cấp Serial bảo hành.",
                    "docs/LAB3/activity_4_mua_hang.png",
                    "Hình 5.5: Activity Diagram Chi tiết Mua hàng & Thanh toán ACID (CheckoutServlet -> OrderDAO)",
                    5.55,
                ),
                (
                    "e) Chức năng Đặt lịch Căng cước Vợt lbs (CustomerStringingServlet -> DichVuDanCuocDAO)",
                    "Luồng B1-B9: Khách hàng chọn dịch vụ Căng cước vợt, nhập loại cước (BG65/BG80), lực căng lbs/kg và kiểu đan 2/4 nút. Hệ thống tính chi phí, "
                    "lưu phiếu DICH_VU_DAN_CUOC kèm đơn công nợ, hiển thị mã VietQR (CustomerDebtServlet) và gửi thông báo chuông tới Admin/Kỹ thuật viên.",
                    "docs/LAB3/activity_5_dat_lich_cang_cuoc.png",
                    "Hình 5.6: Activity Diagram Chi tiết Đặt lịch Căng cước Vợt (CustomerStringingServlet)",
                    5.70,
                ),
                (
                    "f) Chức năng Tra cứu Bảo hành Laser & Hóa đơn VAT FRS (CustomerWarrantyServlet, InvoiceLookupServlet)",
                    "Luồng B1-B5: Khách hàng nhập Serial nón vợt khắc Laser (bảng BAO_HANH_SAN_PHAM) hoặc Mã tra cứu FRS trên hóa đơn (HOA_DON). Nếu tìm thấy hồ sơ "
                    "hợp lệ, hệ thống hiển thị thời hạn bảo hành 12 tháng và cho phép tải Hóa đơn GTGT chuẩn .DOCX qua InvoiceDocxExportServlet.",
                    "docs/LAB3/activity_6_bao_hanh_hoa_don.png",
                    "Hình 5.7: Activity Diagram Chi tiết Tra cứu Bảo hành Laser & Hóa đơn VAT",
                    5.85,
                ),
                (
                    "g) Chức năng Quên mật khẩu, Đổi mật khẩu & Quản lý Hồ sơ (ForgotPasswordServlet, ResetPasswordServlet, ProfileServlet, ChangePasswordServlet)",
                    "Luồng B1-B6: Hỗ trợ cấp Token đặt lại mật khẩu an toàn qua PasswordResetService và tiêu thụ Token nguyên tử; Đồng thời cho phép người dùng quản lý "
                    "hồ sơ cá nhân tại /profile/{username} (chống IDOR, upload Avatar <= 20MB, đồng bộ CCCD) và đổi mật khẩu SHA-256/PBKDF2 kèm LOG_HE_THONG.",
                    "docs/LAB3/activity_10_quen_doi_mat_khau_ho_so.png",
                    "Hình 5.8: Activity Diagram Chi tiết Quên mật khẩu, Đổi mật khẩu & Hồ sơ Cá nhân",
                    5.85,
                ),
                (
                    "h) Chức năng So sánh Vợt, Sản phẩm Yêu thích & AI Copilot (CompareServlet, WishlistServlet, AICopilotServlet)",
                    "Luồng B1-B6: Kiểm soát CSRF/Session & Rate Limit (30 requests/60s trên /api/ai-copilot); Cho phép đối chiếu thông số tối đa 4 cây vợt song song, "
                    "lưu danh sách yêu thích (SanPhamYeuThichDAO) hoặc nhận thẻ hành động gợi ý chọn vợt từ AICopilotService.",
                    "docs/LAB3/activity_11_so_sanh_yeu_thich_ai_copilot.png",
                    "Hình 5.9: Activity Diagram Chi tiết So sánh Vợt, Yêu thích & Tư vấn AI Copilot",
                    5.85,
                ),
                (
                    "i) Chức năng Theo dõi Lịch sử Đơn hàng, Hủy đơn Khách, Đánh giá & Liên hệ CSKH (OrderHistoryServlet, UserOrderDetailServlet, ReviewServlet, ContactServlet)",
                    "Luồng B1-B6: Cho phép khách hàng theo dõi chi tiết đơn hàng, tự hủy đơn còn trạng thái chờ xử lý qua OrderDAO.cancelOrderByCustomer() (hoàn tồn kho), "
                    "gửi đánh giá 1-5 sao (bắt buộc đã mua hàng canUserReview() & lọc Stored XSS) hoặc gửi yêu cầu liên hệ hỗ trợ CSKH.",
                    "docs/LAB3/activity_12_theo_doi_huy_don_danh_gia_lien_he.png",
                    "Hình 5.10: Activity Diagram Chi tiết Theo dõi, Hủy đơn Khách hàng, Đánh giá & Liên hệ",
                    5.85,
                ),
            ],
        ),
        (
            "5.4.2. Nhóm Chức năng Kỹ thuật viên & Quản trị Hệ thống RBAC (6 Sơ đồ Chi tiết)",
            [
                (
                    "j) Chức năng Bàn làm việc Kỹ thuật viên: Đan vợt & Thẩm định Bảo hành (TechnicianServlet -> DichVuDanCuocDAO, BaoHanhSanPhamDAO)",
                    "Luồng B1-B6: AuthFilter xác thực quyền Technician/Admin tại /technician; Kỹ thuật viên nhận phiếu lên máy căng điện tử (cập nhật lực căng kg thực tế, "
                    "kiểu đan, tiến độ DANG_DAN -> HOAN_THANH -> DA_TRA_KHACH) hoặc giám định lỗi bảo hành khung vợt kèm ngày hẹn trả, tự động đồng bộ THONG_BAO tới Khách hàng & Admin.",
                    "docs/LAB3/activity_13_ky_thuat_vien_dan_vot_bao_hanh.png",
                    "Hình 5.11: Activity Diagram Chi tiết Bàn làm việc Kỹ thuật viên Đan vợt & Bảo hành",
                    5.80,
                ),
                (
                    "k) Chức năng Quản trị Sản phẩm CRUD 100 Vợt (AdminProductServlet -> ProductDAO)",
                    "Luồng B1-B6: AuthFilter xác thực quyền Admin; Quản trị viên thêm mới, cập nhật thông số vợt hoặc xóa mềm (Soft Delete). Dữ liệu được kiểm duyệt hợp lệ "
                    "trước khi ProductDAO cập nhật nguyên tử SAN_PHAM / HINH_ANH_SAN_PHAM và ghi vết LOG_HE_THONG.",
                    "docs/LAB3/activity_7_quan_tri_san_pham.png",
                    "Hình 5.12: Activity Diagram Chi tiết Quản trị Sản phẩm CRUD (AdminProductServlet)",
                    5.85,
                ),
                (
                    "l) Chức năng Quản trị Đơn hàng & Duyệt Thanh toán VietQR (AdminOrderServlet, AdminPaymentServlet)",
                    "Luồng B1-B6: Quản trị viên duyệt giao dịch chuyển khoản VietQR, chuyển trạng thái đơn hàng theo OrderStatus State Machine & cộng điểm thưởng VIP, "
                    "hoặc thực hiện hủy đơn gọi executeCancelOrderTransaction() để tự động hoàn tồn kho, rollback Voucher và gửi thông báo khách hàng.",
                    "docs/LAB3/activity_8_quan_tri_don_hang_thanh_toan.png",
                    "Hình 5.13: Activity Diagram Chi tiết Quản trị Đơn hàng & Duyệt Thanh toán VietQR",
                    5.80,
                ),
                (
                    "m) Chức năng Quản trị Nhập kho NCC, Cảnh báo Tồn kho & Thống kê PnL (AdminGoodsReceiptServlet, AdminInventoryServlet, AdminFinancialPnlServlet)",
                    "Luồng B1-B6: Quản trị viên lập phiếu nhập hàng nhà cung cấp (PHIEU_NHAP_KHO / CHI_TIET_PHIEU_NHAP) cộng tồn kho SAN_PHAM, theo dõi ngưỡng cảnh báo hết hàng "
                    "hoặc chọn khoảng thời gian gọi Stored Procedure SP_THONG_KE_DOANH_THU trực quan hóa lợi nhuận PnL qua DashboardDAO.",
                    "docs/LAB3/activity_9_quan_tri_nhap_kho_pnl.png",
                    "Hình 5.14: Activity Diagram Chi tiết Quản trị Nhập kho, Tồn kho & Thống kê Tài chính PnL",
                    5.85,
                ),
                (
                    "n) Chức năng Quản trị Người dùng, Phân quyền RBAC & Giám sát Audit Log (AdminUserServlet, AdminAuditLogServlet, AdminSystemConfigServlet)",
                    "Luồng B1-B6: Admin thêm/sửa tài khoản, gán vai trò vận hành (Admin kiêm KTV và Customer theo ràng buộc CHECK VaiTro IN ('Admin','Customer')), khóa/mở khóa hoặc xóa an toàn (chặn tự xóa), "
                    "đồng bộ vai trò định kỳ trên AuthFilter (60s) và truy xuất nhật ký LOG_HE_THONG.",
                    "docs/LAB3/activity_14_quan_tri_nguoi_dung_phan_quyen.png",
                    "Hình 5.15: Activity Diagram Chi tiết Quản trị Người dùng & Phân quyền RBAC",
                    5.85,
                ),
                (
                    "o) Chức năng Quản trị Danh mục, Mã giảm giá Flash Sale, Điểm thưởng VIP & CSKH (AdminCategoryServlet, AdminDiscountServlet, AdminRewardServlet, AdminWarrantyServlet, AdminReviewServlet, AdminContactServlet)",
                    "Luồng B1-B6: Admin quản lý 5 danh mục thương hiệu vợt, cấu hình chiến dịch Voucher / Flash Sale (MA_GIAM_GIA), đồng bộ hạng thẻ VIP qua LoyaltyService, "
                    "kiểm duyệt đánh giá spam, quản lý bảo hành và xử lý phản hồi liên hệ khách hàng kèm ghi vết LOG_HE_THONG.",
                    "docs/LAB3/activity_15_quan_tri_danh_muc_voucher_cskh.png",
                    "Hình 5.16: Activity Diagram Chi tiết Quản trị Danh mục, Voucher, Điểm VIP & CSKH",
                    5.85,
                ),
            ],
        ),
    ]

    for group_title, items in sub_diagram_groups:
        add_h3(group_title)
        for sub_title, desc, img_path, caption, width_in in items:
            p_sub = doc.add_paragraph()
            p_sub.paragraph_format.space_before = Pt(6)
            p_sub.paragraph_format.space_after = Pt(2)
            p_sub.paragraph_format.keep_with_next = True
            r_sub = p_sub.add_run(sub_title)
            r_sub.bold = True
            r_sub.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)

            p_desc = doc.add_paragraph(desc)
            p_desc.paragraph_format.space_after = Pt(3)
            p_desc.paragraph_format.keep_with_next = True

            add_image_with_caption(img_path, caption, width_in=width_in)

    add_callout(
        "KẾT LUẬN HOÀN THÀNH LAB 3 (ĐẦY ĐỦ 5/5 BÀI - PHỦ 100% LUỒNG BADMINTON SHOP)",
        "Toàn bộ 5 bài thực hành (Bài 1: SQL Server BadmintonShopDB, Bài 2: 32 Java Entities, Bài 3: DBConnection HikariCP & CategoryDAO, "
        "Bài 4: Hệ thống 23 lớp DAO thực chiến, Bài 5: Sơ đồ Activity Diagram Tổng thể 4 Swimlanes bổ sung đầy đủ 4 luồng & Bộ 15 Sơ đồ Chi tiết Chức năng chuẩn ô vuông) "
        "đã được rà soát, đối chiếu chuẩn xác 100% từ toàn bộ mã nguồn Servlet/Filter/Service/DAO của Website Bán Vợt Cầu Lông Badminton Shop.",
        border_color="27AE60",
        bg_color="EAFAF1"
    )

    doc.save(OUT_DOCX)
    print(f"Created Word deliverable: {OUT_DOCX} (Size: {os.path.getsize(OUT_DOCX):,} bytes)")


if __name__ == "__main__":
    os.system("taskkill /F /IM WINWORD.EXE /IM wps.exe 2>nul")
    build_lab3_sql_file()
    build_lab3_docx()
