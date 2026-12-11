# -*- coding: utf-8 -*-
"""Update CHƯƠNG II (Mục 1 & Mục 2) of Báo Cáo JAVA1.docx for Website Badminton Shop."""

import copy
import os
import zipfile
from PIL import Image
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.oxml.text.paragraph import CT_P
from docx.shared import Inches, Pt
from docx.text.paragraph import Paragraph

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_REPO_ROOT = os.path.abspath(os.path.join(_SCRIPT_DIR, "..", ".."))
DEFAULT_DOCX = os.path.join(_SCRIPT_DIR, "Báo Cáo JAVA1.docx")

# Column widths summing to 9610 dxa (+ 40 dxa tblInd = 9650 dxa <= 9653 dxa printable width)
# Sized so Thuộc tính, Kiểu dữ liệu (e.g. NVARCHAR(1000)), and Bắt buộc (NOT NULL) stay on 1 line cleanly.
ENTITY_COL_WIDTHS = (2400, 1920, 1260, 1720, 2310)


def make_p_with_num(p_style_val, num_id, ilvl, text_segments, space_before=60, space_after=20,
                    ind_left=1130, hanging=780, keep_next=False, sz=24):
    """Build an OOXML paragraph inheriting the template's exact style & list numbering."""
    p = OxmlElement("w:p")
    pPr = OxmlElement("w:pPr")

    st = OxmlElement("w:pStyle")
    st.set(qn("w:val"), str(p_style_val))
    pPr.append(st)

    if keep_next:
        pPr.append(OxmlElement("w:keepNext"))

    if num_id is not None:
        numPr = OxmlElement("w:numPr")
        il = OxmlElement("w:ilvl")
        il.set(qn("w:val"), str(ilvl))
        ni = OxmlElement("w:numId")
        ni.set(qn("w:val"), str(num_id))
        numPr.append(il)
        numPr.append(ni)
        pPr.append(numPr)

        tabs = OxmlElement("w:tabs")
        tab = OxmlElement("w:tab")
        tab.set(qn("w:val"), "left")
        tab.set(qn("w:pos"), str(ind_left))
        tabs.append(tab)
        pPr.append(tabs)

    sp = OxmlElement("w:spacing")
    sp.set(qn("w:before"), str(space_before))
    sp.set(qn("w:after"), str(space_after))
    sp.set(qn("w:line"), "240")
    sp.set(qn("w:lineRule"), "auto")
    pPr.append(sp)

    if ind_left is not None:
        ind = OxmlElement("w:ind")
        ind.set(qn("w:left"), str(ind_left))
        ind.set(qn("w:right"), "0")
        if hanging:
            ind.set(qn("w:hanging"), str(hanging))
        pPr.append(ind)

    jc = OxmlElement("w:jc")
    jc.set(qn("w:val"), "left")
    pPr.append(jc)

    p.append(pPr)

    for text, bold in text_segments:
        r = OxmlElement("w:r")
        rPr = OxmlElement("w:rPr")
        if bold:
            rPr.append(OxmlElement("w:b"))
        for tag in ("w:sz", "w:szCs"):
            sz_el = OxmlElement(tag)
            sz_el.set(qn("w:val"), str(sz))
            rPr.append(sz_el)
        r.append(rPr)
        t = OxmlElement("w:t")
        if text.startswith(" ") or text.endswith(" "):
            t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        t.text = text
        r.append(t)
        p.append(r)

    return p


def make_caption_p(text, space_before=60, space_after=140):
    p = OxmlElement("w:p")
    pPr = OxmlElement("w:pPr")
    st = OxmlElement("w:pStyle")
    st.set(qn("w:val"), "7")
    pPr.append(st)
    sp = OxmlElement("w:spacing")
    sp.set(qn("w:before"), str(space_before))
    sp.set(qn("w:after"), str(space_after))
    pPr.append(sp)
    jc = OxmlElement("w:jc")
    jc.set(qn("w:val"), "center")
    pPr.append(jc)
    p.append(pPr)

    r = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rPr.append(OxmlElement("w:i"))
    for tag in ("w:sz", "w:szCs"):
        sz_el = OxmlElement(tag)
        sz_el.set(qn("w:val"), "22")
        rPr.append(sz_el)
    r.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    r.append(t)
    p.append(r)
    return p


def insert_before(anchor_el, new_el):
    anchor_el.addprevious(new_el)
    return new_el


def insert_picture_with_caption(doc, anchor_el, img_rel_path, caption_text, max_w=6.2, max_h=4.6):
    img_abs = os.path.join(_REPO_ROOT, img_rel_path)
    if not os.path.isfile(img_abs):
        raise FileNotFoundError(f"Diagram image missing: {img_abs}")

    with Image.open(img_abs) as im:
        w_px, h_px = im.size
    ratio = w_px / float(h_px)
    target_w = min(max_w, max_h * ratio)
    target_h = target_w / ratio

    p_img = doc.add_paragraph()
    p_img_el = p_img._p
    p_img_el.getparent().remove(p_img_el)
    anchor_el.addprevious(p_img_el)

    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(img_abs, width=Inches(target_w), height=Inches(target_h))

    insert_before(anchor_el, make_caption_p(caption_text, space_before=40, space_after=140))


def insert_joined_pictures_with_caption(doc, anchor_el, img_rel_paths, caption_text, target_w=6.45):
    """Stack sliced diagram parts flush with zero vertical gap under one unified caption."""
    for idx, img_rel_path in enumerate(img_rel_paths):
        img_abs = os.path.join(_REPO_ROOT, img_rel_path)
        if not os.path.isfile(img_abs):
            raise FileNotFoundError(f"Diagram image missing: {img_abs}")

        with Image.open(img_abs) as im:
            w_px, h_px = im.size
        target_h = target_w * (h_px / float(w_px))

        p_img = doc.add_paragraph()
        p_img_el = p_img._p
        p_img_el.getparent().remove(p_img_el)
        anchor_el.addprevious(p_img_el)

        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4 if idx == 0 else 0)
        p_img.paragraph_format.space_after = Pt(0)
        p_img.paragraph_format.line_spacing = 1.0
        p_img.paragraph_format.keep_with_next = True
        p_img.add_run().add_picture(img_abs, width=Inches(target_w), height=Inches(target_h))

    insert_before(anchor_el, make_caption_p(caption_text, space_before=45, space_after=120))


def build_entity_table(columns_rows):
    """Build a 5-column entity schema table matching report template styling."""
    tbl = OxmlElement("w:tbl")

    tblPr = OxmlElement("w:tblPr")
    tblStyle = OxmlElement("w:tblStyle")
    tblStyle.set(qn("w:val"), "6")
    tblPr.append(tblStyle)

    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(sum(ENTITY_COL_WIDTHS)))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)

    tblInd = OxmlElement("w:tblInd")
    tblInd.set(qn("w:w"), "40")
    tblInd.set(qn("w:type"), "dxa")
    tblPr.append(tblInd)

    borders = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = OxmlElement(f"w:{side}")
        b.set(qn("w:val"), "single")
        b.set(qn("w:color"), "000000")
        b.set(qn("w:sz"), "8")
        b.set(qn("w:space"), "0")
        borders.append(b)
    tblPr.append(borders)

    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)

    cell_mar = OxmlElement("w:tblCellMar")
    for side, val in (("top", "40"), ("bottom", "40"), ("left", "45"), ("right", "45")):
        m = OxmlElement(f"w:{side}")
        m.set(qn("w:w"), val)
        m.set(qn("w:type"), "dxa")
        cell_mar.append(m)
    tblPr.append(cell_mar)
    tbl.append(tblPr)

    tblGrid = OxmlElement("w:tblGrid")
    for w in ENTITY_COL_WIDTHS:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(w))
        tblGrid.append(gc)
    tbl.append(tblGrid)

    all_rows = [("Thuộc tính", "Kiểu dữ liệu", "Bắt buộc", "Ràng buộc", "Mô tả")] + list(columns_rows)
    total_rows = len(all_rows)
    for r_idx, row_vals in enumerate(all_rows):
        is_hdr = r_idx == 0
        is_pk = (not is_hdr) and ("Khóa chính" in row_vals[3])
        is_last = r_idx == (total_rows - 1)

        tr = OxmlElement("w:tr")
        trPr = OxmlElement("w:trPr")
        trPr.append(OxmlElement("w:cantSplit"))
        if is_hdr:
            trPr.append(OxmlElement("w:tblHeader"))
        tr.append(trPr)

        for c_idx, val in enumerate(row_vals):
            tc = OxmlElement("w:tc")
            tcPr = OxmlElement("w:tcPr")
            tcW = OxmlElement("w:tcW")
            tcW.set(qn("w:w"), str(ENTITY_COL_WIDTHS[c_idx]))
            tcW.set(qn("w:type"), "dxa")
            tcPr.append(tcW)
            if is_hdr:
                shd = OxmlElement("w:shd")
                shd.set(qn("w:val"), "clear")
                shd.set(qn("w:color"), "auto")
                shd.set(qn("w:fill"), "D9D9D9")
                tcPr.append(shd)
            tc.append(tcPr)

            p = OxmlElement("w:p")
            pPr = OxmlElement("w:pPr")
            st = OxmlElement("w:pStyle")
            st.set(qn("w:val"), "14")
            pPr.append(st)
            if is_last:
                pPr.append(OxmlElement("w:keepNext"))
            sp = OxmlElement("w:spacing")
            sp.set(qn("w:before"), "20")
            sp.set(qn("w:after"), "20")
            sp.set(qn("w:line"), "225")
            sp.set(qn("w:lineRule"), "auto")
            pPr.append(sp)
            if c_idx == 2:
                jc = OxmlElement("w:jc")
                jc.set(qn("w:val"), "center")
                pPr.append(jc)
            p.append(pPr)

            r = OxmlElement("w:r")
            rPr = OxmlElement("w:rPr")
            if is_hdr or c_idx == 0:
                rPr.append(OxmlElement("w:b"))
            for sz_tag in ("w:sz", "w:szCs"):
                sz_el = OxmlElement(sz_tag)
                sz_el.set(qn("w:val"), "20")
                rPr.append(sz_el)
            r.append(rPr)
            t = OxmlElement("w:t")
            t.text = val
            r.append(t)
            p.append(r)

            tc.append(p)
            tr.append(tc)

        tbl.append(tr)
    return tbl


# Full 33 physical tables extracted faithfully from Database/database.sql
ENTITIES_SCHEMA = [
    (
        "NGUOI_DUNG",
        "NGUOI_DUNG: Lưu trữ thông tin tài khoản Khách hàng và Quản trị viên (CHECK VaiTro IN ('Admin', 'Customer'); Admin kiêm vận hành phân hệ Kỹ thuật viên /technician qua isTechnicianOrAdmin(), hỗ trợ băm PBKDF2WithHmacSHA256, điểm VIP, xác thực >= 18 tuổi).",
        [
            ("MaNguoiDung", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh duy nhất của người dùng"),
            ("HoTen", "NVARCHAR(100)", "NOT NULL", "", "Họ và tên đầy đủ người dùng"),
            ("Email", "VARCHAR(100)", "NOT NULL", "UNIQUE", "Địa chỉ email đăng nhập duy nhất"),
            ("MatKhau", "VARCHAR(255)", "NOT NULL", "", "Chuỗi mật khẩu đã băm cùng Salt"),
            ("Salt", "VARCHAR(255)", "NOT NULL", "", "Muối ngẫu nhiên tăng cường bảo mật mật khẩu"),
            ("SoDienThoai", "VARCHAR(15)", "NULL", "", "Số điện thoại liên hệ"),
            ("DiaChi", "NVARCHAR(255)", "NULL", "", "Địa chỉ giao hàng / liên hệ mặc định"),
            ("CCCD", "VARCHAR(20)", "NULL", "", "Số Căn cước công dân"),
            ("MaSoThue", "VARCHAR(30)", "NULL", "", "Mã số thuế cá nhân / xuất hóa đơn VAT"),
            ("VaiTro", "NVARCHAR(50)", "NULL", "CHECK IN ('Admin','Customer'), DEFAULT 'Customer'", "Vai trò phân quyền trong hệ thống"),
            ("TrangThai", "NVARCHAR(20)", "NULL", "DEFAULT 'Active'", "Trạng thái tài khoản ('Active' hoặc 'Locked')"),
            ("DiemThuong", "INT", "NULL", "DEFAULT 0", "Số điểm tích lũy thành viên VIP"),
            ("NgayTao", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm đăng ký tài khoản"),
            ("NgaySinh", "DATE", "NULL", "", "Ngày sinh (kiểm tra điều kiện đủ 18 tuổi)"),
            ("Username", "VARCHAR(50)", "NULL", "", "Tên định danh URL trang cá nhân"),
            ("HinhAnh", "NVARCHAR(500)", "NULL", "", "Đường dẫn ảnh đại diện tài khoản"),
        ],
    ),
    (
        "DANH_MUC",
        "DANH_MUC: Lưu trữ các danh mục / thương hiệu vợt cầu lông đối tác chính hãng (Yonex, Victor, Li-Ning, Mizuno, Apacs).",
        [
            ("MaDanhMuc", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh danh mục sản phẩm"),
            ("TenDanhMuc", "NVARCHAR(100)", "NOT NULL", "", "Tên danh mục / thương hiệu vợt"),
            ("MoTa", "NVARCHAR(500)", "NULL", "", "Mô tả ngắn về danh mục sản phẩm"),
        ],
    ),
    (
        "SAN_PHAM",
        "SAN_PHAM: Lưu trữ danh mục 100+ mẫu vợt cầu lông thực chiến kèm giá bán, tồn kho và đầy đủ thông số kỹ thuật chuyên sâu.",
        [
            ("MaSanPham", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh sản phẩm vợt cầu lông"),
            ("MaDanhMuc", "INT", "NOT NULL", "Khóa ngoại (DANH_MUC)", "Mã danh mục chứa sản phẩm"),
            ("TenSanPham", "NVARCHAR(200)", "NOT NULL", "", "Tên đầy đủ của mẫu vợt"),
            ("MoTa", "NVARCHAR(MAX)", "NULL", "", "Mô tả chi tiết tính năng và công nghệ vợt"),
            ("Gia", "DECIMAL(18,2)", "NOT NULL", "", "Đơn giá bán niêm yết (VNĐ)"),
            ("SoLuongTon", "INT", "NOT NULL", "DEFAULT 0", "Số lượng tồn kho hiện có"),
            ("ThuongHieu", "NVARCHAR(100)", "NULL", "", "Hãng sản xuất (Yonex, Victor, Li-Ning...)"),
            ("LoaiVot", "NVARCHAR(50)", "NULL", "", "Phân loại lối chơi (Tấn công, Toàn diện, Phản tạt)"),
            ("DoCung", "NVARCHAR(50)", "NULL", "", "Độ cứng thân vợt (Dẻo, Trung bình, Cứng, Siêu cứng)"),
            ("ChatLieu", "NVARCHAR(100)", "NULL", "", "Chất liệu khung & thân vợt (High Modulus Carbon...)"),
            ("TrongLuong", "NVARCHAR(50)", "NULL", "", "Trọng lượng & chu vi cán vợt (3U/G5, 4U/G5...)"),
            ("TrangThai", "NVARCHAR(20)", "NULL", "DEFAULT 'Active'", "Trạng thái kinh doanh ('Active' hoặc Soft Delete 'Hidden')"),
            ("DacTinhThucChien", "NVARCHAR(MAX)", "NULL", "", "Chuỗi JSON/mô tả thông số điểm cân bằng, sức căng"),
            ("NgayCapNhat", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm cập nhật dữ liệu gần nhất"),
        ],
    ),
    (
        "HINH_ANH_SAN_PHAM",
        "HINH_ANH_SAN_PHAM: Lưu trữ bộ sưu tập đa hình ảnh cho mỗi sản phẩm vợt và đánh dấu ảnh đại diện chính.",
        [
            ("MaHinhAnh", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh hình ảnh"),
            ("MaSanPham", "INT", "NOT NULL", "Khóa ngoại (SAN_PHAM), ON DELETE CASCADE", "Mã sản phẩm sở hữu ảnh"),
            ("DuongDanAnh", "NVARCHAR(500)", "NOT NULL", "", "Đường dẫn tệp ảnh trên máy chủ"),
            ("LaAnhChinh", "BIT", "NULL", "DEFAULT 0", "Cờ đánh dấu ảnh bìa chính (1: Ảnh chính, 0: Ảnh phụ)"),
        ],
    ),
    (
        "MA_GIAM_GIA",
        "MA_GIAM_GIA: Lưu trữ cấu hình mã giảm giá (Voucher) theo tiền mặt hoặc phần trăm, hỗ trợ chiến dịch Flash Sale có khung giờ.",
        [
            ("MaGiamGia", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh chương trình giảm giá"),
            ("MaCode", "VARCHAR(50)", "NOT NULL", "UNIQUE", "Mã nhập giảm giá dành cho khách hàng"),
            ("GiaTriGiam", "DECIMAL(18,2)", "NOT NULL", "", "Mức giảm giá (số tiền VNĐ hoặc tỷ lệ %)"),
            ("LoaiGiamGia", "INT", "NULL", "DEFAULT 0", "Loại giảm giá (0: VNĐ cố định, 1: Phần trăm %)"),
            ("NgayHetHan", "DATETIME", "NOT NULL", "", "Thời điểm hết hiệu lực sử dụng mã"),
            ("SoLuongDung", "INT", "NOT NULL", "DEFAULT 0", "Số lượt sử dụng còn lại của mã"),
            ("IsFlashSale", "BIT", "NULL", "DEFAULT 0", "Cờ phân biệt mã Flash Sale (1) và mã thường (0)"),
            ("NgayBatDau", "DATETIME", "NULL", "", "Thời điểm bắt đầu áp dụng Flash Sale"),
            ("DonToiThieu", "DECIMAL(18,2)", "NULL", "DEFAULT 0", "Giá trị đơn hàng tối thiểu được áp dụng"),
        ],
    ),
    (
        "GIO_HANG",
        "GIO_HANG: Lưu trữ giỏ hàng cá nhân theo mô hình 1-1 với tài khoản người dùng đã đăng ký.",
        [
            ("MaGioHang", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh giỏ hàng"),
            ("MaNguoiDung", "INT", "NOT NULL", "Khóa ngoại (NGUOI_DUNG), UNIQUE, CASCADE", "Mã chủ sở hữu giỏ hàng (1-1)"),
            ("NgayTao", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm khởi tạo giỏ hàng"),
        ],
    ),
    (
        "CHI_TIET_GIO_HANG",
        "CHI_TIET_GIO_HANG: Lưu trữ từng dòng sản phẩm và số lượng đặt tạm bên trong giỏ hàng của khách hàng.",
        [
            ("MaChiTietGioHang", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh dòng chi tiết giỏ"),
            ("MaGioHang", "INT", "NOT NULL", "Khóa ngoại (GIO_HANG), ON DELETE CASCADE", "Mã giỏ hàng cha"),
            ("MaSanPham", "INT", "NOT NULL", "Khóa ngoại (SAN_PHAM)", "Mã sản phẩm nằm trong giỏ"),
            ("SoLuong", "INT", "NOT NULL", "DEFAULT 1", "Số lượng sản phẩm khách chọn mua"),
        ],
    ),
    (
        "DON_HANG",
        "DON_HANG: Lưu trữ đơn đặt hàng thương mại điện tử với State Machine trạng thái xử lý và phương thức thanh toán COD/VietQR.",
        [
            ("MaDonHang", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh đơn hàng"),
            ("MaNguoiDung", "INT", "NOT NULL", "Khóa ngoại (NGUOI_DUNG)", "Mã khách hàng đặt đơn"),
            ("MaGiamGia", "INT", "NULL", "Khóa ngoại (MA_GIAM_GIA)", "Mã voucher đã áp dụng (nếu có)"),
            ("TongTien", "DECIMAL(18,2)", "NOT NULL", "", "Tổng tiền thanh toán cuối cùng của đơn"),
            ("TrangThaiDonHang", "NVARCHAR(50)", "NULL", "DEFAULT N'Chờ xác nhận'", "Trạng thái: Chờ xác nhận / Đang xử lý / Đang giao hàng / Hoàn thành / Đã hủy"),
            ("DiaChiGiaoHang", "NVARCHAR(255)", "NOT NULL", "", "Địa chỉ giao nhận hàng cụ thể"),
            ("SoDienThoaiNhan", "VARCHAR(15)", "NOT NULL", "", "Số điện thoại người nhận hàng"),
            ("GhiChu", "NVARCHAR(500)", "NULL", "", "Ghi chú của khách hàng (mức căng dây tặng kèm...)"),
            ("LyDoHuy", "NVARCHAR(500)", "NULL", "", "Lý do hủy đơn từ khách hàng hoặc Quản trị viên"),
            ("PhuongThucThanhToan", "NVARCHAR(50)", "NULL", "DEFAULT 'COD'", "Phương thức thanh toán ('COD', 'Chuyển khoản QR')"),
            ("TrangThaiThanhToan", "NVARCHAR(50)", "NULL", "DEFAULT N'Chưa thanh toán'", "Trạng thái thanh toán / đối soát giao dịch"),
            ("NgayDat", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm tạo đơn hàng"),
        ],
    ),
    (
        "CHI_TIET_DON_HANG",
        "CHI_TIET_DON_HANG: Lưu trữ từng sản phẩm trong đơn hàng sử dụng kỹ thuật Snapshot Giá (GiaBan) nhằm bảo toàn báo cáo doanh thu lịch sử.",
        [
            ("MaChiTietDonHang", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh chi tiết đơn hàng"),
            ("MaDonHang", "INT", "NOT NULL", "Khóa ngoại (DON_HANG), ON DELETE CASCADE", "Mã đơn hàng chứa sản phẩm"),
            ("MaSanPham", "INT", "NOT NULL", "Khóa ngoại (SAN_PHAM)", "Mã sản phẩm được mua"),
            ("SoLuong", "INT", "NOT NULL", "", "Số lượng mua thực tế"),
            ("GiaBan", "DECIMAL(18,2)", "NOT NULL", "", "Giá bán lưu vết cố định tại thời điểm đặt hàng"),
        ],
    ),
    (
        "THANH_TOAN",
        "THANH_TOAN: Lưu trữ bản ghi giao dịch thanh toán gắn 1-1 với mỗi đơn hàng phục vụ đối soát VietQR NAPAS 24/7.",
        [
            ("MaThanhToan", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh giao dịch thanh toán"),
            ("MaDonHang", "INT", "NOT NULL", "Khóa ngoại (DON_HANG), UNIQUE, CASCADE", "Mã đơn hàng được thanh toán (1-1)"),
            ("MaGiaoDich", "VARCHAR(100)", "NULL", "", "Mã tham chiếu giao dịch chuyển khoản ngân hàng"),
            ("PhuongThucThanhToan", "NVARCHAR(50)", "NOT NULL", "", "Hình thức thanh toán thực hiện"),
            ("TrangThai", "NVARCHAR(50)", "NULL", "DEFAULT N'Chưa thanh toán'", "Trạng thái xác nhận thanh toán"),
            ("ThoiGianThanhToan", "DATETIME", "NULL", "", "Thời điểm hoàn tất xác nhận tiền về"),
        ],
    ),
    (
        "DANH_GIA",
        "DANH_GIA: Lưu trữ nhận xét và xếp hạng 1–5 sao từ những khách hàng đã mua hàng thực tế.",
        [
            ("MaDanhGia", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh bài đánh giá"),
            ("MaNguoiDung", "INT", "NOT NULL", "Khóa ngoại (NGUOI_DUNG)", "Mã khách hàng gửi đánh giá"),
            ("MaSanPham", "INT", "NOT NULL", "Khóa ngoại (SAN_PHAM)", "Mã sản phẩm được đánh giá"),
            ("SoDiemDanhGia", "INT", "NULL", "CHECK (1 <= SoDiemDanhGia <= 5)", "Số sao xếp hạng từ 1 đến 5"),
            ("BinhLuan", "NVARCHAR(MAX)", "NULL", "", "Nội dung bình luận đã lọc XSS"),
            ("NgayGuiDanhGia", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm gửi nhận xét"),
        ],
    ),
    (
        "BANNER",
        "BANNER: Quản lý các ảnh quảng cáo trang chủ (Hero Carousel, chiến dịch Flash Sale) trong phân hệ CMS.",
        [
            ("MaBanner", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh banner"),
            ("TieuDe", "NVARCHAR(200)", "NULL", "", "Tiêu đề hiển thị trên banner"),
            ("DuongDanAnh", "VARCHAR(500)", "NOT NULL", "", "Đường dẫn hình ảnh banner"),
            ("LienKet", "VARCHAR(500)", "NULL", "", "Đường dẫn đích khi người dùng nhấp vào"),
            ("ThuTu", "INT", "NULL", "DEFAULT 0", "Thứ tự ưu tiên hiển thị slide"),
            ("TrangThai", "BIT", "NULL", "DEFAULT 1", "Trạng thái hiển thị (1: Hiển thị, 0: Ẩn)"),
            ("NgayTao", "DATETIME", "NULL", "DEFAULT GETDATE()", "Ngày tạo banner"),
        ],
    ),
    (
        "LIEN_HE",
        "LIEN_HE: Lưu trữ yêu cầu hỗ trợ khách hàng và nội dung phản hồi hai chiều từ Quản trị viên.",
        [
            ("MaLienHe", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh phiếu liên hệ"),
            ("HoTen", "NVARCHAR(100)", "NOT NULL", "", "Họ tên người gửi liên hệ"),
            ("SoDienThoai", "VARCHAR(15)", "NULL", "", "Số điện thoại liên lạc"),
            ("Email", "VARCHAR(100)", "NOT NULL", "", "Email người gửi phản hồi"),
            ("ChuDeCanHoTro", "NVARCHAR(200)", "NULL", "", "Chủ đề cần tư vấn / khiếu nại"),
            ("NoiDungChiTiet", "NVARCHAR(MAX)", "NULL", "", "Nội dung chi tiết yêu cầu của khách"),
            ("TrangThai", "BIT", "NULL", "DEFAULT 0", "Trạng thái xử lý (0: Chờ xử lý, 1: Đã xử lý)"),
            ("NgayTao", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm khách gửi yêu cầu"),
            ("PhanHoiAdmin", "NVARCHAR(MAX)", "NULL", "", "Nội dung giải đáp từ Quản trị viên"),
            ("NgayPhanHoi", "DATETIME", "NULL", "", "Thời điểm Quản trị viên gửi phản hồi"),
        ],
    ),
    (
        "TIN_TUC",
        "TIN_TUC: Lưu trữ bài viết tin tức cầu lông, hướng dẫn chọn vợt và kinh nghiệm đan cước.",
        [
            ("MaTinTuc", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh bài viết tin tức"),
            ("TieuDe", "NVARCHAR(300)", "NOT NULL", "", "Tiêu đề bài viết"),
            ("NoiDung", "NVARCHAR(MAX)", "NOT NULL", "", "Nội dung bài viết chi tiết"),
            ("HinhAnh", "VARCHAR(500)", "NULL", "", "Ảnh đại diện bài viết"),
            ("TacGia", "INT", "NULL", "Khóa ngoại (NGUOI_DUNG)", "Mã tác giả biên soạn bài"),
            ("LuotXem", "INT", "NULL", "DEFAULT 0", "Số lượt đọc tích lũy"),
            ("TrangThai", "BIT", "NULL", "DEFAULT 1", "Trạng thái xuất bản (1: Công khai, 0: Ẩn)"),
            ("NgayDang", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm đăng tải bài viết"),
        ],
    ),
    (
        "SAN_PHAM_YEU_THICH",
        "SAN_PHAM_YEU_THICH: Lưu trữ danh sách sản phẩm yêu thích (Wishlist) của từng khách hàng, chống lưu trùng lặp.",
        [
            ("MaYeuThich", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh mục yêu thích"),
            ("MaNguoiDung", "INT", "NOT NULL", "Khóa ngoại (NGUOI_DUNG), CASCADE", "Mã khách hàng"),
            ("MaSanPham", "INT", "NOT NULL", "Khóa ngoại (SAN_PHAM)", "Mã vợt được yêu thích"),
            ("NgayThem", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm lưu vào danh sách (UNIQUE cặp User-Product)"),
        ],
    ),
    (
        "LOG_HE_THONG",
        "LOG_HE_THONG: Ghi nhận nhật ký kiểm toán hành vi (Audit Log) phục vụ truy vết bảo mật toàn hệ thống.",
        [
            ("MaLog", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh bản ghi nhật ký"),
            ("MaNguoiDung", "INT", "NULL", "Khóa ngoại (NGUOI_DUNG)", "Mã tài khoản thực hiện thao tác"),
            ("HanhDong", "NVARCHAR(MAX)", "NOT NULL", "", "Mô tả chi tiết hành động đã thực hiện"),
            ("BangTacDong", "VARCHAR(100)", "NULL", "", "Tên bảng dữ liệu chịu tác động"),
            ("ThoiGian", "DATETIME", "NULL", "DEFAULT GETDATE()", "Mốc thời gian ghi nhận sự kiện"),
        ],
    ),
    (
        "THONG_BAO",
        "THONG_BAO: Lưu trữ thông báo chuông thời gian thực gửi tới khách hàng và quản trị viên (đơn hàng, thanh toán, đan vợt, hệ thống).",
        [
            ("MaThongBao", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh thông báo"),
            ("MaNguoiDung", "INT", "NOT NULL", "Khóa ngoại (NGUOI_DUNG), CASCADE", "Mã người dùng nhận thông báo"),
            ("TieuDe", "NVARCHAR(200)", "NOT NULL", "", "Tiêu đề tóm tắt thông báo"),
            ("NoiDung", "NVARCHAR(MAX)", "NOT NULL", "", "Nội dung chi tiết thông báo"),
            ("LoaiThongBao", "NVARCHAR(50)", "NULL", "DEFAULT 'ORDER'", "Phân loại: ORDER, PAYMENT, PROMOTION, SYSTEM"),
            ("LienKet", "VARCHAR(500)", "NULL", "", "Đường dẫn chuyển tới trang chi tiết"),
            ("DaDoc", "BIT", "NULL", "DEFAULT 0", "Trạng thái đã xem (0: Chưa đọc, 1: Đã đọc)"),
            ("NgayTao", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm phát sinh thông báo"),
        ],
    ),
    (
        "PASSWORD_RESET_TOKEN",
        "PASSWORD_RESET_TOKEN: Lưu trữ Token đặt lại mật khẩu sử dụng một lần (tiêu thụ nguyên tử kèm thời hạn hết hạn).",
        [
            ("MaToken", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh bản ghi token"),
            ("MaNguoiDung", "INT", "NOT NULL", "Khóa ngoại (NGUOI_DUNG), CASCADE", "Mã tài khoản yêu cầu khôi phục mật khẩu"),
            ("TokenHash", "VARCHAR(255)", "NOT NULL", "", "Mã băm SHA-256 của Token gửi qua email"),
            ("ExpiresAt", "DATETIME", "NOT NULL", "", "Thời điểm hết hạn Token"),
            ("UsedAt", "DATETIME", "NULL", "", "Thời điểm Token đã được sử dụng (NULL nếu chưa dùng)"),
            ("CreatedAt", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm tạo yêu cầu đặt lại mật khẩu"),
        ],
    ),
    (
        "HOA_DON",
        "HOA_DON: Lưu trữ hóa đơn điện tử GTGT (FRS) kèm dữ liệu Snapshot người bán & người mua phục vụ tra cứu và xuất tệp .DOCX.",
        [
            ("MaHoaDon", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh hóa đơn điện tử"),
            ("MaDonHang", "INT", "NOT NULL", "Khóa ngoại (DON_HANG), UNIQUE", "Mã đơn hàng tương ứng (1-1)"),
            ("SoHoaDon", "VARCHAR(50)", "NOT NULL", "UNIQUE", "Số hóa đơn phát hành duy nhất"),
            ("MauSo", "VARCHAR(20)", "NOT NULL", "DEFAULT '01GTKT0/001'", "Mẫu số hóa đơn GTGT"),
            ("KyHieu", "VARCHAR(20)", "NOT NULL", "DEFAULT 'SM/26E'", "Ký hiệu phát hành hóa đơn"),
            ("MaTraCuu", "VARCHAR(50)", "NOT NULL", "UNIQUE", "Mã tra cứu hóa đơn công khai"),
            ("MaNguoiDung", "INT", "NOT NULL", "Khóa ngoại (NGUOI_DUNG)", "Mã khách hàng đứng tên hóa đơn"),
            ("TenNguoiBan", "NVARCHAR(200)", "NOT NULL", "", "Tên đơn vị bán hàng tại thời điểm xuất"),
            ("MaSoThueNguoiBan", "VARCHAR(50)", "NOT NULL", "", "Mã số thuế cửa hàng Badminton Shop"),
            ("DiaChiNguoiBan", "NVARCHAR(255)", "NOT NULL", "", "Địa chỉ trụ sở bên bán"),
            ("SoDienThoaiNguoiBan", "VARCHAR(20)", "NOT NULL", "", "Số điện thoại bên bán"),
            ("EmailNguoiBan", "VARCHAR(100)", "NOT NULL", "", "Email bên bán"),
            ("TenKhachHang", "NVARCHAR(100)", "NOT NULL", "", "Tên người mua hàng / doanh nghiệp"),
            ("MaKhachHang", "VARCHAR(20)", "NOT NULL", "", "Mã định danh khách hàng trên hóa đơn"),
            ("SoDienThoaiKhachHang", "VARCHAR(20)", "NOT NULL", "", "Số điện thoại khách hàng"),
            ("EmailKhachHang", "VARCHAR(100)", "NULL", "", "Email nhận hóa đơn điện tử"),
            ("DiaChiKhachHang", "NVARCHAR(255)", "NULL", "", "Địa chỉ người mua hàng"),
            ("MaSoThueKhachHang", "VARCHAR(50)", "NULL", "", "Mã số thuế người mua (nếu có)"),
            ("CCCD", "VARCHAR(20)", "NULL", "", "Số CCCD người mua đối chiếu thuế"),
            ("PhuongThucThanhToan", "NVARCHAR(50)", "NOT NULL", "", "Hình thức thanh toán ghi trên hóa đơn"),
            ("TongTienHang", "DECIMAL(18,2)", "NOT NULL", "", "Tổng tiền hàng trước chiết khấu"),
            ("TienGiam", "DECIMAL(18,2)", "NOT NULL", "DEFAULT 0", "Tổng số tiền được giảm từ Voucher"),
            ("PhiVanChuyen", "DECIMAL(18,2)", "NOT NULL", "DEFAULT 0", "Phí vận chuyển"),
            ("TongThanhToan", "DECIMAL(18,2)", "NOT NULL", "", "Tổng giá trị thanh toán cuối cùng"),
            ("TrangThai", "NVARCHAR(50)", "NULL", "DEFAULT N'Đã phát hành'", "Trạng thái phát hành hóa đơn"),
            ("NgayLap", "DATETIME", "NULL", "DEFAULT GETDATE()", "Ngày giờ lập hóa đơn"),
        ],
    ),
    (
        "HOA_DON_CHI_TIET",
        "HOA_DON_CHI_TIET: Lưu trữ từng mặt hàng trên hóa đơn GTGT với tên và đơn giá Snapshot tại thời điểm xuất.",
        [
            ("MaHoaDonChiTiet", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh dòng chi tiết hóa đơn"),
            ("MaHoaDon", "INT", "NOT NULL", "Khóa ngoại (HOA_DON), ON DELETE CASCADE", "Mã hóa đơn cha"),
            ("MaSanPham", "INT", "NOT NULL", "Khóa ngoại (SAN_PHAM)", "Mã sản phẩm gốc"),
            ("TenSanPhamSnapshot", "NVARCHAR(200)", "NOT NULL", "", "Tên sản phẩm lưu cố định tại thời điểm xuất"),
            ("MaSanPhamSnapshot", "VARCHAR(50)", "NULL", "", "Mã hàng hóa (SKU) lưu cố định"),
            ("SoLuong", "INT", "NOT NULL", "CHECK (SoLuong > 0)", "Số lượng hàng hóa xuất hóa đơn"),
            ("DonGia", "DECIMAL(18,2)", "NOT NULL", "CHECK (DonGia >= 0)", "Đơn giá bán tại thời điểm lập hóa đơn"),
            ("ThanhTien", "DECIMAL(18,2)", "NOT NULL", "CHECK (ThanhTien >= 0)", "Thành tiền của dòng hàng hóa"),
        ],
    ),
    (
        "BAO_HANH_SAN_PHAM",
        "BAO_HANH_SAN_PHAM: Lưu trữ phiếu bảo hành điện tử theo mã Serial khắc Laser nón vợt (12 tháng) kèm kết quả giám định khung vợt.",
        [
            ("MaBaoHanh", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh bản ghi bảo hành"),
            ("SerialVot", "VARCHAR(100)", "NOT NULL", "UNIQUE", "Mã Serial khắc Laser duy nhất trên nón vợt"),
            ("MaDonHang", "INT", "NULL", "Khóa ngoại (DON_HANG)", "Mã đơn hàng kích hoạt bảo hành"),
            ("MaKhachHang", "INT", "NULL", "Khóa ngoại (NGUOI_DUNG)", "Mã khách hàng sở hữu vợt"),
            ("MaSanPham", "INT", "NULL", "Khóa ngoại (SAN_PHAM)", "Mã sản phẩm vợt được bảo hành"),
            ("TenSanPham", "NVARCHAR(200)", "NOT NULL", "", "Tên sản phẩm bảo hành"),
            ("NgayKichHoat", "DATETIME", "NULL", "DEFAULT GETDATE()", "Ngày kích hoạt bảo hành điện tử"),
            ("ThoiHanThang", "INT", "NULL", "DEFAULT 12", "Thời hạn bảo hành mặc định (12 tháng)"),
            ("NgayHetHan", "DATETIME", "NULL", "", "Ngày hết hiệu lực bảo hành"),
            ("TrangThai", "NVARCHAR(50)", "NULL", "DEFAULT 'HIEU_LUC'", "HIEU_LUC / DANG_XU_LY / DUOC_BAO_HANH / TU_CHOI_BAO_HANH / HET_HAN"),
            ("LyDoBaoHanh", "NVARCHAR(500)", "NULL", "", "Mô tả tình trạng sập khung/gãy cọc từ khách"),
            ("KetQuaThamDinh", "NVARCHAR(500)", "NULL", "", "Kết luận giám định kỹ thuật của KTV/Admin"),
            ("MaDinhDanhDH", "NVARCHAR(200)", "NULL", "", "Mã đối chiếu định danh đơn hàng"),
            ("NgayHenTra", "DATETIME", "NULL", "", "Ngày hẹn trả vợt bảo hành cho khách"),
            ("MaPhieuBaoHanh", "VARCHAR(50)", "NULL", "", "Số phiếu tiếp nhận bảo hành"),
        ],
    ),
    (
        "SYSTEM_CONFIG",
        "SYSTEM_CONFIG: Lưu trữ các cặp cấu hình vận hành toàn hệ thống dưới dạng Key-Value (thuế suất, ngân hàng VietQR, ngưỡng tồn kho...).",
        [
            ("ConfigKey", "VARCHAR(100)", "NOT NULL", "Khóa chính", "Khóa tham số cấu hình hệ thống"),
            ("ConfigValue", "NVARCHAR(1000)", "NOT NULL", "", "Giá trị cấu hình tương ứng"),
            ("Description", "NVARCHAR(500)", "NULL", "", "Mô tả ý nghĩa tham số cấu hình"),
            ("LastUpdated", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm thay đổi cấu hình gần nhất"),
            ("UpdatedBy", "NVARCHAR(100)", "NULL", "", "Tên quản trị viên thực hiện cập nhật"),
        ],
    ),
    (
        "DICH_VU_DAN_CUOC",
        "DICH_VU_DAN_CUOC: Lưu trữ phiếu đặt lịch dịch vụ căng cước vợt điện tử (kg/lbs, kiểu đan, tiến độ máy căng và công nợ thanh toán).",
        [
            ("MaPhieuDan", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh phiếu căng cước vợt"),
            ("MaKhachHang", "INT", "NULL", "Khóa ngoại (NGUOI_DUNG)", "Mã tài khoản khách đặt lịch (nếu có)"),
            ("MaSanPham", "INT", "NULL", "Khóa ngoại (SAN_PHAM)", "Mã mẫu vợt cần đan (nếu mua tại shop)"),
            ("TenKhachHang", "NVARCHAR(150)", "NOT NULL", "", "Tên khách hàng gửi vợt căng cước"),
            ("SoDienThoai", "VARCHAR(20)", "NOT NULL", "", "Số điện thoại thông báo nhận vợt"),
            ("TenVot", "NVARCHAR(200)", "NOT NULL", "", "Tên cây vợt thực hiện căng cước"),
            ("LoaiCuoc", "NVARCHAR(100)", "NOT NULL", "", "Mã dây cước sử dụng (BG65, BG80, Exbolt 63...)"),
            ("SoKyCangKg", "DECIMAL(4,1)", "NOT NULL", "", "Mức lực căng theo kilogam (kg)"),
            ("SoKyCangLbs", "DECIMAL(4,1)", "NOT NULL", "", "Mức lực căng quy đổi theo pound (lbs)"),
            ("KieuDan", "NVARCHAR(50)", "NULL", "DEFAULT '4 Nút'", "Kỹ thuật đan cước (2 Nút hoặc 4 Nút)"),
            ("KyThuatVien", "NVARCHAR(100)", "NULL", "", "Tên kỹ thuật viên trực tiếp thao tác máy căng"),
            ("GiaCuoc", "DECIMAL(18,2)", "NULL", "DEFAULT 0", "Chi phí bộ dây cước"),
            ("TienCong", "DECIMAL(18,2)", "NULL", "DEFAULT 0", "Tiền công dịch vụ đan vợt"),
            ("TongChiPhi", "DECIMAL(18,2)", "NULL", "DEFAULT 0", "Tổng số tiền dịch vụ cần thanh toán"),
            ("TrangThai", "NVARCHAR(50)", "NULL", "DEFAULT 'TIEP_NHAN'", "TIEP_NHAN -> DANG_DAN -> HOAN_THANH -> DA_TRA_KHACH"),
            ("DaThanhToan", "BIT", "NULL", "DEFAULT 0", "Trạng thái tất toán công nợ (0: Chưa, 1: Đã trả)"),
            ("PhuongThucThanhToan", "NVARCHAR(50)", "NULL", "", "Phương thức thanh toán (Tiền mặt / VietQR)"),
            ("NgayTiepNhan", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm tiếp nhận vợt"),
            ("NgayHenTra", "DATETIME", "NULL", "", "Thời điểm dự kiến giao trả vợt"),
            ("GhiChu", "NVARCHAR(500)", "NULL", "", "Ghi chú thêm của khách hoặc kỹ thuật viên"),
        ],
    ),
    (
        "CA_LAM_VIEC",
        "CA_LAM_VIEC: Lưu trữ phiên mở/đóng ca thu ngân POS, kiểm kê tiền mặt đầu ca - cuối ca và đối soát chênh lệch doanh thu (lưu giữ cấu trúc bảng trong Database/database.sql sau khi tinh gọn tuyến /admin/shifts).",
        [
            ("MaCa", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh ca làm việc"),
            ("MaNhanVien", "INT", "NOT NULL", "", "Mã tài khoản nhân viên trực ca"),
            ("TenNhanVien", "NVARCHAR(150)", "NOT NULL", "", "Họ tên nhân viên trực ca"),
            ("GioMoCa", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm mở ca làm việc"),
            ("GioDongCa", "DATETIME", "NULL", "", "Thời điểm kết thúc & chốt ca"),
            ("TienMatDauCa", "DECIMAL(18,2)", "NULL", "DEFAULT 0", "Số dư tiền mặt bàn giao đầu ca"),
            ("DoanhThuTienMat", "DECIMAL(18,2)", "NULL", "DEFAULT 0", "Tổng thu tiền mặt trong ca"),
            ("DoanhThuChuyenKhoan", "DECIMAL(18,2)", "NULL", "DEFAULT 0", "Tổng thu chuyển khoản QR trong ca"),
            ("TienMatKiemKeCuoiCa", "DECIMAL(18,2)", "NULL", "DEFAULT 0", "Số tiền mặt thực kiểm cuối ca"),
            ("ChenhLech", "DECIMAL(18,2)", "NULL", "DEFAULT 0", "Số tiền thừa/thiếu khi chốt ca"),
            ("TrangThai", "NVARCHAR(50)", "NULL", "DEFAULT 'DANG_MO'", "Trạng thái ca ('DANG_MO' hoặc đã đóng)"),
            ("GhiChuGiaiTrinh", "NVARCHAR(500)", "NULL", "", "Ghi chú giải trình chênh lệch tiền (nếu có)"),
        ],
    ),
    (
        "NHA_CUNG_CAP",
        "NHA_CUNG_CAP: Lưu trữ danh bạ các nhà phân phối vợt cầu lông, phụ kiện và dây cước chính hãng.",
        [
            ("MaNCC", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh nhà cung cấp"),
            ("MaNhaCungCap", "NVARCHAR(50)", "NULL", "", "Mã quản lý đối tác NCC (ví dụ NCC-YNX)"),
            ("TenNCC", "NVARCHAR(255)", "NOT NULL", "", "Tên doanh nghiệp nhà cung cấp"),
            ("NguoiLienHe", "NVARCHAR(100)", "NULL", "", "Tên người đại diện giao dịch"),
            ("MaSoThue", "VARCHAR(30)", "NULL", "", "Mã số thuế doanh nghiệp nhà cung cấp"),
            ("SoDienThoai", "VARCHAR(20)", "NULL", "", "Số điện thoại liên hệ đặt hàng"),
            ("Email", "VARCHAR(100)", "NULL", "", "Email giao dịch với nhà cung cấp"),
            ("DiaChi", "NVARCHAR(500)", "NULL", "", "Địa chỉ kho / trụ sở NCC"),
            ("HangPhanPhoi", "NVARCHAR(100)", "NULL", "", "Thương hiệu chính phân phối"),
            ("TrangThai", "INT", "NULL", "DEFAULT 1", "Trạng thái hợp tác (1: Đang hợp tác, 0: Ngừng)"),
            ("NgayTao", "DATETIME", "NULL", "DEFAULT GETDATE()", "Ngày thêm nhà cung cấp"),
        ],
    ),
    (
        "PHIEU_NHAP_KHO",
        "PHIEU_NHAP_KHO: Lưu trữ chứng từ nhập hàng hóa phục vụ theo dõi giá vốn (COGS) trong báo cáo PnL của AdminFinancialPnlServlet (tuyến CRUD cũ đã tinh gọn về /admin/inventory).",
        [
            ("MaPhieuNhap", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh phiếu nhập kho"),
            ("MaNCC", "INT", "NOT NULL", "", "Mã nhà cung cấp xuất lô hàng"),
            ("TenNCC", "NVARCHAR(255)", "NULL", "", "Tên nhà cung cấp lưu kèm chứng từ"),
            ("MaNguoiNhap", "INT", "NULL", "", "Mã quản trị viên xác nhận nhập kho"),
            ("NgayNhap", "DATETIME", "NULL", "DEFAULT GETDATE()", "Ngày giờ lập phiếu nhập"),
            ("TongTienNhap", "DECIMAL(18,2)", "NULL", "DEFAULT 0", "Tổng giá trị lô hàng nhập kho"),
            ("TrangThaiThanhToan", "VARCHAR(50)", "NULL", "DEFAULT 'CHUA_THANH_TOAN'", "Trạng thái thanh toán công nợ với NCC"),
            ("GhiChu", "NVARCHAR(500)", "NULL", "", "Ghi chú kiểm nhận hàng hóa"),
        ],
    ),
    (
        "CHI_TIET_PHIEU_NHAP",
        "CHI_TIET_PHIEU_NHAP: Lưu trữ chi tiết từng sản phẩm, đơn giá vốn nhập kho và số lô sản xuất trong phiếu nhập kho.",
        [
            ("MaChiTiet", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh dòng chi tiết nhập kho"),
            ("MaPhieuNhap", "INT", "NOT NULL", "", "Mã phiếu nhập kho cha"),
            ("MaSanPham", "INT", "NOT NULL", "", "Mã sản phẩm được cộng tồn kho"),
            ("TenSanPham", "NVARCHAR(255)", "NULL", "", "Tên sản phẩm lưu tại thời điểm nhập"),
            ("SoLuongNhap", "INT", "NOT NULL", "", "Số lượng hàng nhập thêm"),
            ("DonGiaNhap", "DECIMAL(18,2)", "NOT NULL", "", "Giá vốn nhập trên mỗi đơn vị"),
            ("ThanhTien", "DECIMAL(18,2)", "NOT NULL", "", "Thành tiền nhập của dòng hàng"),
            ("SoLo", "VARCHAR(50)", "NULL", "", "Số lô nhập hàng phục vụ truy xuất"),
            ("NgaySanXuat", "DATE", "NULL", "", "Ngày sản xuất của lô vợt/cước"),
        ],
    ),
    (
        "TIN_NHAN_ADMIN",
        "TIN_NHAN_ADMIN: Lưu trữ luồng trao đổi tin nhắn hỗ trợ hai chiều gắn với từng phiếu liên hệ CSKH.",
        [
            ("MaTinNhan", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh tin nhắn"),
            ("MaLienHe", "INT", "NULL", "Khóa ngoại (LIEN_HE), ON DELETE SET NULL", "Mã phiếu liên hệ liên kết"),
            ("GuiTu", "NVARCHAR(150)", "NOT NULL", "", "Tên hiển thị người gửi (Admin / Khách)"),
            ("EmailGuiTu", "VARCHAR(100)", "NOT NULL", "", "Địa chỉ email người gửi"),
            ("NoiDung", "NVARCHAR(MAX)", "NOT NULL", "", "Nội dung tin nhắn trao đổi"),
            ("TuAdmin", "BIT", "NULL", "DEFAULT 0", "Cờ phân biệt người gửi (1: Admin, 0: Khách)"),
            ("DaDoc", "BIT", "NULL", "DEFAULT 0", "Trạng thái đã đọc tin nhắn"),
            ("NgayGui", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm gửi tin nhắn"),
        ],
    ),
    (
        "ADMIN_REACT_PREFERENCES",
        "ADMIN_REACT_PREFERENCES: Lưu trữ tùy chọn cá nhân hóa giao diện Admin Dashboard (theme sáng/tối, khung biểu đồ, auto-refresh).",
        [
            ("MaPreference", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh bản ghi cấu hình UI"),
            ("MaNguoiDung", "INT", "NOT NULL", "Khóa ngoại (NGUOI_DUNG), CASCADE", "Mã quản trị viên sở hữu tùy chọn"),
            ("ThemeMode", "NVARCHAR(20)", "NULL", "DEFAULT 'dark'", "Chế độ giao diện ('dark' hoặc 'light')"),
            ("SidebarCollapsed", "BIT", "NULL", "DEFAULT 0", "Trạng thái thu gọn thanh điều hướng"),
            ("ActiveTab", "NVARCHAR(50)", "NULL", "DEFAULT 'dashboard'", "Tab mặc định khi mở Admin Dashboard"),
            ("ChartTimeRange", "NVARCHAR(20)", "NULL", "DEFAULT '30days'", "Khoảng thời gian biểu đồ thống kê"),
            ("CompactMode", "BIT", "NULL", "DEFAULT 0", "Chế độ hiển thị gọn bảng dữ liệu"),
            ("AutoRefreshInterval", "INT", "NULL", "DEFAULT 30", "Chu kỳ tự làm mới KPI (giây)"),
            ("NgayCapNhat", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm lưu cấu hình mới nhất"),
        ],
    ),
    (
        "ADMIN_REACT_QUICK_ACTIONS",
        "ADMIN_REACT_QUICK_ACTIONS: Lưu trữ danh sách phím tắt tác vụ nhanh (Quick Actions) do từng Quản trị viên thiết lập trên Admin Dashboard.",
        [
            ("MaAction", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh phím tắt tác vụ"),
            ("MaNguoiDung", "INT", "NOT NULL", "Khóa ngoại (NGUOI_DUNG), CASCADE", "Mã quản trị viên tạo phím tắt"),
            ("TieuDeAction", "NVARCHAR(100)", "NOT NULL", "", "Tên hiển thị của nút thao tác nhanh"),
            ("DuongDan", "VARCHAR(255)", "NOT NULL", "", "Đường dẫn đích chuyển tới chức năng"),
            ("IconClass", "VARCHAR(100)", "NULL", "DEFAULT 'bi-lightning-charge'", "Tên lớp icon hiển thị"),
            ("ThuTuHienThi", "INT", "NULL", "DEFAULT 1", "Thứ tự sắp xếp trên thanh tác vụ"),
            ("KichHoat", "BIT", "NULL", "DEFAULT 1", "Trạng thái bật/tắt phím tắt"),
            ("NgayTao", "DATETIME", "NULL", "DEFAULT GETDATE()", "Ngày khởi tạo phím tắt"),
        ],
    ),
    (
        "ADMIN_REACT_AUDIT_LOG",
        "ADMIN_REACT_AUDIT_LOG: Lưu trữ nhật ký kiểm toán chi tiết theo module trên phân hệ Quản trị viên kèm địa chỉ IP và User-Agent.",
        [
            ("MaAudit", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh dòng nhật ký Admin"),
            ("MaNguoiDung", "INT", "NULL", "Khóa ngoại (NGUOI_DUNG), ON DELETE SET NULL", "Mã tài khoản thực hiện"),
            ("HanhDong", "NVARCHAR(100)", "NOT NULL", "", "Tên thao tác thực thi"),
            ("Module", "NVARCHAR(50)", "NOT NULL", "", "Phân hệ chức năng xảy ra thao tác"),
            ("ChiTiet", "NVARCHAR(MAX)", "NULL", "", "Dữ liệu chi tiết thay đổi"),
            ("IpAddress", "VARCHAR(50)", "NULL", "", "Địa chỉ IP máy trạm thực hiện"),
            ("UserAgent", "VARCHAR(255)", "NULL", "", "Thông tin trình duyệt của người thao tác"),
            ("ThoiGian", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm phát sinh thao tác"),
        ],
    ),
    (
        "ADMIN_REACT_DASHBOARD_WIDGET",
        "ADMIN_REACT_DASHBOARD_WIDGET: Quản lý danh sách các khối Widget thống kê hiển thị trên trang chủ Admin Dashboard.",
        [
            ("MaWidget", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh widget"),
            ("MaWidgetCode", "VARCHAR(50)", "NOT NULL", "UNIQUE", "Mã định danh kỹ thuật duy nhất của widget"),
            ("TenWidget", "NVARCHAR(100)", "NOT NULL", "", "Tên hiển thị khối thống kê"),
            ("ViTriCot", "INT", "NULL", "DEFAULT 1", "Vị trí cột bố cục trên lưới Dashboard"),
            ("ThuTuSapXep", "INT", "NULL", "DEFAULT 1", "Thứ tự hiển thị trong cột"),
            ("TrangThaiHienThi", "BIT", "NULL", "DEFAULT 1", "Cờ ẩn/hiện widget trên giao diện"),
            ("NgayTao", "DATETIME", "NULL", "DEFAULT GETDATE()", "Ngày tạo cấu hình widget"),
        ],
    ),
    (
        "NGUOI_DUNG_PROFILE",
        "NGUOI_DUNG_PROFILE: Lưu trữ hồ sơ mở rộng cộng đồng người chơi cầu lông (/profile/{username}: câu lạc bộ, trình độ, tay thuận, vợt tủ).",
        [
            ("MaProfile", "INT", "NOT NULL", "Khóa chính, IDENTITY", "Mã định danh hồ sơ mở rộng"),
            ("MaNguoiDung", "INT", "NOT NULL", "Khóa ngoại (NGUOI_DUNG), UNIQUE, CASCADE", "Mã tài khoản người dùng liên kết (1-1)"),
            ("Username", "VARCHAR(50)", "NOT NULL", "UNIQUE", "Tên định danh công khai duy nhất"),
            ("HinhAnhDaiDien", "NVARCHAR(500)", "NULL", "", "Đường dẫn ảnh đại diện hồ sơ"),
            ("TieuSuBio", "NVARCHAR(500)", "NULL", "", "Giới thiệu ngắn của người chơi cầu lông"),
            ("CauLacBo", "NVARCHAR(200)", "NULL", "", "Tên câu lạc bộ / sân cầu sinh hoạt"),
            ("TrinhDoChoi", "NVARCHAR(100)", "NULL", "DEFAULT N'Phong trào'", "Cấp độ chơi (Phong trào, Bán chuyên, Chuyên nghiệp)"),
            ("TayThuan", "NVARCHAR(50)", "NULL", "DEFAULT N'Tay phải'", "Tay cầm vợt thuận"),
            ("VotYeuThich", "NVARCHAR(200)", "NULL", "", "Tên cây vợt ưa thích đang sử dụng"),
            ("NgayCapNhat", "DATETIME", "NULL", "DEFAULT GETDATE()", "Thời điểm chỉnh sửa hồ sơ gần nhất"),
        ],
    ),
]


def update_bao_cao_ch2(docx_path=DEFAULT_DOCX):
    if not os.path.isfile(docx_path):
        raise FileNotFoundError(f"Report file not found: {docx_path}")

    doc = Document(docx_path)
    children = list(doc.element.body.iterchildren())

    ch2_idx = None
    ui_idx = None
    for idx, el in enumerate(children):
        if isinstance(el, CT_P):
            txt = Paragraph(el, doc).text.strip()
            if ch2_idx is None and "CHƯƠNG II:" in txt:
                ch2_idx = idx
            elif ch2_idx is not None and "THIẾT KẾ GIAO DIỆN VÀ ĐẶC TẢ" in txt:
                ui_idx = idx
                break

    if ch2_idx is None or ui_idx is None:
        raise ValueError(f"Could not find CHƯƠNG II boundaries (ch2={ch2_idx}, ui={ui_idx})")

    ui_anchor = children[ui_idx]

    # Preserve boundary sectPr right before `3. THIẾT KẾ GIAO DIỆN VÀ ĐẶC TẢ`
    saved_sect_el = None
    for idx in range(ui_idx - 1, ch2_idx, -1):
        el = children[idx]
        if isinstance(el, CT_P) and el.xpath('.//*[local-name()="sectPr"]'):
            saved_sect_el = copy.deepcopy(el)
            for child in list(saved_sect_el):
                if child.tag != qn("w:pPr"):
                    saved_sect_el.remove(child)
            pPr = saved_sect_el.find(qn("w:pPr"))
            for sp in pPr.findall(qn("w:sectPr")):
                for t_el in sp.findall(qn("w:type")):
                    sp.remove(t_el)
            break

    # Remove old WellFitness CHƯƠNG II (Mục 1 & Mục 2) content strictly between CHƯƠNG II H1 and Mục 3 H2
    for el in children[ch2_idx + 1 : ui_idx]:
        el.getparent().remove(el)

    # ------------------------------------------------------------------
    # MỤC 1. PHÂN TÍCH NGHIỆP VỤ (numId=11)
    # ------------------------------------------------------------------
    insert_before(
        ui_anchor,
        make_p_with_num("3", 11, 0, [("PHÂN TÍCH NGHIỆP VỤ", True)], space_before=60, space_after=40, hanging=600, keep_next=True),
    )

    business_roles = [
        (
            "Nghiệp vụ của Khách vãng lai (Guest)",
            [
                ("Khám phá Trang chủ & Danh mục Vợt: ", "Xem Banner CMS, tin tức cầu lông mới nhất, chọn chế độ giao diện v1/v2; tìm kiếm và lọc 100 mẫu vợt (ProductListServlet, SearchServlet) theo 5 thương hiệu (Yonex, Victor, Li-Ning, Mizuno, Apacs), trọng lượng 3U/4U, độ cứng và tầm giá."),
                ("Xem chi tiết & So sánh Vợt: ", "Kiểm tra đầy đủ thông số thực chiến, mô tả công nghệ Carbon và bộ sưu tập đa ảnh của từng sản phẩm; đưa tối đa 4 mẫu vợt vào bảng so sánh song song (/compare)."),
                ("Tư vấn AI Copilot & Tra cứu công khai: ", "Hỏi đáp chọn vợt 24/7 cùng Trợ lý AI Copilot (/api/ai-copilot có Rate Limiting 30 yêu cầu/60 giây), tra cứu công khai Bảo hành Laser (/warranty/lookup), tra cứu Hóa đơn FRS (/invoice/lookup) và gửi form liên hệ CSKH (/contact)."),
            ],
        ),
        (
            "Nghiệp vụ của Khách hàng (Customer)",
            [
                ("Quản lý Tài khoản & Hồ sơ cá nhân: ", "Đăng ký tài khoản mới có kiểm tra tuổi >= 18 và tự đồng bộ Mã số thuế, đăng nhập chống Brute-force (tạm khóa 5 phút sau 5 lần sai), khôi phục mật khẩu bằng Token dùng một lần, cập nhật hồ sơ động /profile/{username}, tải Avatar tối đa 20MB và địa chỉ 34 tỉnh/thành (3.321 đơn vị cấp xã theo cơ cấu 01/07/2025)."),
                ("Giỏ hàng, Thanh toán ACID & Đối soát VietQR: ", "Quản lý Giỏ hàng 1-1 đồng bộ, lưu Sản phẩm Yêu thích (Wishlist), áp dụng Voucher/Flash Sale, đặt mua hàng nguyên tử chống âm kho và thanh toán linh hoạt bằng COD hoặc mã chuyển khoản động VietQR (/customer/debt)."),
                ("Đặt lịch Căng cước Vợt Điện tử: ", "Tạo phiếu dịch vụ căng cước (/stringing/booking) chọn mẫu vợt, loại dây cước (BG65, BG80...), lực căng (kg/lbs) và kiểu đan 2/4 nút; theo dõi tiến độ máy đan thời gian thực."),
                ("Hậu mãi, Bảo hành Laser & Hóa đơn .DOCX: ", "Theo dõi trạng thái đơn hàng, tự hủy đơn chờ xử lý để tự động hoàn tồn kho & Voucher, tích lũy điểm thành viên VIP, gửi đánh giá 1-5 sao (đã mua hàng & lọc XSS), gửi yêu cầu giám định bảo hành khung vợt và xuất Hóa đơn GTGT .DOCX."),
            ],
        ),
        (
            "Nghiệp vụ của Kỹ thuật viên (do Admin kiêm vận hành tại /technician)",
            [
                ("Điều hành Bàn làm việc Kỹ thuật (/technician): ", "Tài khoản Admin (vai trò 'Admin', thông qua quyền isTechnicianOrAdmin()) tiếp nhận phiếu đặt lịch căng cước, kiểm tra tình trạng khung vợt và dây cước thực tế."),
                ("Cập nhật tiến độ máy căng điện tử: ", "Chuyển đổi tuần tự trạng thái phiếu đan (TIEP_NHAN -> DANG_DAN -> HOAN_THANH -> DA_TRA_KHACH), ghi nhận lực căng thực đạt (kg/lbs) và phát thông báo chuông đồng bộ cho Khách hàng & Admin."),
                ("Giám định Bảo hành Serial Laser & Bàn giao vợt: ", "Kiểm tra số Serial khắc Laser nón vợt trên hệ thống, cập nhật kết luận giám định kỹ thuật lỗi khung vợt và hỗ trợ xác nhận bàn giao vợt cho khách."),
            ],
        ),
        (
            "Nghiệp vụ của Quản trị viên (Admin Dashboard)",
            [
                ("Quản trị Sản phẩm, Danh mục & Tồn kho: ", "CRUD 5 thương hiệu đối tác và 100 mẫu vợt (đa ảnh Atomic, xóa mềm Soft Delete), quản trị số lượng tồn kho tại /admin/inventory và theo dõi cảnh báo tồn kho thấp (kết hợp dữ liệu PHIEU_NHAP_KHO tính COGS; các tuyến NCC/nhập kho cũ đã tinh gọn)."),
                ("Điều phối Đơn hàng State Machine, Hóa đơn VAT & VietQR: ", "Duyệt, xử lý và chuyển trạng thái đơn hàng đa bước; hủy đơn hoàn tồn kho/Voucher nguyên tử; phát hành hóa đơn VAT và kiểm tra xác nhận giao dịch chuyển khoản VietQR."),
                ("Quản trị Dịch vụ Kỹ thuật, Người dùng & Khuyến mãi: ", "Điều phối phiếu căng cước vợt và thẩm định bảo hành Laser 12 tháng; quản lý tài khoản (Admin/Customer), cấp lại mật khẩu, khóa/mở khóa người dùng, quản lý Khách hàng 360° (chỉ đọc), Voucher/Flash Sale và quy đổi điểm thưởng VIP."),
                ("CMS, Tài chính PnL & Kiểm toán Audit Log: ", "Quản lý Banner trang chủ, Tin tức cầu lông, kiểm duyệt Đánh giá và phản hồi CSKH 2 chiều; theo dõi KPI Admin Dashboard (/admin/dashboard), báo cáo Lợi nhuận gộp PnL, xuất CSV (/admin/export) và giám sát nhật ký LOG_HE_THONG."),
            ],
        ),
    ]

    for role_title, bullets in business_roles:
        insert_before(
            ui_anchor,
            make_p_with_num("4", 11, 1, [(role_title, True)], space_before=80, space_after=20, hanging=780, keep_next=True),
        )
        for prefix, body in bullets:
            insert_before(
                ui_anchor,
                make_p_with_num("13", 11, 2, [(prefix, True), (body, False)], space_before=35, space_after=20, hanging=420),
            )

    # ------------------------------------------------------------------
    # MỤC 2. THIẾT KẾ HỆ THỐNG (numId=11, lvl=0)
    # ------------------------------------------------------------------
    insert_before(
        ui_anchor,
        make_p_with_num("3", 11, 0, [("THIẾT KẾ HỆ THỐNG", True)], space_before=100, space_after=40, hanging=600, keep_next=True),
    )

    # 2.1 Use case (7 diagrams from docs/LAB1)
    insert_before(
        ui_anchor,
        make_p_with_num("4", 11, 1, [("Use case", True)], space_before=60, space_after=20, hanging=780, keep_next=True),
    )
    use_cases = [
        (
            "Use case tổng quát toàn hệ thống Website Badminton Shop (chuẩn 24 Use Cases UC01–UC24 UML 2.5)",
            "docs/LAB1/so_do_usecase_render.png",
            "Hình 5: Sơ đồ Use case tổng quát hệ thống Website Badminton Shop (24 Use Cases UML 2.5)",
            6.25, 4.55,
        ),
        (
            "Use case Quản trị và Vận hành hệ thống (Admin Dashboard: 12 Use Cases UC13–UC24)",
            "docs/LAB1/hinh_6_usecase_quan_tri.png",
            "Hình 6: Sơ đồ Use case Quản trị hệ thống Website Badminton Shop (UC13–UC24)",
            5.4, 5.4,
        ),
        (
            "Use case Mua sắm, Giỏ hàng, Voucher và Thanh toán (COD / VietQR) (UC06)",
            "docs/LAB1/hinh_7_usecase_mua_hang.png",
            "Hình 7: Sơ đồ Use case Mua hàng và Thanh toán Website Badminton Shop",
            6.2, 4.2,
        ),
        (
            "Use case Đặt lịch Căng cước vợt điện tử và Bàn làm việc Kỹ thuật viên (UC07, UC20)",
            "docs/LAB1/hinh_8_usecase_cang_cuoc.png",
            "Hình 8: Sơ đồ Use case Dịch vụ Căng cước vợt điện tử",
            6.2, 4.0,
        ),
        (
            "Use case Bảo hành điện tử Laser 12 tháng và Tra cứu xuất Hóa đơn Word (.DOCX) (UC04, UC08, UC09, UC19)",
            "docs/LAB1/hinh_9_usecase_bao_hanh_laser.png",
            "Hình 9: Sơ đồ Use case Bảo hành điện tử Laser và Hóa đơn",
            6.2, 4.2,
        ),
        (
            "Use case Đăng nhập, Bảo mật 9 WebFilter (+ XSSRequestWrapper) và Trợ lý AI (UC02, UC05)",
            "docs/LAB1/hinh_10_usecase_dang_nhap.png",
            "Hình 10: Sơ đồ Use case Đăng nhập và Bảo mật hệ thống",
            6.2, 4.0,
        ),
        (
            "Use case Đăng ký tài khoản (>= 18 tuổi) và Khôi phục mật khẩu (UC01, UC12)",
            "docs/LAB1/hinh_11_usecase_dang_ky.png",
            "Hình 11: Sơ đồ Use case Đăng ký tài khoản và Khôi phục mật khẩu",
            6.2, 4.0,
        ),
    ]
    for uc_title, img_rel, caption, mw, mh in use_cases:
        insert_before(
            ui_anchor,
            make_p_with_num("13", 11, 2, [(uc_title, False)], space_before=45, space_after=25, hanging=420, keep_next=True),
        )
        insert_picture_with_caption(doc, ui_anchor, img_rel, caption, max_w=mw, max_h=mh)

    # 2.2 Sơ đồ màn hình (Sitemap)
    insert_before(
        ui_anchor,
        make_p_with_num("4", 11, 1, [("Sơ đồ màn hình (Sitemap)", True)], space_before=80, space_after=30, hanging=780, keep_next=True),
    )
    insert_before(
        ui_anchor,
        make_p_with_num(
            "13", 11, 2,
            [(
                "Kiến trúc điều hướng của Website Badminton Shop tổ chức 65 Servlet (22 Admin hoạt động + 5 stub chuyển hướng + 43 Client/Public/Kỹ thuật) và 143 giao diện JSP (v1/v2) thành 4 nhánh màn hình chính bảo vệ qua 9 @WebFilter + XSSRequestWrapper:",
                False,
            )],
            space_before=30, space_after=30, hanging=420, keep_next=True,
        ),
    )
    insert_picture_with_caption(
        doc,
        ui_anchor,
        "docs/Báo Cáo/sitemap_badminton_shop.png",
        "Hình 12: Sơ đồ màn hình (Sitemap) hệ thống Website Badminton Shop",
        max_w=6.35, max_h=4.6,
    )

    # 2.3 Mô hình thực thể quan hệ - ERD (2 diagrams from docs/LAB2 + all 33 entity tables)
    insert_before(
        ui_anchor,
        make_p_with_num("4", 11, 1, [("Mô hình thực thể quan hệ - ERD", True)], space_before=80, space_after=30, hanging=780, keep_next=True),
    )
    insert_picture_with_caption(
        doc,
        ui_anchor,
        "docs/LAB2/erd_level_1_conceptual.png",
        "Hình 13: Sơ đồ thực thể quan hệ ERD mức Ý niệm (Level 1 - Conceptual)",
        max_w=6.3, max_h=4.5,
    )
    insert_picture_with_caption(
        doc,
        ui_anchor,
        "docs/LAB2/erd_level_2_physical.png",
        "Hình 14: Sơ đồ thực thể quan hệ ERD mức Vật lý",
        max_w=6.5, max_h=6.7,
    )
    erd_notes = [
        (
            "Kiến trúc & Quy mô CSDL BadmintonShopDB: ",
            "Trực quan hóa trọn vẹn 33 bảng vật lý đạt chuẩn 3NF trên Microsoft SQL Server 2022 (Database/database.sql), gồm 16 bảng phân hệ Thương mại điện tử - Hóa đơn - Dịch vụ kỹ thuật ở nửa trên và 17 bảng phân hệ Kho vận/COGS - CMS - Bảo mật - Quản trị Admin ở nửa dưới, liên kết liền mạch qua trục thực thể trung tâm NGUOI_DUNG, SAN_PHAM và DON_HANG.",
        ),
        (
            "Quy ước ký hiệu & Bản số lược đồ Hình 14 (1-1, 1-N, N-N chuẩn 3NF): ",
            "PK biểu thị Khóa chính, FK biểu thị Khóa ngoại; đầu mối Crow's Foot (|| là Một [ 1 ], >| là Nhiều [ N ]). Quan hệ 1-1 (NGUOI_DUNG ↔ NGUOI_DUNG_PROFILE, DON_HANG ↔ THANH_TOAN, DON_HANG ↔ HOA_DON, NGUOI_DUNG ↔ GIO_HANG) mang nhãn đỏ [ 1 ] ở cả 2 đầu. Quan hệ 1-N mang nhãn đỏ [ 1 ] ở đầu PK và nhãn xanh [ N ] ở đầu FK. Quan hệ N-N được chuẩn hóa phân rã thành hai quan hệ 1-N thông qua 6 bảng nối trung gian (CHI_TIET_DON_HANG, CHI_TIET_GIO_HANG, HOA_DON_CHI_TIET, CHI_TIET_PHIEU_NHAP, SAN_PHAM_YEU_THICH, DANH_GIA). Đường nét liền thể hiện ràng buộc FOREIGN KEY vật lý, đường nét đứt thể hiện liên kết logic theo ID nghiệp vụ.",
        ),
        (
            "Ràng buộc toàn vẹn & Nghiệp vụ đặc thù: ",
            "Áp dụng Snapshot Giá (CHI_TIET_DON_HANG.GiaBan, HOA_DON, HOA_DON_CHI_TIET) bảo toàn lịch sử tài chính, giao dịch ACID Transaction chống bán âm tồn kho/giảm giá Flash Sale và xóa mềm Soft Delete (TrangThai = 'Hidden' / 0) thay cho xóa vật lý, đồng bộ 100% với đặc tả 33 bảng từ mục 2.3.1 đến 2.3.33 bên dưới.",
        ),
    ]
    for idx_n, (n_prefix, n_body) in enumerate(erd_notes):
        insert_before(
            ui_anchor,
            make_p_with_num(
                "13", 11, 2, [(n_prefix, True), (n_body, False)],
                space_before=30, space_after=(60 if idx_n == len(erd_notes) - 1 else 25), hanging=420,
            ),
        )

    # 2.3.1 -> 2.3.33 (33 tables from Database/database.sql, using numId=12, ilvl=2/3)
    for idx, (tbl_name, tbl_desc, cols_rows) in enumerate(ENTITIES_SCHEMA, start=1):
        insert_before(
            ui_anchor,
            make_p_with_num("4", 12, 2, [(f"Thực thể {tbl_name}", True)], space_before=80, space_after=20, hanging=960, keep_next=True),
        )
        insert_before(
            ui_anchor,
            make_p_with_num("13", 12, 3, [(tbl_desc, False)], space_before=25, space_after=30, hanging=420, keep_next=True),
        )
        insert_before(ui_anchor, build_entity_table(cols_rows))
        insert_before(
            ui_anchor,
            make_caption_p(f"Bảng {idx + 1}: Thực thể {tbl_name}", space_before=40, space_after=110),
        )

    # 2.4 Activity Diagram (all 16 Activity Diagrams from docs/LAB3)
    insert_before(
        ui_anchor,
        make_p_with_num("4", 11, 1, [("Activity Diagram", True)], space_before=100, space_after=30, hanging=780, keep_next=True),
    )
    activities = [
        (
            "Activity Diagram Tổng thể toàn hệ thống Website Badminton Shop (4 Swimlanes)",
            "docs/LAB3/activity_diagram_toan_bo_he_thong.png",
            "Hình 15: Activity Diagram Tổng thể hệ thống Website Badminton Shop",
            6.25, 5.2,
        ),
        (
            "Activity “Đăng ký tài khoản (>= 18 tuổi)”",
            "docs/LAB3/activity_1_dang_ky.png",
            "Hình 16: Activity Diagram Đăng ký tài khoản thành viên",
            5.8, 4.1,
        ),
        (
            "Activity “Đăng nhập và Phân quyền đa lớp”",
            "docs/LAB3/activity_2_dang_nhap.png",
            "Hình 17: Activity Diagram Đăng nhập và kiểm soát phiên làm việc",
            5.8, 4.1,
        ),
        (
            "Activity “Tìm kiếm và Lọc đa tiêu chí sản phẩm”",
            "docs/LAB3/activity_3_tim_kiem_loc_san_pham.png",
            "Hình 18: Activity Diagram Tìm kiếm và Lọc đa tiêu chí 100 mẫu vợt",
            5.8, 4.2,
        ),
        (
            "Activity “Đặt mua hàng ACID Transaction và Thanh toán COD / VietQR”",
            "docs/LAB3/activity_4_mua_hang.png",
            "Hình 19: Activity Diagram Mua hàng và Thanh toán COD / VietQR",
            5.6, 4.9,
        ),
        (
            "Activity “Đặt lịch Căng cước vợt điện tử”",
            "docs/LAB3/activity_5_dat_lich_cang_cuoc.png",
            "Hình 20: Activity Diagram Đặt lịch Căng cước vợt điện tử",
            5.6, 4.6,
        ),
        (
            "Activity “Tra cứu Bảo hành Laser và Xuất Hóa đơn GTGT .DOCX”",
            "docs/LAB3/activity_6_bao_hanh_hoa_don.png",
            "Hình 21: Activity Diagram Bảo hành điện tử Laser và Xuất Hóa đơn .DOCX",
            5.8, 4.1,
        ),
        (
            "Activity “Quản trị Sản phẩm (CRUD, Đa ảnh Atomic, Soft Delete)”",
            "docs/LAB3/activity_7_quan_tri_san_pham.png",
            "Hình 22: Activity Diagram Quản trị danh mục 100 Sản phẩm",
            5.8, 4.2,
        ),
        (
            "Activity “Quản trị Đơn hàng State Machine và Đối soát VietQR”",
            "docs/LAB3/activity_8_quan_tri_don_hang_thanh_toan.png",
            "Hình 23: Activity Diagram Quản trị Đơn hàng và Đối soát VietQR",
            5.8, 4.3,
        ),
        (
            "Activity “Quản trị Nhập kho Nhà cung cấp và Báo cáo Tài chính PnL”",
            "docs/LAB3/activity_9_quan_tri_nhap_kho_pnl.png",
            "Hình 24: Activity Diagram Quản trị Nhập kho NCC và Thống kê PnL",
            5.8, 4.2,
        ),
        (
            "Activity “Quên mật khẩu, Đổi mật khẩu và Cập nhật Hồ sơ cá nhân”",
            "docs/LAB3/activity_10_quen_doi_mat_khau_ho_so.png",
            "Hình 25: Activity Diagram Quên/Đổi mật khẩu và Hồ sơ cá nhân",
            5.8, 4.2,
        ),
        (
            "Activity “So sánh 4 vợt, Sản phẩm Yêu thích và Trợ lý AI Copilot 24/7”",
            "docs/LAB3/activity_11_so_sanh_yeu_thich_ai_copilot.png",
            "Hình 26: Activity Diagram So sánh vợt, Yêu thích và AI Copilot",
            5.8, 4.2,
        ),
        (
            "Activity “Theo dõi/Hủy đơn tự phục vụ, Đánh giá và Liên hệ CSKH”",
            "docs/LAB3/activity_12_theo_doi_huy_don_danh_gia_lien_he.png",
            "Hình 27: Activity Diagram Theo dõi/Hủy đơn, Đánh giá và CSKH",
            5.8, 4.2,
        ),
        (
            "Activity “Bàn làm việc Kỹ thuật viên Đan vợt và Giám định Bảo hành”",
            "docs/LAB3/activity_13_ky_thuat_vien_dan_vot_bao_hanh.png",
            "Hình 28: Activity Diagram Bàn làm việc Kỹ thuật viên (/technician)",
            5.8, 4.3,
        ),
        (
            "Activity “Quản trị Người dùng, Phân quyền và Nhật ký Kiểm toán Audit Log”",
            "docs/LAB3/activity_14_quan_tri_nguoi_dung_phan_quyen.png",
            "Hình 29: Activity Diagram Quản trị Người dùng, Phân quyền và Audit Log",
            5.8, 4.2,
        ),
        (
            "Activity “Quản trị Danh mục, Voucher Flash Sale và Kiểm duyệt CSKH”",
            "docs/LAB3/activity_15_quan_tri_danh_muc_voucher_cskh.png",
            "Hình 30: Activity Diagram Quản trị Danh mục, Voucher và CSKH",
            5.8, 4.2,
        ),
    ]
    for act_title, img_rel, caption, mw, mh in activities:
        insert_before(
            ui_anchor,
            make_p_with_num("13", 11, 2, [(act_title, False)], space_before=45, space_after=25, hanging=420, keep_next=True),
        )
        insert_picture_with_caption(doc, ui_anchor, img_rel, caption, max_w=mw, max_h=mh)

    # Restore page section break cleanly before `3. THIẾT KẾ GIAO DIỆN VÀ ĐẶC TẢ`
    if saved_sect_el is not None:
        insert_before(ui_anchor, saved_sect_el)

    try:
        doc.save(docx_path)
    except PermissionError as exc:
        raise RuntimeError(
            f"Cannot save '{docx_path}'. Close Microsoft Word/WPS holding a lock and retry."
        ) from exc

    with zipfile.ZipFile(docx_path) as z:
        bad_member = z.testzip()
        if bad_member is not None:
            raise zipfile.BadZipFile(f"Corrupt ZIP entry in saved docx: {bad_member}")

    print(
        f"UPDATED CHƯƠNG II CLEANLY: {docx_path} ({os.path.getsize(docx_path):,} bytes) | "
        f"Entities={len(ENTITIES_SCHEMA)}, UseCases={len(use_cases)}, Activities={len(activities)}"
    )


if __name__ == "__main__":
    update_bao_cao_ch2()

