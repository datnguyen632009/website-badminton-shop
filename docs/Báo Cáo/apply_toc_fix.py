# -*- coding: utf-8 -*-
"""Apply accurate Table of Contents (Mục lục chính, Hình ảnh, Bảng biểu)
with exact titles, correct levels, and verified page numbers to Báo Cáo JAVA1.docx."""

import json
import os
import re
import zipfile
import docx
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.oxml.text.paragraph import CT_P
from docx.text.paragraph import Paragraph

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DOCX = os.path.join(_SCRIPT_DIR, "Báo Cáo JAVA1.docx")
PAGES_JSON = os.path.join(_SCRIPT_DIR, "bookmark_pages.json")
FIG_JSON = os.path.join(_SCRIPT_DIR, "fig_captions.json")
TBL_JSON = os.path.join(_SCRIPT_DIR, "tbl_captions.json")

W_SPACE = "{http://www.w3.org/XML/1998/namespace}space"

TOC_ITEMS = [
    # (bm_name, label)
    ("_Toc_sec_1", "PHẦN MỞ ĐẦU"),
    ("_Toc_sec_2", "1. PHÂN TÍCH HIỆN TRẠNG"),
    ("_Toc_sec_3", "2. MỤC ĐÍCH"),
    ("_Toc_sec_4", "2.1. Mục đích của sản phẩm"),
    ("_Toc_sec_5", "2.2. Mục tiêu hệ thống"),
    ("_Toc_sec_6", "2.3. Tính năng cơ bản của hệ thống"),
    ("_Toc_sec_7", "2.4. Đối tượng sử dụng"),
    ("_Toc_sec_8", "2.5. Công nghệ dùng để phát triển dự án"),
    ("_Toc_sec_9", "3. Lập kế hoạch dự án"),
    ("_Toc_sec_10", "CHƯƠNG I: CƠ SỞ LÝ THUYẾT"),
    ("_Toc_sec_11", "1. MÔ HÌNH CÔNG NGHỆ CLIENT – SERVER VÀ GIAO THỨC HTTP"),
    ("_Toc_sec_12", "2. NGÔN NGỮ JAVASCRIPT (ES6+) VÀ NỀN TẢNG JAVA 21 / JSP – JSTL 3.0"),
    ("_Toc_sec_13", "3. MÔ HÌNH MVC VÀ KIẾN TRÚC JAVA WEB MVC NHIỀU LỚP"),
    ("_Toc_sec_14", "4. JAKARTA EE SERVLET 6.0, CHUỖI 9 BỘ LỌC @WEBFILTER & BẢO MẬT"),
    ("_Toc_sec_15", "5. HỆ QUẢN TRỊ CƠ SỞ DỮ LIỆU: SQL SERVER 2022 & HIKARICP 5.1.0"),
    ("_Toc_sec_16", "CHƯƠNG II: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG"),
    ("_Toc_sec_17", "1. PHÂN TÍCH NGHIỆP VỤ"),
    ("_Toc_sec_18", "1.1. Nghiệp vụ của Khách vãng lai (Guest)"),
    ("_Toc_sec_19", "1.2. Nghiệp vụ của Khách hàng (Customer)"),
    ("_Toc_sec_20", "1.3. Nghiệp vụ của Kỹ thuật viên (do Admin kiêm vận hành tại /technician)"),
    ("_Toc_sec_21", "1.4. Nghiệp vụ của Quản trị viên (Admin Dashboard)"),
    ("_Toc_sec_22", "2. THIẾT KẾ HỆ THỐNG"),
    ("_Toc_sec_23", "2.1. Use case"),
    ("_Toc_sec_24", "2.2. Sơ đồ màn hình (Sitemap)"),
    ("_Toc_sec_25", "2.3. Mô hình thực thể quan hệ - ERD"),
    ("_Toc_sec_26", "2.4. Activity Diagram"),
    ("_Toc_sec_27", "3. THIẾT KẾ GIAO DIỆN VÀ ĐẶC TẢ"),
    ("_Toc_sec_28", "3.1. Trang chủ & Khám phá AI Matchmaker"),
    ("_Toc_sec_29", "3.2. Cổng Đăng nhập người dùng & Chống dò mật khẩu"),
    ("_Toc_sec_30", "3.3. Biểu mẫu Đăng ký tài khoản (Độ tuổi >= 18 & Đồng bộ MST/CCCD)"),
    ("_Toc_sec_31", "3.4. Chi tiết Sản phẩm, Phòng đan cước & Đánh giá"),
    ("_Toc_sec_32", "3.5. So sánh thông số cây vợt & Biểu đồ Radar"),
    ("_Toc_sec_33", "3.6. Giỏ hàng 1-1 & Thanh toán Idempotency"),
    ("_Toc_sec_34", "3.7. Cửa hàng & Danh sách sản phẩm lọc đa tiêu chí"),
    ("_Toc_sec_35", "3.8. Đơn hàng & Tra cứu hóa đơn điện tử VAT xuất .DOCX"),
    ("_Toc_sec_36", "3.9. Cổng công nợ Fintech VietQR & Lịch sử thanh toán"),
    ("_Toc_sec_37", "3.10. Dịch vụ căng cước & Yêu cầu bảo hành Serial Laser"),
    ("_Toc_sec_38", "3.11. Trung tâm khách hàng & Hồ sơ cá nhân Customer 360"),
    ("_Toc_sec_39", "3.12. Bàn làm việc Kỹ thuật viên (Technician Workbench)"),
    ("_Toc_sec_40", "3.13. Giao diện Admin Dashboard"),
    ("_Toc_sec_41", "3.14. Quản trị sản phẩm, Danh mục, Tồn kho & Giảm giá"),
    ("_Toc_sec_42", "3.15. Quản trị đơn hàng & Duyệt đối soát thanh toán VietQR"),
    ("_Toc_sec_43", "3.16. Quản trị người dùng, Phân quyền & Nhật ký Audit Logs"),
    ("_Toc_sec_44", "CHƯƠNG III: TRIỂN KHAI MÃ NGUỒN"),
    ("_Toc_sec_45", "1. CẤU TRÚC MÃ NGUỒN (MÔ HÌNH JAVA WEB MVC)"),
    ("_Toc_sec_46", "2. KẾT NỐI SQL SERVER 2022 & TỐI ƯU TRUY VẤN DỮ LIỆU"),
    ("_Toc_sec_47", "2.1. Quản lý vùng kết nối cơ sở dữ liệu dùng chung (HikariCP)"),
    ("_Toc_sec_48", "2.2. Tối ưu truy vấn sản phẩm chống lặp truy vấn ảnh (chống lỗi N+1)"),
    ("_Toc_sec_49", "3. TRIỂN KHAI CÁC CHỨC NĂNG CHÍNH & BẢO MẬT"),
    ("_Toc_sec_50", "3.1. Đăng ký, Đăng nhập & Bảo mật hệ thống"),
    ("_Toc_sec_51", "3.1.1. Đăng ký tài khoản mới (kiểm tra đủ 18 tuổi & đồng bộ mã số thuế)"),
    ("_Toc_sec_52", "3.1.2. Mã hóa mật khẩu một chiều bằng muối ngẫu nhiên"),
    ("_Toc_sec_53", "3.1.3. Đăng nhập tài khoản, chống dò mật khẩu & bảo vệ phiên"),
    ("_Toc_sec_54", "3.1.4. Kiểm tra mã bảo mật chống giả mạo yêu cầu từ trang web khác"),
    ("_Toc_sec_55", "3.2. Tìm kiếm Sản phẩm & Điều hướng Giao diện"),
    ("_Toc_sec_56", "3.2.1. Tìm kiếm và lọc sản phẩm theo hãng, mức giá, lối chơi"),
    ("_Toc_sec_57", "3.2.2. Chuyển đổi linh hoạt giữa hai giao diện Sáng / Tối"),
    ("_Toc_sec_58", "3.3. Quy trình Đặt hàng & Toàn vẹn Dữ liệu"),
    ("_Toc_sec_59", "3.3.1. Chống gửi trùng lặp đơn hàng khi người dùng nhấn đặt nhiều lần"),
    ("_Toc_sec_60", "3.3.2. Lưu đơn hàng và trừ tồn kho nguyên tử trong một giao dịch"),
    ("_Toc_sec_61", "3.4. Dịch vụ Căng cước & Bàn làm việc Kỹ thuật viên"),
    ("_Toc_sec_62", "3.4.1. Cập nhật tiến độ đan vợt & gửi thông báo cho Khách và Quản trị viên"),
    ("_Toc_sec_63", "3.5. Tài chính VietQR, Xuất Hóa đơn Word & Thống kê Lợi nhuận"),
    ("_Toc_sec_64", "3.5.1. Tra cứu công nợ chưa thanh toán và đối soát chuyển khoản VietQR"),
    ("_Toc_sec_65", "3.5.2. Kiểm tra quyền sở hữu trước khi xuất hóa đơn Word (.DOCX)"),
    ("_Toc_sec_66", "3.5.3. Tổng hợp doanh thu, giá vốn nhập kho (COGS) và lợi nhuận ròng hàng kỳ"),
    ("_Toc_sec_67", "CHƯƠNG IV: KIỂM THỬ"),
    ("_Toc_sec_68", "1. CHIẾN LƯỢC KIỂM THỬ & BỘ JUNIT JUPITER 5.10.2"),
    ("_Toc_sec_69", "2. KỊCH BẢN KIỂM THỬ CHỨC NĂNG CHI TIẾT"),
    ("_Toc_sec_70", "2.1. Phân hệ Đăng ký, Đăng nhập & Kiểm soát Bảo mật"),
    ("_Toc_sec_71", "2.2. Phân hệ Sản phẩm, Lọc 100 Vợt, So sánh 4 Vợt & AI Copilot"),
    ("_Toc_sec_72", "2.3. Phân hệ Giỏ hàng 1-1 & Đặt hàng Giao dịch ACID"),
    ("_Toc_sec_73", "2.4. Phân hệ Dịch vụ Căng cước & Bàn làm việc Kỹ thuật viên"),
    ("_Toc_sec_74", "2.5. Phân hệ Công nợ VietQR, Báo cáo PnL & Xuất Hóa đơn .DOCX"),
    ("_Toc_sec_75", "CHƯƠNG V: TRIỂN KHAI"),
    ("_Toc_sec_76", "1. MÔI TRƯỜNG VẬN HÀNH & PHẦN MỀM YÊU CẦU"),
    ("_Toc_sec_77", "2. KHỞI TẠO CƠ SỞ DỮ LIỆU SQL SERVER (Database/database.sql)"),
    ("_Toc_sec_78", "3. ĐÓNG GÓI APACHE MAVEN WAR & TRIỂN KHAI TOMCAT 10.1"),
    ("_Toc_sec_79", "4. KIỂM TRA SỨC KHỎE HỆ THỐNG (/health)"),
    ("_Toc_sec_80", "CHƯƠNG VI: HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN"),
    ("_Toc_sec_81", "1. KẾT QUẢ ĐẠT ĐƯỢC"),
    ("_Toc_sec_82", "2. HẠN CHẾ TỒN ĐỌNG"),
    ("_Toc_sec_83", "3. HƯỚNG PHÁT TRIỂN TRONG TƯƠNG LAI"),
    ("_Toc_sec_84", "4. KẾT LUẬN"),
    ("_Toc_sec_85", "PHỤ LỤC: TÀI LIỆU THAM KHẢO")
]


def make_clean_toc_p(label, bm_name, page_num, left_indent=0, sz_val="22", bold=False, space_before="16", space_after="4"):
    """Create a pristine, compliant Word/WPS Table of Contents paragraph.
    Label is hyperlinked, tab has dot leaders, page number is a clean PAGEREF field with evaluated page."""
    p = OxmlElement("w:p")
    pPr = OxmlElement("w:pPr")
    
    st = OxmlElement("w:pStyle")
    st.set(qn("w:val"), "7")
    pPr.append(st)

    tabs = OxmlElement("w:tabs")
    tab = OxmlElement("w:tab")
    tab.set(qn("w:val"), "right")
    tab.set(qn("w:pos"), "9470")
    tab.set(qn("w:leader"), "dot")
    tabs.append(tab)
    pPr.append(tabs)

    sp = OxmlElement("w:spacing")
    sp.set(qn("w:before"), str(space_before))
    sp.set(qn("w:after"), str(space_after))
    sp.set(qn("w:line"), "202")
    sp.set(qn("w:lineRule"), "auto")
    pPr.append(sp)

    if left_indent > 0:
        ind = OxmlElement("w:ind")
        ind.set(qn("w:left"), str(left_indent))
        pPr.append(ind)
    p.append(pPr)

    def apply_rpr(rPr):
        if bold:
            rPr.append(OxmlElement("w:b"))
            rPr.append(OxmlElement("w:bCs"))
        for s_tag in ("w:sz", "w:szCs"):
            el = OxmlElement(s_tag)
            el.set(qn("w:val"), str(sz_val))
            rPr.append(el)

    # 1. Hyperlink for Label (ONLY wraps label, with w:history="1" for WPS Docs compliance)
    hl_label = OxmlElement("w:hyperlink")
    hl_label.set(qn("w:anchor"), bm_name)
    hl_label.set(qn("w:history"), "1")
    r_lbl = OxmlElement("w:r")
    rPr_l = OxmlElement("w:rPr")
    apply_rpr(rPr_l)
    r_lbl.append(rPr_l)
    t_lbl = OxmlElement("w:t")
    clean_label = " ".join(label.split())
    t_lbl.set(W_SPACE, "preserve")
    t_lbl.text = clean_label
    r_lbl.append(t_lbl)
    hl_label.append(r_lbl)
    p.append(hl_label)

    # 2. Leader Tab (between label and page number)
    r_tab = OxmlElement("w:r")
    rPr_t = OxmlElement("w:rPr")
    apply_rpr(rPr_t)
    r_tab.append(rPr_t)
    r_tab.append(OxmlElement("w:tab"))
    p.append(r_tab)

    # 3. Dynamic PAGEREF field with evaluated page number
    # NEVER wrap fldSimple in hyperlink (causes double hyperlink and text corruption in WPS)
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), f"PAGEREF {bm_name} \\h")
    r_pg = OxmlElement("w:r")
    rPr_p = OxmlElement("w:rPr")
    apply_rpr(rPr_p)
    r_pg.append(rPr_p)
    t_pg = OxmlElement("w:t")
    t_pg.text = str(page_num)
    r_pg.append(t_pg)
    fld.append(r_pg)
    p.append(fld)

    return p


def apply_all_tocs(docx_path=DEFAULT_DOCX):
    if not os.path.isfile(docx_path):
        raise FileNotFoundError(f"File not found: {docx_path}")
    
    with open(PAGES_JSON, "r", encoding="utf-8-sig") as f:
        bm_pages = json.load(f)
    with open(FIG_JSON, "r", encoding="utf-8") as f:
        fig_captions = json.load(f)
    with open(TBL_JSON, "r", encoding="utf-8") as f:
        tbl_captions = json.load(f)

    doc = Document(docx_path)
    body = doc.element.body

    # 1. Update Main TOC inside <w:sdt>
    sdt_found = False
    for el in body.iterchildren():
        if el.tag == qn("w:sdt"):
            sdt_content = el.find(qn("w:sdtContent"))
            if sdt_content is not None:
                for ch in list(sdt_content):
                    sdt_content.remove(ch)
                for bm, label in TOC_ITEMS:
                    pg = bm_pages.get(bm, 1)
                    if label.startswith("CHƯƠNG") or label == "PHẦN MỞ ĐẦU" or label.startswith("PHỤ LỤC"):
                        lvl = 1
                        left_ind = 0
                        sz_val = "24"
                        bold_val = True
                        sp_b = "60"
                    elif re.match(r"^\d+\.\d+\.\d+\.", label):
                        lvl = 4
                        left_ind = 960
                        sz_val = "22"
                        bold_val = False
                        sp_b = "16"
                    elif re.match(r"^\d+\.\d+\.", label):
                        lvl = 3
                        left_ind = 640
                        sz_val = "22"
                        bold_val = False
                        sp_b = "16"
                    else:
                        lvl = 2
                        left_ind = 320
                        sz_val = "22"
                        bold_val = False
                        sp_b = "16"
                    
                    p_toc = make_clean_toc_p(
                        label=label,
                        bm_name=bm,
                        page_num=pg,
                        left_indent=left_ind,
                        sz_val=sz_val,
                        bold=bold_val,
                        space_before=sp_b,
                        space_after="4"
                    )
                    sdt_content.append(p_toc)
                sdt_found = True
                print(f"[OK] Rebuilt Main TOC inside <w:sdt> with {len(TOC_ITEMS)} entries.")
            break

    if not sdt_found:
        print("[WARN] <w:sdt> Main TOC not found!")

    # 2. Update MỤC LỤC HÌNH ẢNH
    idx_fig = None
    idx_tbl = None
    idx_terms = None

    children = list(body.iterchildren())
    for i, el in enumerate(children):
        txt = "".join(el.itertext()).strip()
        if txt.startswith("MỤC LỤC HÌNH ẢNH"):
            idx_fig = i
        elif txt.startswith("MỤC LỤC BẢNG BIỂU"):
            idx_tbl = i
        elif txt.startswith("DANH SÁCH THUẬT NGỮ"):
            idx_terms = i

    if idx_fig is not None and idx_tbl is not None:
        kept_sect_fig = None
        for el in children[idx_fig + 1 : idx_tbl]:
            if isinstance(el, CT_P) and el.xpath('.//*[local-name()="sectPr"]'):
                kept_sect_fig = el
                continue
            body.remove(el)

        insert_anchor_fig = kept_sect_fig if kept_sect_fig is not None else children[idx_tbl]
        # Sort figures 1..63
        sorted_figs = sorted(fig_captions.items(), key=lambda x: int(re.search(r'Hình\s+(\d+)', x[1]).group(1)) if re.search(r'Hình\s+(\d+)', x[1]) else 999)
        for bm, caption in sorted_figs:
            pg = bm_pages.get(bm, 1)
            p_fig = make_clean_toc_p(
                label=caption,
                bm_name=bm,
                page_num=pg,
                left_indent=425,
                sz_val="22",
                bold=False,
                space_before="8",
                space_after="4"
            )
            insert_anchor_fig.addprevious(p_fig)
        print(f"[OK] Rebuilt MỤC LỤC HÌNH ẢNH with {len(sorted_figs)} figure entries.")

    # 3. Update MỤC LỤC BẢNG BIỂU
    # Refresh children index
    children = list(body.iterchildren())
    idx_tbl = None
    idx_terms = None
    for i, el in enumerate(children):
        txt = "".join(el.itertext()).strip()
        if txt.startswith("MỤC LỤC BẢNG BIỂU"):
            idx_tbl = i
        elif txt.startswith("DANH SÁCH THUẬT NGỮ"):
            idx_terms = i

    if idx_tbl is not None and idx_terms is not None:
        kept_sect_tbl = None
        for el in children[idx_tbl + 1 : idx_terms]:
            if isinstance(el, CT_P) and el.xpath('.//*[local-name()="sectPr"]'):
                kept_sect_tbl = el
                continue
            body.remove(el)

        insert_anchor_tbl = kept_sect_tbl if kept_sect_tbl is not None else children[idx_terms]
        # Sort tables 1..55
        sorted_tbls = sorted(tbl_captions.items(), key=lambda x: int(re.search(r'Bảng\s+(\d+)', x[1]).group(1)) if re.search(r'Bảng\s+(\d+)', x[1]) else 999)
        for bm, caption in sorted_tbls:
            pg = bm_pages.get(bm, 1)
            p_tbl = make_clean_toc_p(
                label=caption,
                bm_name=bm,
                page_num=pg,
                left_indent=425,
                sz_val="22",
                bold=False,
                space_before="8",
                space_after="4"
            )
            insert_anchor_tbl.addprevious(p_tbl)
        print(f"[OK] Rebuilt MỤC LỤC BẢNG BIỂU with {len(sorted_tbls)} table entries.")

    doc.save(docx_path)
    with zipfile.ZipFile(docx_path) as z:
        bad = z.testzip()
        if bad is not None:
            raise zipfile.BadZipFile(f"Corrupt ZIP entry: {bad}")

    print(f"[SUCCESS] All TOCs updated and document saved successfully ({os.path.getsize(docx_path):,} bytes).")


if __name__ == "__main__":
    apply_all_tocs()
