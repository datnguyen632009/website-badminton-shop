 # -*- coding: utf-8 -*-
"""Full synchronization of Báo Cáo JAVA1.docx (Cover Commit, Terms T01, Ch I, Ch II Mục 3, Ch III, IV, V, VI,
Refs, Figures H1..49, Tables B1..49, Bookmarks, List of Figures, List of Tables) for Website Badminton Shop."""

import copy
import os
import re
import sys
import zipfile
from PIL import Image
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.oxml.table import CT_Tbl
from docx.oxml.text.paragraph import CT_P
from docx.shared import Inches, Pt
from docx.text.paragraph import Paragraph

import importlib

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_REPO_ROOT = os.path.abspath(os.path.join(_SCRIPT_DIR, "..", ".."))
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)

_ch2_mod = importlib.import_module("ch2_ui_specs_data")
UI_SCREENS_DATA = _ch2_mod.UI_SCREENS_DATA

DEFAULT_DOCX = os.path.join(_SCRIPT_DIR, "Báo Cáo JAVA1.docx")

W_SPACE = "{http://www.w3.org/XML/1998/namespace}space"

# Normalized column widths (sum = 9290 dxa, ind_val = 280 -> fits inside 9653 dxa printable width)
UI_META_COL_WIDTHS = (2400, 6890)  # sum = 9290 dxa (Table 1: Đặc tả thông tin chung)
UI_COMP_COL_WIDTHS = (2700, 2300, 4290)  # sum = 9290 dxa (Table 2: Bảng đặc tả thành phần)
TEST_COL_WIDTHS = (650, 2150, 2600, 2990, 900)  # sum = 9290 dxa (Chương IV Kiểm thử 5 cột)
TERM_COL_WIDTHS = (950, 2900, 5440)  # sum = 9290 dxa (Danh sách thuật ngữ 3 cột)

HOUSE_BORDER_COLOR = "475569"
HOUSE_HEADER_FILL = "D9D9D9"


def _has_long_token(segments, threshold=18):
    if isinstance(segments, str):
        text = segments
    else:
        text = "".join(item[0] for item in (segments or []))
    return any(len(tok) >= threshold for tok in text.split())


def next_bookmark_id(doc):
    max_id = 100
    for bm in doc.element.body.xpath('.//*[local-name()="bookmarkStart"]'):
        val = bm.get(qn("w:id"))
        if val and val.isdigit():
            max_id = max(max_id, int(val))
    return max_id + 1


def make_sect_break_p(style_val="7"):
    p = OxmlElement("w:p")
    pPr = OxmlElement("w:pPr")
    st = OxmlElement("w:pStyle")
    st.set(qn("w:val"), style_val)
    pPr.append(st)
    sp = OxmlElement("w:spacing")
    sp.set(qn("w:after"), "0")
    pPr.append(sp)

    sectPr = OxmlElement("w:sectPr")
    pgSz = OxmlElement("w:pgSz")
    pgSz.set(qn("w:w"), "11920")
    pgSz.set(qn("w:h"), "16840")
    sectPr.append(pgSz)
    pgMar = OxmlElement("w:pgMar")
    pgMar.set(qn("w:top"), "1380")
    pgMar.set(qn("w:bottom"), "860")
    pgMar.set(qn("w:left"), "992")
    pgMar.set(qn("w:right"), "1275")
    pgMar.set(qn("w:header"), "0")
    pgMar.set(qn("w:footer"), "660")
    pgMar.set(qn("w:gutter"), "0")
    sectPr.append(pgMar)
    cols = OxmlElement("w:cols")
    cols.set(qn("w:space"), "720")
    cols.set(qn("w:num"), "1")
    sectPr.append(cols)
    pPr.append(sectPr)
    p.append(pPr)
    return p


def add_run(p, text, bold=False, italic=False, sz=24, font_name="Times New Roman", color=None):
    r = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    if font_name:
        rFonts = OxmlElement("w:rFonts")
        for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rFonts.set(qn(attr), font_name)
        rPr.append(rFonts)
    if bold:
        rPr.append(OxmlElement("w:b"))
        rPr.append(OxmlElement("w:bCs"))
    if italic:
        rPr.append(OxmlElement("w:i"))
        rPr.append(OxmlElement("w:iCs"))
    if color:
        c = OxmlElement("w:color")
        c.set(qn("w:val"), color)
        rPr.append(c)
    for tag in ("w:sz", "w:szCs"):
        el = OxmlElement(tag)
        el.set(qn("w:val"), str(sz))
        rPr.append(el)
    r.append(rPr)

    for l_idx, chunk in enumerate(text.split("\n")):
        if l_idx > 0:
            r.append(OxmlElement("w:br"))
        parts = chunk.split("\t")
        for p_idx, part in enumerate(parts):
            if p_idx > 0:
                r.append(OxmlElement("w:tab"))
            t = OxmlElement("w:t")
            if part.startswith(" ") or part.endswith(" "):
                t.set(W_SPACE, "preserve")
            t.text = part
            r.append(t)
    p.append(r)


def make_styled_p(style_val="7", segments=None, num_id=None, ilvl=0, ind_left=None,
                  hanging=0, first_line=0, space_before=50, space_after=50,
                  line=252, jc="both", keep_next=False, sz=24, italic=False, bold=False,
                  font_name="Times New Roman", color=None, shading=None, page_break_before=False):
    p = OxmlElement("w:p")
    pPr = OxmlElement("w:pPr")
    if style_val is not None:
        st = OxmlElement("w:pStyle")
        st.set(qn("w:val"), str(style_val))
        pPr.append(st)

    if page_break_before:
        pPr.append(OxmlElement("w:pageBreakBefore"))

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
        tab.set(qn("w:pos"), str(ind_left or 1130))
        tabs.append(tab)
        pPr.append(tabs)

    sp = OxmlElement("w:spacing")
    sp.set(qn("w:before"), str(space_before))
    sp.set(qn("w:after"), str(space_after))
    sp.set(qn("w:line"), str(line))
    sp.set(qn("w:lineRule"), "auto")
    pPr.append(sp)

    if ind_left is not None or first_line:
        ind = OxmlElement("w:ind")
        ind.set(qn("w:left"), str(ind_left or 0))
        ind.set(qn("w:right"), "0")
        if hanging:
            ind.set(qn("w:hanging"), str(hanging))
        elif first_line:
            ind.set(qn("w:firstLine"), str(first_line))
        pPr.append(ind)

    if shading:
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), shading)
        pPr.append(shd)

    jc_el = OxmlElement("w:jc")
    jc_el.set(qn("w:val"), jc)
    pPr.append(jc_el)
    p.append(pPr)

    if segments:
        if isinstance(segments, str):
            add_run(p, segments, bold=bold, italic=italic, sz=sz, font_name=font_name, color=color)
        else:
            for item in segments:
                txt = item[0]
                b = item[1] if len(item) > 1 else bold
                it = item[2] if len(item) > 2 else italic
                fn = item[3] if len(item) > 3 else font_name
                add_run(p, txt, bold=b, italic=it, sz=sz, font_name=fn, color=color)
    return p


def make_h1_p(title):
    return make_styled_p(
        style_val="2",
        segments=[(title, True)],
        space_before=80,
        space_after=60,
        line=250,
        jc="left",
        keep_next=True,
        sz=28,
    )


def make_h2_p(title, num_id=None, page_break_before=False):
    return make_styled_p(
        style_val="3",
        segments=[(title, True)],
        num_id=num_id,
        ilvl=0 if num_id is not None else 0,
        ind_left=1130 if num_id is not None else 425,
        hanging=600 if num_id is not None else 0,
        space_before=0 if page_break_before else 100,
        space_after=45,
        line=240,
        jc="left",
        keep_next=True,
        sz=26,
        page_break_before=page_break_before,
    )


def make_h3_p(title, num_id=None, ilvl=1, page_break_before=False):
    return make_styled_p(
        style_val="4",
        segments=[(title, True)],
        num_id=num_id,
        ilvl=ilvl,
        ind_left=1190 if num_id is not None else 560,
        hanging=660 if num_id is not None else 0,
        space_before=0 if page_break_before else 75,
        space_after=30,
        line=235,
        jc="left",
        keep_next=True,
        sz=24,
        page_break_before=page_break_before,
    )


def make_body_p(segments, ind_left=425, space_before=28, space_after=36, jc=None, keep_next=False):
    resolved_jc = jc if jc is not None else ("left" if _has_long_token(segments) else "both")
    return make_styled_p(
        style_val="7",
        segments=segments,
        ind_left=ind_left,
        space_before=space_before,
        space_after=space_after,
        line=242,
        jc=resolved_jc,
        keep_next=keep_next,
        sz=24,
    )


def make_bullet_p(segments, num_id=None, ilvl=1, symbol="+", ind_left=850, hanging=320, keep_next=False):
    if num_id is not None:
        return make_styled_p(
            style_val="13",
            segments=segments,
            num_id=num_id,
            ilvl=ilvl,
            ind_left=1130,
            hanging=420,
            space_before=22,
            space_after=28,
            line=240,
            jc="left",
            keep_next=keep_next,
            sz=24,
        )
    if isinstance(segments, str):
        segs = [(f"{symbol}\t{segments}", False)]
    else:
        segs = [(f"{symbol}\t", True)] + list(segments)
    return make_styled_p(
        style_val="7",
        segments=segs,
        ind_left=ind_left,
        hanging=hanging,
        space_before=20,
        space_after=26,
        line=240,
        jc="left",
        keep_next=keep_next,
        sz=24,
    )


def make_caption_p(text, space_before=30, space_after=60, keep_next=False):
    return make_styled_p(
        style_val="7",
        segments=[(text, False, True)],
        ind_left=0,
        space_before=space_before,
        space_after=space_after,
        line=230,
        jc="center",
        keep_next=keep_next,
        sz=22,
    )


def make_code_tree_p(tree_text):
    return make_styled_p(
        style_val="1",
        segments=[(tree_text, False, False, "Consolas")],
        ind_left=425,
        space_before=36,
        space_after=48,
        line=215,
        jc="left",
        sz=16,
        shading="F8FAFC",
    )


def build_image_and_caption(doc, anchor_el, img_rel_path, caption_text, width_in=5.85, max_h=8.5, cap_after=65):
    img_abs = os.path.join(_REPO_ROOT, img_rel_path)
    if not os.path.isfile(img_abs):
        raise FileNotFoundError(f"Missing visual asset: {img_abs}")
    im = Image.open(img_abs)
    im.load()
    w_px, h_px = im.size

    # Bảo đảm 100% giữ nguyên tỷ lệ khung hình tự nhiên, không bị co méo (squash)
    # và luôn ghép liền thành 1 ảnh duy nhất trong 1 đoạn văn bản (không phân tách thành 2 paragraph rời rạc)
    calc_h = width_in * (float(h_px) / w_px)

    p_img = doc.add_paragraph()
    p_el = p_img._p
    p_el.getparent().remove(p_el)
    anchor_el.addprevious(p_el)
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(2)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.line_spacing = 1.0
    p_img.paragraph_format.keep_with_next = True

    if max_h is not None and calc_h > max_h:
        # Nếu trang quá dài, khóa chiều cao tối đa trang in A4 và tự động tính chiều rộng theo đúng tỷ lệ
        p_img.add_run().add_picture(img_abs, height=Inches(max_h))
    else:
        # Khóa chiều rộng chuẩn lề trang in 6.10 inches và tự động tính chiều cao theo đúng tỷ lệ (Lock Aspect Ratio)
        p_img.add_run().add_picture(img_abs, width=Inches(width_in))

    anchor_el.addprevious(make_caption_p(caption_text, space_before=28, space_after=cap_after))


def style_table_borders_and_layout(tbl, total_w, col_widths, ind_val=280, cell_mar=(35, 35, 70, 70)):
    tblPr = OxmlElement("w:tblPr")
    tblStyle = OxmlElement("w:tblStyle")
    tblStyle.set(qn("w:val"), "6")
    tblPr.append(tblStyle)

    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(total_w))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)

    tblInd = OxmlElement("w:tblInd")
    tblInd.set(qn("w:w"), str(ind_val))
    tblInd.set(qn("w:type"), "dxa")
    tblPr.append(tblInd)

    borders = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = OxmlElement(f"w:{side}")
        b.set(qn("w:val"), "single")
        b.set(qn("w:color"), HOUSE_BORDER_COLOR)
        b.set(qn("w:sz"), "6")
        b.set(qn("w:space"), "0")
        borders.append(b)
    tblPr.append(borders)

    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)

    cm = OxmlElement("w:tblCellMar")
    for side, val in zip(("top", "bottom", "left", "right"), cell_mar):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        cm.append(el)
    tblPr.append(cm)
    tbl.append(tblPr)

    tblGrid = OxmlElement("w:tblGrid")
    for w in col_widths:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(w))
        tblGrid.append(gc)
    tbl.append(tblGrid)


def make_tc(text, w_dxa, bold=False, fill=None, jc="left", span=1, sz=19, font_name="Times New Roman"):
    tc = OxmlElement("w:tc")
    tcPr = OxmlElement("w:tcPr")
    tcW = OxmlElement("w:tcW")
    tcW.set(qn("w:w"), str(w_dxa))
    tcW.set(qn("w:type"), "dxa")
    tcPr.append(tcW)
    if span > 1:
        gs = OxmlElement("w:gridSpan")
        gs.set(qn("w:val"), str(span))
        tcPr.append(gs)
    if fill:
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), fill)
        tcPr.append(shd)
    tc.append(tcPr)

    p = make_styled_p(
        style_val=None,
        segments=[(text, bold, False, font_name)],
        space_before=16,
        space_after=16,
        line=216,
        jc=jc,
        sz=sz,
        font_name=font_name,
    )
    tc.append(p)
    return tc


def build_ui_spec_meta_table(screen_name, screen_desc, access_desc):
    """Table 1: Đặc tả thông tin chung (2 columns) matching Image 4 (Sample standard):
    Row 1: Giao diện | [screen_name]
    Row 2: Mô tả | [screen_desc]
    Row 3: Truy cập | [access_desc]
    """
    tbl = OxmlElement("w:tbl")
    w0, w1 = UI_META_COL_WIDTHS  # 2400, 6890 dxa (sum = 9290 dxa)
    style_table_borders_and_layout(tbl, sum(UI_META_COL_WIDTHS), UI_META_COL_WIDTHS, ind_val=280)

    rows = [
        ("Giao diện", screen_name),
        ("Mô tả", screen_desc),
        ("Truy cập", access_desc),
    ]
    for k, v in rows:
        tr = OxmlElement("w:tr")
        trPr = OxmlElement("w:trPr")
        trPr.append(OxmlElement("w:cantSplit"))
        tr.append(trPr)
        tr.append(make_tc(k, w0, bold=True, fill=HOUSE_HEADER_FILL, sz=19))
        tr.append(make_tc(v, w1, bold=False, fill=None, sz=19))
        tbl.append(tr)
    return tbl


def build_ui_spec_components_table(component_rows):
    """Table 2: Bảng đặc tả thành phần giao diện (3 columns) matching Image 4 (Sample standard):
    Header: Mục | Loại component | Mô tả
    Rows: component breakdown
    """
    tbl = OxmlElement("w:tbl")
    w0, w1, w2 = UI_COMP_COL_WIDTHS  # 2700, 2300, 4290 dxa (sum = 9290 dxa)
    style_table_borders_and_layout(tbl, sum(UI_COMP_COL_WIDTHS), UI_COMP_COL_WIDTHS, ind_val=280)

    # Header row
    tr_h = OxmlElement("w:tr")
    trPr_h = OxmlElement("w:trPr")
    trPr_h.append(OxmlElement("w:cantSplit"))
    trPr_h.append(OxmlElement("w:tblHeader"))
    tr_h.append(trPr_h)
    tr_h.append(make_tc("Mục", w0, bold=True, fill=HOUSE_HEADER_FILL, jc="left", sz=19))
    tr_h.append(make_tc("Loại component", w1, bold=True, fill=HOUSE_HEADER_FILL, jc="left", sz=19))
    tr_h.append(make_tc("Mô tả", w2, bold=True, fill=HOUSE_HEADER_FILL, jc="left", sz=19))
    tbl.append(tr_h)

    # Component rows
    for name, ctype, desc in component_rows:
        tr = OxmlElement("w:tr")
        trPr = OxmlElement("w:trPr")
        trPr.append(OxmlElement("w:cantSplit"))
        tr.append(trPr)
        tr.append(make_tc(name, w0, bold=False, fill=None, jc="left", sz=18))
        tr.append(make_tc(ctype, w1, bold=False, fill=None, jc="left", sz=18))
        tr.append(make_tc(desc, w2, bold=False, fill=None, jc="left", sz=18))
        tbl.append(tr)
    return tbl


def build_ui_spec_table(screen_name, screen_desc, access_desc, component_rows):
    # Compatibility wrapper
    return build_ui_spec_components_table(component_rows)


def build_test_table(rows_data):
    """Build 5-column QA test scenario table matching Image 5 & 6:
    STT (650) | Tình huống kiểm thử (2150) | Dữ liệu nhập (2600) | Kết quả mong đợi (2990) | Pass/Fail (900)
    """
    tbl = OxmlElement("w:tbl")
    style_table_borders_and_layout(tbl, sum(TEST_COL_WIDTHS), TEST_COL_WIDTHS, ind_val=280)

    headers = ("STT", "Tình huống kiểm thử", "Dữ liệu nhập", "Kết quả mong đợi", "Pass/Fail")
    tr_hdr = OxmlElement("w:tr")
    trPr = OxmlElement("w:trPr")
    trPr.append(OxmlElement("w:cantSplit"))
    trPr.append(OxmlElement("w:tblHeader"))
    tr_hdr.append(trPr)
    for c_i, h_txt in enumerate(headers):
        tr_hdr.append(make_tc(h_txt, TEST_COL_WIDTHS[c_i], bold=True, fill=HOUSE_HEADER_FILL,
                              jc="center" if c_i in (0, 4) else "left", sz=20))
    tbl.append(tr_hdr)

    for r in rows_data:
        tr = OxmlElement("w:tr")
        trPr = OxmlElement("w:trPr")
        trPr.append(OxmlElement("w:cantSplit"))
        tr.append(trPr)
        for c_i, val in enumerate(r):
            tr.append(make_tc(val, TEST_COL_WIDTHS[c_i], bold=(c_i in (0, 4)),
                              jc="center" if c_i in (0, 4) else "left", sz=19))
        tbl.append(tr)
    return tbl


def replace_body_range(body, start_el, end_el, new_elements):
    """Remove elements [start_el .. end_el) and insert new_elements right before end_el."""
    children = list(body.iterchildren())
    s_idx = children.index(start_el)
    e_idx = children.index(end_el)
    for el in children[s_idx:e_idx]:
        body.remove(el)
    for el in new_elements:
        end_el.addprevious(el)


def find_body_p_by_prefix(body, prefix, start_idx=0):
    children = list(body.iterchildren())
    for i in range(start_idx, len(children)):
        el = children[i]
        if isinstance(el, CT_P):
            txt = " ".join(Paragraph(el, None).text.split())
            if txt.startswith(prefix):
                return i, el
    raise ValueError(f"Body paragraph starting with {prefix!r} not found (start_idx={start_idx})")


def fix_commitment_and_terms_table(doc):
    # Fix P0036 ("Nguyễn Thanh Mỹ" -> "Nguyễn Tiến Đạt", idempotent on re-runs)
    replaced = False
    for p in doc.paragraphs:
        if "Nguyễn Thanh Mỹ" in p.text:
            for r in p.runs:
                if "Nguyễn Thanh Mỹ" in r.text:
                    r.text = r.text.replace("Nguyễn Thanh Mỹ", "Nguyễn Tiến Đạt")
                    replaced = True
            if not replaced:
                new_t = p.text.replace("Nguyễn Thanh Mỹ", "Nguyễn Tiến Đạt")
                for child in list(p._p):
                    if child.tag != qn("w:pPr"):
                        p._p.remove(child)
                add_run(p._p, new_t, sz=28)
                replaced = True
        elif "xin cam kết" in p.text and "Nguyễn Tiến Đạt" in p.text:
            replaced = True
    if not replaced:
        raise ValueError("Commitment paragraph with 'Nguyễn Thanh Mỹ' or 'Nguyễn Tiến Đạt' not found")

    # Replace T01 (Thuật ngữ) matching Image 1: DANH SÁCH THUẬT NGỮ & TỪ VIẾT TẮT
    body = doc.element.body
    _, p_terms = find_body_p_by_prefix(body, "DANH SÁCH THUẬT NGỮ")
    for child in list(p_terms):
        if child.tag != qn("w:pPr"):
            p_terms.remove(child)
    add_run(p_terms, "DANH SÁCH THUẬT NGỮ & TỪ VIẾT TẮT", bold=True, sz=28, font_name="Times New Roman")

    children = list(body.iterchildren())
    t_terms_idx = children.index(p_terms) + 1
    while t_terms_idx < len(children) and not isinstance(children[t_terms_idx], CT_Tbl):
        t_terms_idx += 1
    old_t01 = children[t_terms_idx]

    terms_data = [
        ("1", "Java Web MVC", "Mô hình phân tách Model – View (JSP) – Controller (Servlet)"),
        ("2", "Jakarta EE 10 / Servlet 6.0", "Nền tảng Servlet, WebFilter và JSP 3.1 / JSTL 3.0 chạy trên Tomcat 10.1+"),
        ("3", "DAO & HikariCP 5.1.0", "Lớp truy cập CSDL SQL Server qua PreparedStatement & Connection Pool"),
        ("4", "PBKDF2WithHmacSHA256", "Thuật toán băm mật khẩu 210.000 vòng lặp kèm Salt 16 byte ngẫu nhiên"),
        ("5", "CSRF / XSS Filter", "Chuỗi bộ lọc bảo vệ token POST (CSRFFilter) và lọc mã độc đầu vào (XSSFilter)"),
        ("6", "ACID Transaction", "Giao dịch nguyên tử setAutoCommit(false) bảo vệ tồn kho và Voucher trong OrderDAO"),
        ("7", "VietQR", "Chuẩn QR chuyển khoản liên ngân hàng phục vụ đối soát công nợ (/customer/debt)"),
        ("8", "OpenXML (.DOCX)", "Định dạng hóa đơn Word ISO/IEC 29500 sinh thuần bằng Java ZipOutputStream"),
        ("9", "PnL (Profit & Loss)", "Báo cáo Doanh thu (bán hàng + căng cước), Giá vốn COGS và Lợi nhuận ròng"),
        ("10", "34 Tỉnh / 3.321 Xã", "Danh mục địa giới hành chính Việt Nam áp dụng từ 01/07/2025 (ProvinceService)"),
    ]
    new_t01 = OxmlElement("w:tbl")
    style_table_borders_and_layout(new_t01, sum(TERM_COL_WIDTHS), TERM_COL_WIDTHS, ind_val=280)
    tr_h = OxmlElement("w:tr")
    trPr = OxmlElement("w:trPr")
    trPr.append(OxmlElement("w:cantSplit"))
    trPr.append(OxmlElement("w:tblHeader"))
    tr_h.append(trPr)
    for c_i, h in enumerate(("STT", "THUẬT NGỮ", "MÔ TẢ")):
        tr_h.append(make_tc(h, TERM_COL_WIDTHS[c_i], bold=True, fill=HOUSE_HEADER_FILL, jc="center" if c_i == 0 else "left", sz=20))
    new_t01.append(tr_h)
    for stt, term, desc in terms_data:
        tr = OxmlElement("w:tr")
        trPr = OxmlElement("w:trPr")
        trPr.append(OxmlElement("w:cantSplit"))
        tr.append(trPr)
        tr.append(make_tc(stt, TERM_COL_WIDTHS[0], jc="center", sz=20))
        tr.append(make_tc(term, TERM_COL_WIDTHS[1], bold=True, sz=20))
        tr.append(make_tc(desc, TERM_COL_WIDTHS[2], sz=20))
        new_t01.append(tr)

    old_t01.addprevious(new_t01)
    body.remove(old_t01)


def rebuild_chapter_1(doc):
    body = doc.element.body
    i1, p_ch1 = find_body_p_by_prefix(body, "CHƯƠNG I:")
    _, p_ch2 = find_body_p_by_prefix(body, "CHƯƠNG II:", start_idx=i1 + 1)

    def b1(seg):
        return make_bullet_p(seg, symbol="-", ind_left=720, hanging=280)

    def b2(seg):
        return make_bullet_p(seg, symbol="+", ind_left=1040, hanging=280)

    elems = [
        make_h1_p("CHƯƠNG I: CƠ SỞ LÝ THUYẾT"),
        make_body_p(
            "Chương I trình bày có hệ thống nền tảng lý thuyết, kiến trúc phần mềm và bộ công nghệ cốt lõi "
            "được lựa chọn để phân tích, thiết kế và phát triển Website Badminton Shop: mô hình mạng Client – Server, "
            "ngôn ngữ JavaScript (ES6+) kết hợp Java 21 / JSP – JSTL 3.0, mẫu kiến trúc MVC nhiều lớp, "
            "Jakarta EE Servlet 6.0 cùng chuỗi 8 WebFilter bảo mật và Hệ quản trị CSDL SQL Server 2022 với HikariCP."
        ),
        make_h2_p("1. MÔ HÌNH CÔNG NGHỆ CLIENT – SERVER VÀ GIAO THỨC HTTP"),
    ]
    replace_body_range(body, p_ch1, p_ch2, elems)

    # Hình 1: đặt ngay dưới tiêu đề mục 1, theo đúng bố cục giáo trình (Lý thuyết + Áp dụng)
    build_image_and_caption(doc, p_ch2, "docs/Báo Cáo/figures/hinh_01_client_server.png",
                            "Hình 1: Mô hình lý thuyết Client – Server và kiến trúc 3 tầng Website Badminton Shop",
                            width_in=5.65, max_h=3.65, cap_after=45)

    for el in [
        b1([("Khái niệm: ", True), ("Client – Server là mô hình mạng máy tính gồm hai thành phần chính: máy khách (Client) và máy chủ (Server). Máy chủ đóng vai trò lưu trữ tài nguyên, thực thi nghiệp vụ và cung cấp dịch vụ theo yêu cầu từ máy khách; máy khách (máy tính xách tay, điện thoại thông minh, máy tính để bàn qua trình duyệt web) gửi HTTP/HTTPS Request qua Internet tới máy chủ để nhận HTML, JSON hoặc tệp tài liệu phản hồi.", False)]),
        b1([("Điểm mạnh:", True)]),
        b2("Khả năng kiểm soát tập trung hiệu quả: Toàn bộ quy tắc nghiệp vụ, giá bán, tồn kho và phân quyền được kiểm thực thống nhất tại máy chủ."),
        b2("Dữ liệu được bảo mật tối ưu: Thông tin khách hàng, mật khẩu băm và giao dịch được bảo vệ tại tầng Server & CSDL thay vì phơi bày ở trình duyệt."),
        b2("Khả năng mở rộng linh hoạt, dễ dàng thích nghi với nhu cầu tăng trưởng lượng truy cập hoặc nâng cấp phần cứng theo từng tầng."),
        b2("Hoạt động đồng nhất, đa nền tảng qua trình duyệt web chuẩn HTTP/HTTPS mà không phụ thuộc hệ điều hành người dùng."),
        b1([("Điểm yếu:", True)]),
        b2("Dễ gặp tình trạng tắc nghẽn lưu lượng (bottleneck) khi có nhiều yêu cầu đồng thời dồn về một máy chủ chưa tối ưu."),
        b2("Chi phí đầu tư hạ tầng máy chủ, băng thông và vận hành cao hơn mô hình ứng dụng đơn lẻ."),
        b2("Yêu cầu giám sát, sao lưu và bảo trì thường xuyên để bảo đảm dịch vụ trực tuyến ổn định liên tục."),
        b2("Hoạt động của phía Client phụ thuộc trực tiếp vào độ sẵn sàng của mạng Internet và tài nguyên máy chủ."),
        b1([("Áp dụng trong Website Badminton Shop: ", True), ("Hệ thống phân tách ba tầng vật lý rõ rệt: Tầng Client (143 tệp JSP kết hợp ES6 Fetch AJAX hiển thị song song giao diện V1/V2), Tầng Application Server (Apache Tomcat 10.1+, chuỗi 9 Jakarta @WebFilter + XSSRequestWrapper, 65 Servlets gồm 22 Admin hoạt động + 5 stub chuyển hướng và 16 Services), và Tầng Database Server (SQL Server 2022 – BadmintonShopDB, TCP localhost:51173 với 33 bảng chuẩn 3NF).", False)]),

        make_h2_p("2. NGÔN NGỮ JAVASCRIPT (ES6+) VÀ NỀN TẢNG JAVA 21 / JSP – JSTL 3.0"),
        make_body_p(
            "Để bảo đảm đồng thời trải nghiệm tương tác mượt mà phía trình duyệt và hiệu năng xử lý nghiệp vụ chặt chẽ phía máy chủ, "
            "Website Badminton Shop kết hợp JavaScript chuẩn ES6+ ở Client với Java 21 LTS và JSP/JSTL 3.0 ở Server."
        ),
        b1([("Giới thiệu và khái niệm JavaScript: ", True), ("JavaScript được phát triển bởi Brendan Eich tại Netscape (ban đầu mang tên Mocha, sau đổi thành LiveScript và chính thức là JavaScript), được chuẩn hóa quốc tế theo đặc tả ECMAScript (từ ES2 năm 1998, ES3 năm 1999 đến bước ngoặt ES6/ES2015 trở về sau). Đây là ngôn ngữ lập trình động, hỗ trợ lập trình hướng đối tượng (Prototype/Class ES6+) và lập trình hướng sự kiện, thực thi thông dịch ngay trên trình duyệt để cập nhật DOM và giao tiếp bất đồng bộ.", False)]),
        b1([("Ưu điểm của JavaScript:", True)]),
        b2("Cú pháp linh hoạt, dễ học và dễ tiếp cận đối với lập trình viên phát triển giao diện web."),
        b2("Lỗi cú pháp và trạng thái DOM/Network dễ phát hiện, theo dõi và sửa chữa trực tiếp trên Browser DevTools."),
        b2("Hoạt động đa nền tảng, tương thích rộng khắp trên mọi trình duyệt máy tính và thiết bị di động hiện đại."),
        b2("Giúp website trở nên tương tác sinh động hơn: cập nhật giỏ hàng tức thời, lọc sản phẩm, chọn địa chỉ 3 cấp và xem trước biểu đồ không cần tải lại toàn trang."),
        b1([("Nhược điểm của JavaScript:", True)]),
        b2("Mã nguồn thực thi phía Client có thể bị người dùng kiểm tra hoặc chỉnh sửa tham số DOM/Request."),
        b2("Có nguy cơ bị khai thác chèn mã độc phía trình duyệt (XSS) nếu dữ liệu hiển thị không được thoát ký tự an toàn và thiếu chính sách CSP."),
        b2("Hành vi một số API trình duyệt có thể khác biệt nhỏ giữa các trình duyệt hoặc thiết bị cũ."),
        b1([("Triển khai thực tế trong Website Badminton Shop:", True)]),
        b2([("Phía Client (ES6+ Modules tại src/main/webapp/assets/js/): ", True), ("Xây dựng lớp CartManager (cart-manager.js) lưu trữ và đồng bộ giỏ hàng bằng localStorage; AppError & ErrorHandler (app-error.js) chuẩn hóa bắt lỗi tập trung; VietnamAddress (vietnam-address.js) chọn địa chính 34 tỉnh/thành – 3.321 xã/phường; v1-interactions.js (showToast, updateNavbarCartBadge); cyber-v2-revolution.js (CyberAudio, CyberToast cho giao diện V2) và dashboard_v2_react.js (ReactAdminApp dùng Hook useState, useEffect, useRef, useMemo).", False)]),
        b2([("Phía Server (Java 21 LTS & JSP / JSTL 3.0): ", True), ("Biên dịch bằng JDK 21 với Jakarta Servlet API 6.0.0, JSP API 3.1.0 và JSTL 3.0.1; toàn bộ 143 tệp JSP kết hợp Expression Language (EL) và thẻ chuẩn JSTL render HTML an toàn từ dữ liệu Server trước khi trao quyền tương tác cho các mô-đun JavaScript.", False)]),

        make_h2_p("3. MÔ HÌNH MVC VÀ KIẾN TRÚC JAVA WEB MVC NHIỀU LỚP"),
        b1([("Khái niệm MVC: ", True), ("MVC là viết tắt của cụm từ “Model – View – Controller”. Đây là mẫu kiến trúc phần mềm kinh điển giúp tách biệt ứng dụng thành ba thành phần độc lập về dữ liệu, giao diện hiển thị và luồng điều phối, từ đó kiểm soát tốt độ phức tạp của các hệ thống web lớn.", False)]),
    ]:
        p_ch2.addprevious(el)

    build_image_and_caption(doc, p_ch2, "docs/Báo Cáo/figures/hinh_02_java_servlet_mvc.png",
                            "Hình 2: Mô hình lý thuyết MVC và Kiến trúc Java Web MVC nhiều lớp – Badminton Shop",
                            width_in=5.65, max_h=3.65, cap_after=45)

    for el in [
        b1([("Ba thành phần cốt lõi trong mô hình MVC:", True)]),
        b2([("Model: ", True), ("Thành phần đóng gói cấu trúc dữ liệu, trạng thái nghiệp vụ và là cầu nối trực tiếp với cơ sở dữ liệu; mọi quy tắc tính giá, tồn kho, khuyến mãi đều do tầng Model kiểm soát.", False)]),
        b2([("View: ", True), ("Phần giao diện dành cho người dùng cuối (HTML5/CSS3/JSP/JSTL), chịu trách nhiệm định dạng và trình bày dữ liệu nhận từ Model/Controller lên trình duyệt.", False)]),
        b2([("Controller: ", True), ("Bộ điều khiển tiếp nhận mọi yêu cầu từ người dùng qua URL hoặc form submit, kiểm thực đầu vào, gọi tầng Model xử lý và quyết định View nào sẽ được hiển thị.", False)]),
        b1([("Luồng xử lý trong MVC:", True)]),
        b2("Bước 1 – Tiếp nhận: Khi Client gửi HTTP Request đến Server, Controller chặn lọc theo URL mapping để xác định hành động yêu cầu."),
        b2("Bước 2 – Xử lý Model: Controller kiểm thực tham số đầu vào và giao tiếp với tầng Model (Service/DAO) để truy vấn hoặc cập nhật dữ liệu trong CSDL."),
        b2("Bước 3 – Kết xuất View: Controller đính kèm dữ liệu kết quả vào request/session và chuyển tiếp (forward hoặc mẫu PRG Post-Redirect-Get) tới View để trả giao diện về trình duyệt."),
        b1([("Ưu điểm và Nhược điểm của MVC:", True)]),
        b2("Ưu điểm: Phân tách trách nhiệm minh bạch, dễ bảo trì/nâng cấp, hỗ trợ làm việc song song giữa Frontend (View) và Backend (Controller/Model) và tái sử dụng mã nguồn cao."),
        b2("Nhược điểm: Tăng số lượng lớp và tệp tin cho các tác vụ nhỏ; đòi hỏi kỷ luật kiến trúc chặt chẽ để tránh viết lẫn truy vấn SQL hoặc logic nghiệp vụ vào Controller/JSP."),
        b1([("Mở rộng Java Web MVC nhiều lớp trong Website Badminton Shop: ", True), ("Hệ thống mở rộng MVC truyền thống thành kiến trúc nhiều lớp gồm View (143 JSP phiên bản kép *_v1.jsp/*_v2.jsp qua ViewResolver), Controller (65 @WebServlet: 22 Admin /admin/* hoạt động + 5 stub chuyển hướng và 38 Client/Public/Kỹ thuật viên), Service (16 lớp nghiệp vụ như OrderService, ProductService, UserService, LoyaltyService, ProvinceService, DocxInvoiceService), DAO (24 lớp truy vấn PreparedStatement tham số hóa) và Domain Models (POJO).", False)]),

        make_h2_p("4. JAKARTA EE SERVLET 6.0, CHUỖI 9 BỘ LỌC @WEBFILTER & BẢO MẬT"),
        b1([("Vòng đời chuẩn Jakarta Servlet 6.0 trên Tomcat 10.1: ", True), ("Mỗi Servlet đi qua 3 pha init(ServletConfig) -> service(req, resp) điều phối doGet()/doPost() đa luồng -> destroy() thu hồi tài nguyên khi dừng container.", False)]),
        b1([("Chuỗi 9 Bộ lọc @WebFilter (+ XSSRequestWrapper) bảo mật tiền kiểm mọi HTTP Request:", True)]),
        b2("EncodingFilter & Utf8Filter (ép chuẩn UTF-8 hai chiều) và RequestTracingFilter (gắn X-Request-ID phục vụ truy vết log)."),
        b2("SecurityFilter (ngăn Path Traversal/Null-byte, chèn các HTTP Security Headers như CSP, X-Frame-Options: SAMEORIGIN, X-Content-Type-Options: nosniff, Referrer-Policy, HSTS)."),
        b2("RateLimitFilter (giới hạn tần suất bằng ConcurrentHashMap theo IP: 15 lần /login, 6 lần /register mỗi phút/IP) & CSRFFilter (xác thực csrfToken trong HttpSession trên các phương thức thay đổi trạng thái)."),
        b2("XSSFilter (bọc HttpServletRequest qua XSSRequestWrapper), AuthFilter (khóa /admin/* và đồng bộ VaiTro từ CSDL mỗi 60 giây) & VersionRoutingFilter (định tuyến giao diện /, /v1/*, /v2/*)."),
    ]:
        p_ch2.addprevious(el)

    build_image_and_caption(doc, p_ch2, "docs/Báo Cáo/figures/hinh_03_jakarta_ee_lifecycle.png",
                            "Hình 3: Vòng đời Jakarta Servlet và Chuỗi 8 Bộ lọc bảo mật WebFilter",
                            width_in=5.55, max_h=3.45, cap_after=45)

    for el in [
        b1([("Bảo mật xác thực, đối soát VietQR & xuất hóa đơn OpenXML:", True)]),
        b2("Mã hóa mật khẩu chuẩn OWASP (PasswordUtil): Băm bằng PBKDF2WithHmacSHA256 với 210.000 vòng lặp, Salt 16 byte SecureRandom (32 ký tự hex) và so khớp hằng thời gian MessageDigest.isEqual; tự động nâng cấp mật khẩu cũ khi đăng nhập."),
        b2("Cổng công nợ & đối soát VietQR (/customer/debt & /admin/payments): Tự động liệt kê đơn hàng và phiếu đan vợt chưa đối soát, sinh mã QR VietQR đúng số tiền và cập nhật tất toán ngay khi Admin phê duyệt."),
        b2("Xuất hóa đơn .DOCX (DocxInvoiceService): Tạo tệp Word chuẩn OpenXML (ISO/IEC 29500) trực tiếp qua Java ZipOutputStream, tích hợp chữ ký băm SHA-256."),

        make_h2_p("5. HỆ QUẢN TRỊ CƠ SỞ DỮ LIỆU: SQL SERVER 2022 & HIKARICP 5.1.0"),
        b1([("Khái niệm Hệ quản trị CSDL quan hệ (RDBMS) & Microsoft SQL Server 2022: ", True), ("Hệ quản trị cơ sở dữ liệu quan hệ (RDBMS) tổ chức dữ liệu dưới dạng các bảng gồm hàng và cột liên kết chặt chẽ thông qua khóa chính (Primary Key), khóa ngoại (Foreign Key) và ràng buộc toàn vẹn chuẩn 3NF, vận hành theo mô hình Client – Server thông qua ngôn ngữ truy vấn SQL/T-SQL. Website Badminton Shop sử dụng Microsoft SQL Server 2022 (BadmintonShopDB, cổng TCP localhost:51173, driver mssql-jdbc 13.4.0.jre11) làm nền tảng lưu trữ dữ liệu tập trung.", False)]),
        b1([("Ưu điểm của SQL Server 2022:", True)]),
        b2("Toàn vẹn giao dịch ACID nghiêm ngặt: Đáp ứng đầy đủ Atomicity, Consistency, Isolation, Durability cùng cơ chế khóa (Locking) giúp tránh bán âm tồn kho khi nhiều khách đặt hàng đồng thời."),
        b2("Hiệu năng cao và đa tính năng: Bộ tối ưu truy vấn mạnh mẽ hỗ trợ đầy đủ 22 Chỉ mục (Index), Trigger, View, Stored Procedure và kiểu dữ liệu NVARCHAR lưu tiếng Việt Unicode chuẩn xác."),
        b2("Bảo mật cao và kiểm toán rõ ràng: Hỗ trợ xác thực Windows Integrated Security / SQL Authentication và phân quyền chặt chẽ từng đối tượng dữ liệu."),
        b2("Công cụ quản trị thân thiện (SSMS): Thuận tiện sao lưu, khôi phục, theo dõi truy vấn chậm và kiểm soát deadlock trong quá trình vận hành."),
        b1([("Nhược điểm của SQL Server 2022:", True)]),
        b2("Tiêu tốn tài nguyên RAM/CPU máy chủ cao hơn so với một số hệ quản trị mã nguồn mở nhẹ khi triển khai quy mô nhỏ."),
        b2("Chi phí bản quyền thương mại cho phiên bản doanh nghiệp cao nếu hệ thống mở rộng vượt giới hạn bản miễn phí/Express."),
        b2("Việc mở – đóng kết nối TCP trực tiếp trên từng HTTP Request sẽ làm tăng độ trễ lớn nếu không đi kèm lớp Connection Pooling."),
    ]:
        p_ch2.addprevious(el)

    build_image_and_caption(doc, p_ch2, "docs/Báo Cáo/figures/hinh_04_hikaricp_sqlserver.png",
                            "Hình 4: Kiến trúc Connection Pool HikariCP 5.1.0 và Giao dịch ACID trên SQL Server 2022",
                            width_in=5.55, max_h=3.45, cap_after=45)

    for el in [
        b1([("Khắc phục nhược điểm & triển khai thực tế trong Website Badminton Shop:", True)]),
        b2("Kết nối qua bể HikariCP 5.1.0 (DBConnection): Khởi tạo singleton HikariDataSource (BadmintonShop-HikariPool) với minimumIdle = 3, maximumPoolSize = 15, connectionTimeout = 10.000 ms, idleTimeout = 5 phút, maxLifetime = 30 phút và leakDetectionThreshold = 60.000 ms để tái sử dụng kết nối và triệt tiêu độ trễ khởi tạo TCP."),
        b2("Thiết kế lược đồ chuẩn 3NF & giao dịch nguyên tử: CSDL BadmintonShopDB gồm 33 bảng chuẩn 3NF, 22 chỉ mục, 2 Trigger, 2 View và 2 Stored Procedure; nghiệp vụ đặt hàng OrderDAO.placeOrder() chạy trong conn.setAutoCommit(false) để trừ tồn kho có điều kiện (WHERE SoLuongTon >= ?), trừ lượt Voucher và ghi nhận đơn hàng – thanh toán nguyên tử (commit/rollback an toàn 100%)."),
        make_sect_break_p(),
    ]:
        p_ch2.addprevious(el)


def rebuild_chapter_2_section_3(doc):
    body = doc.element.body
    _, p_ch2 = find_body_p_by_prefix(body, "CHƯƠNG II:")
    # Strip any spurious sectPr between Ch2 start and Mục 3 so 2.4 -> 3 flows smoothly
    i_m3, p_m3 = find_body_p_by_prefix(body, "THIẾT KẾ GIAO DIỆN VÀ ĐẶC TẢ", start_idx=body.index(p_ch2))
    children = list(body.iterchildren())
    for idx in range(body.index(p_ch2), i_m3):
        el = children[idx]
        if isinstance(el, CT_P):
            pPr = el.find(qn("w:pPr"))
            if pPr is not None and pPr.find(qn("w:sectPr")) is not None:
                if not Paragraph(el, doc).text.strip():
                    body.remove(el)
                else:
                    for sp in pPr.findall(qn("w:sectPr")):
                        pPr.remove(sp)

    # Re-find anchors
    _, p_m3 = find_body_p_by_prefix(body, "THIẾT KẾ GIAO DIỆN VÀ ĐẶC TẢ", start_idx=body.index(p_ch2))
    _, p_ch3 = find_body_p_by_prefix(body, "CHƯƠNG III:", start_idx=body.index(p_m3))

    ui_specs = [
        (
            "Trang chủ (Home – V1/V2)",
            "docs/Báo Cáo/figures/hinh_31_ui_home.png",
            "Hình 31: Giao diện Trang chủ Website Badminton Shop (home_v1.jsp / home_v2.jsp)",
            "Bảng 35: Đặc tả giao diện Trang chủ",
            "Màn hình chính giới thiệu sản phẩm vợt thực chiến, Banner CMS, Flash Sale và bộ chuyển đổi V1/V2",
            "Guest, Customer, Admin (qua HomeServlet: /home hoặc /)",
            [
                ("Header điều hướng", "Link / Dropdown", "Chuyển đến Cửa hàng, So sánh 4 vợt, Đặt lịch Căng cước, Công nợ VietQR và Đăng nhập/Đăng ký"),
                ("Chuyển phiên bản V1/V2", "Button Toggle", "Gọi VersionRoutingFilter (/v1, /v2 hoặc ?site_version=v1/v2) đổi giao diện Sáng / Dark Cyber"),
                ("Banner & Flash Sale", "Carousel + Card", "Nạp Banner active từ BannerDAO và mã giảm giá Flash Sale từ DiscountDAO"),
                ("Danh mục 5 thương hiệu", "Grid Link", "Liên kết nhanh 5 hãng vợt: Yonex, Victor, Li-Ning, Mizuno, Apacs"),
                ("Danh sách Vợt nổi bật", "Product Cards", "Hiển thị tên, hãng, thông số trọng lượng/độ cứng, giá VNĐ và nút Thêm giỏ / So sánh"),
            ],
        ),
        (
            "Cửa hàng & Bộ lọc đa chiều (Products)",
            "docs/Báo Cáo/figures/hinh_32_ui_products.png",
            "Hình 32: Giao diện Danh sách Sản phẩm & Bộ lọc đa chiều (product_list_v1/v2.jsp)",
            "Bảng 36: Đặc tả giao diện Danh sách Sản phẩm & Bộ lọc",
            "Hiển thị 100+ sản phẩm vợt cầu lông với bộ lọc thương hiệu, lối chơi, khoảng giá và sắp xếp",
            "Guest, Customer (qua ProductListServlet: /products)",
            [
                ("Bộ lọc Hãng & Danh mục", "Checkbox / Link", "Lọc SAN_PHAM theo DANH_MUC / ThuongHieu (Yonex, Victor, Li-Ning, Mizuno, Apacs)"),
                ("Khoảng giá min/max", "Slider & Input", "Đọc ngưỡng giá Min–Max thực tế từ ProductDAO.getMinMaxProductPrice() để lọc chính xác"),
                ("Sắp xếp & Phân trang", "Select / Pager", "Sắp xếp theo giá tăng/giảm, mới nhất và phân trang kết hợp OUTER APPLY ảnh đại diện"),
                ("Thao tác nhanh trên thẻ", "Action Buttons", "Hỗ trợ Thêm vào Giỏ hàng (/cart), Yêu thích (/wishlist) và So sánh tối đa 4 vợt (/compare/add)"),
            ],
        ),
        (
            "Chi tiết Sản phẩm & Đánh giá (Product Detail)",
            "docs/Báo Cáo/figures/hinh_33_ui_product_detail.png",
            "Hình 33: Giao diện Chi tiết Sản phẩm & Đánh giá (product_detail_v1/v2.jsp)",
            "Bảng 37: Đặc tả giao diện Chi tiết Sản phẩm",
            "Trình bày ảnh vợt, thông số kỹ thuật thực chiến, tồn kho, mô tả và danh sách đánh giá sao",
            "Guest xem thông số; Customer đăng nhập để gửi đánh giá (ProductDetailServlet, ReviewServlet)",
            [
                ("Thư viện ảnh vợt", "Gallery Viewer", "Hiển thị ảnh chính và các ảnh phụ từ bảng HINH_ANH_SAN_PHAM"),
                ("Bảng thông số thực chiến", "Spec Table", "Hiển thị DoCung, TrongLuong, ChatLieu, LoaiVot, DacTinhThucChien và SoLuongTon"),
                ("Nút Mua / So sánh / Lưu", "Form POST + CSRF", "Đặt số lượng mua hợp lệ trong giới hạn tồn kho hoặc đưa vào danh sách so sánh 4 vợt"),
                ("Khối Đánh giá sao", "Rating & Comment", "Customer chấm điểm 1–5 sao & bình luận lưu vào DANH_GIA qua ReviewServlet"),
            ],
        ),
        (
            "So sánh 4 Vợt & AI Badminton Copilot",
            "docs/Báo Cáo/figures/hinh_34_ui_compare.png",
            "Hình 34: Giao diện So sánh tối đa 4 vợt & AI Copilot (compare_v1/v2.jsp)",
            "Bảng 38: Đặc tả giao diện So sánh Vợt & AI Copilot",
            "Đối chiếu trực tiếp tối đa 4 cây vợt cùng lúc và trò chuyện với Trợ lý AI tư vấn chọn vợt",
            "Guest, Customer (/compare, /compare/add, /compare/remove, /api/ai-copilot)",
            [
                ("Bảng đối chiếu 4 cột", "Comparison Matrix", "Kiểm soát giới hạn MAX_COMPARE_ITEMS = 4 trong HttpSession của CompareServlet"),
                ("Chọn nhanh sản phẩm", "Dropdown Quick-Add", "Nạp toàn bộ danh sách sản phẩm từ ProductDAO để thêm/bớt cây vợt cần đối chiếu"),
                ("Hộp thoại AI Copilot", "Chat Widget (AJAX)", "Gửi câu hỏi tới AICopilotServlet (/api/ai-copilot) truy vấn gợi ý vợt & mức căng phù hợp"),
            ],
        ),
        (
            "Giỏ hàng Đồng bộ 1-1 (Cart)",
            "docs/Báo Cáo/figures/hinh_35_ui_cart.png",
            "Hình 35: Giao diện Giỏ hàng 1-1 & Tóm tắt đơn hàng (cart_v1/v2.jsp)",
            "Bảng 39: Đặc tả giao diện Giỏ hàng",
            "Quản lý chi tiết sản phẩm dự kiến mua đồng bộ giữa HttpSession và bảng GIO_HANG / CHI_TIET_GIO_HANG",
            "Guest (Session) & Customer (SQL Server 1-1) qua CartServlet (/cart)",
            [
                ("Bảng mặt hàng giỏ", "Editable Line Items", "Điều chỉnh số lượng (+/-), tự động kiểm tra tồn kho SoLuongTon và xóa từng mục"),
                ("Khối Tóm tắt tài chính", "Summary Panel", "Tính toán tổng tiền bằng java.math.BigDecimal tránh sai số dấu phẩy động"),
                ("Điều hướng Checkout", "Primary CTA Button", "Chuyển sang GET /checkout (yêu cầu đăng nhập tài khoản Customer hợp lệ)"),
            ],
        ),
        (
            "Đặt hàng ACID & Địa giới 34 Tỉnh/Thành (Checkout)",
            "docs/Báo Cáo/figures/hinh_36_ui_checkout.png",
            "Hình 36: Giao diện Đặt hàng ACID, Voucher & 34 Tỉnh/Thành (checkout_v1/v2.jsp)",
            "Bảng 40: Đặc tả giao diện Thanh toán & Đặt hàng",
            "Thu thập địa chỉ 2 cấp (34 tỉnh / 3.321 xã), áp dụng Voucher, chống Submit đúp và tạo đơn ACID",
            "Customer đã đăng nhập qua CheckoutServlet (/checkout)",
            [
                ("Chọn 34 Tỉnh / 3.321 Xã", "Cascading Select", "Nạp dữ liệu hành chính hiệu lực từ 01/07/2025 qua ProvinceService & ProvinceApiServlet"),
                ("Áp dụng Voucher", "Input + Validate", "Kiểm tra điều kiện DonToiThieu, hạn dùng và SoLuongDung trong MA_GIAM_GIA"),
                ("Phương thức Thanh toán", "Radio Selection", "Hỗ trợ Chuyển khoản VietQR hoặc COD (Thanh toán khi nhận hàng)"),
                ("Bảo vệ Submit đúp", "Hidden Token + Lock", "Kết hợp csrfToken, checkoutToken (UUID) và synchronized(session) trong CheckoutServlet"),
            ],
        ),
        (
            "Cổng Công nợ Khách hàng & VietQR (Customer Debt)",
            "docs/Báo Cáo/figures/hinh_37_ui_debt.png",
            "Hình 37: Giao diện Cổng Quản lý Công nợ & VietQR (debt_v1/v2.jsp)",
            "Bảng 41: Đặc tả giao diện Cổng Quản lý Công nợ VietQR",
            "Theo dõi các đơn hàng / phiếu đan vợt chưa thanh toán, quét mã VietQR và tải hóa đơn .DOCX",
            "Customer đã đăng nhập qua CustomerDebtServlet (/customer/debt)",
            [
                ("Danh sách đơn còn nợ", "Unpaid Orders Table", "Lọc DON_HANG chưa hủy & chưa thanh toán kèm chi tiết sản phẩm/phiếu căng cước"),
                ("Thẻ mã QR VietQR", "QR Payment Card", "Sinh thông tin chuyển khoản chính xác số tiền và mã đơn để khách xác nhận đã chuyển"),
                ("Lịch sử đã đối soát & .DOCX", "Action Link", "Sau khi Admin duyệt tại /admin/payments, đơn chuyển sang Đã thanh toán và cho tải .DOCX"),
            ],
        ),
        (
            "Đặt lịch Căng cước & Bàn làm việc Kỹ thuật viên",
            "docs/Báo Cáo/figures/hinh_38_ui_stringing_workbench.png",
            "Hình 38: Giao diện Đặt lịch Căng cước & Bàn làm việc Kỹ thuật viên (stringing_booking & workbench)",
            "Bảng 42: Đặc tả giao diện Dịch vụ Căng cước & Bàn Kỹ thuật",
            "Khách hàng đặt lịch căng cước 8.0–14.0 kg; Admin vận hành quy trình máy điện tử Victor C-7032 Pro",
            "Customer (/stringing/booking); Admin qua isTechnicianOrAdmin() (/technician)",
            [
                ("Form Đặt lịch Căng cước", "Select + Number Input", "Chọn vợt, loại dây cước (BG65..Aerosonic), lực căng 8.0–14.0 kg, kiểu đan 2/4 nút/Haribito"),
                ("Bảng KPI Bàn Kỹ thuật", "4 Metric Cards", "Thống kê tức thời số phiếu Chờ KTV (TIEP_NHAN), Đang đan, Đan xong, Đã giao"),
                ("Cập nhật tiến độ & Bảo hành", "Action Workflow", "Cập nhật kg thực tế, thẩm định BAO_HANH_SAN_PHAM và bắn THONG_BAO về Khách & Admin"),
            ],
        ),
        (
            "Bảng điều khiển Quản trị & Báo cáo Tài chính PnL",
            "docs/Báo Cáo/figures/hinh_39_ui_admin_pnl.png",
            "Hình 39: Giao diện Quản trị & Báo cáo Tài chính PnL (dashboard & financial_pnl)",
            "Bảng 43: Đặc tả giao diện Quản trị Admin & Báo cáo PnL",
            "Kiểm soát toàn diện sản phẩm, đơn hàng State Machine, giá vốn COGS, đối soát VietQR & Audit Log",
            "Admin đã xác thực qua AuthFilter (/admin/dashboard, /admin/financial-pnl, /admin/*)",
            [
                ("Thanh điều hướng Admin Dashboard", "Sidebar Menu", "Truy cập 22 Admin Servlets hoạt động: Sản phẩm, Tồn kho, Đơn hàng, VietQR, Căng cước, CMS, Audit Log"),
                ("Thẻ KPI Doanh thu & Lợi nhuận", "Financial KPI Cards", "Tổng hợp productRevenue + stringingRevenue – totalCogs (PHIEU_NHAP_KHO) – chi phí vận hành"),
                ("Bảng Tồn kho & Đối soát VietQR", "Data Grid + Buttons", "Phê duyệt thanh toán VietQR, chuyển trạng thái đơn OrderStatus và theo dõi LOG_HE_THONG"),
            ],
        ),
        (
            "Đăng nhập & Đăng ký Xác thực >= 18 Tuổi",
            "docs/Báo Cáo/figures/hinh_40_ui_auth.png",
            "Hình 40: Giao diện Đăng nhập & Đăng ký xác thực >= 18 tuổi (login_v1/v2 & register_v1/v2)",
            "Bảng 44: Đặc tả giao diện Đăng nhập & Đăng ký",
            "Xác thực bằng Email/Username (PBKDF2), chống Brute-force và đăng ký tự động gắn CCCD -> MST",
            "Tất cả người dùng chưa đăng nhập (/login, /register)",
            [
                ("Ô Email / Username & Mật khẩu", "Validated Inputs", "Hỗ trợ đăng nhập đa định danh, kiểm tra khóa Brute-force qua LoginSecurityManager"),
                ("Kiểm tra độ tuổi >= 18", "Date + Server Rule", "LoginServlet & RegisterServlet xác thực NgaySinh >= 18 tuổi đối với khách hàng"),
                ("Trường CCCD & Mã số thuế", "Auto-Link Fields", "RegisterServlet tự động đồng bộ MaSoThue từ số CCCD theo chuẩn quản lý thuế cá nhân"),
            ],
        ),
    ]

    _, p_tkht = find_body_p_by_prefix(body, "THIẾT KẾ HỆ THỐNG", start_idx=body.index(p_ch2))
    nid_el = p_tkht.find(f".//{qn('w:numId')}")
    ch2_num_id = int(nid_el.get(qn("w:val"))) if nid_el is not None else 10

    replace_body_range(body, p_m3, p_ch3, [])

    p_m3_title = make_h2_p("THIẾT KẾ GIAO DIỆN VÀ ĐẶC TẢ", num_id=ch2_num_id)
    p_ch3.addprevious(p_m3_title)
    p_ch3.addprevious(make_body_p(
        "Hệ thống giao diện của Website Badminton Shop được thiết kế đồng bộ theo hai phong cách "
        "V1 (Light Corporate) và V2 (Cyber / Luxury Dark) thông qua bộ định tuyến thông minh ViewResolver "
        "bao phủ trọn vẹn 143/143 tệp JSP trong thư mục src/main/webapp/. Dưới đây là toàn bộ 16 cụm màn hình "
        "theo đúng cấu trúc giao diện và bảng đặc tả thành phần thực tế của hệ thống."
    ))

    for idx, item in enumerate(UI_SCREENS_DATA, 1):
        fig_num = 30 + idx
        img_rel = item["img_rel"]

        # --- TRANG 1: TIÊU ĐỀ + 1 HÌNH ẢNH FULLPAGE DUY NHẤT (HEADER -> FOOTER) + CAPTION ---
        p_ch3.addprevious(make_h3_p(item["title"], num_id=ch2_num_id, ilvl=1, page_break_before=True))
        build_image_and_caption(
            doc,
            p_ch3,
            img_rel,
            f"Hình {fig_num}: {item['img_cap']}",
            width_in=5.75,
            max_h=7.35,
            cap_after=6,
        )

        # --- TRANG 2: BẢNG ĐẶC TẢ TỔNG QUAN + BẢNG ĐẶC TẢ THÀNH PHẦN GIAO DIỆN ---
        p_ch3.addprevious(make_styled_p(
            style_val=None,
            segments=[(f"Đặc tả: Bảng {34 + idx}: {item['tbl_cap']}", True, False, "Times New Roman")],
            space_before=6,
            space_after=4,
            line=220,
            jc="left",
            sz=21,
            keep_next=True,
            page_break_before=True,
        ))
        p_ch3.addprevious(build_ui_spec_meta_table(
            item["screen_name"],
            item["screen_desc"],
            item["access_desc"],
        ))

        p_ch3.addprevious(make_styled_p(
            style_val=None,
            segments=[("Đặc tả giao diện", True, False, "Times New Roman")],
            space_before=6,
            space_after=4,
            line=220,
            jc="left",
            sz=21,
            keep_next=True,
        ))
        p_ch3.addprevious(build_ui_spec_components_table(
            item["components"],
        ))

    p_ch3.addprevious(make_sect_break_p())


def rebuild_chapter_3(doc):
    body = doc.element.body
    _, p_ch3 = find_body_p_by_prefix(body, "CHƯƠNG III:")
    _, p_ch4 = find_body_p_by_prefix(body, "CHƯƠNG IV:", start_idx=body.index(p_ch3))

    replace_body_range(body, p_ch3, p_ch4, [])

    p_ch4.addprevious(make_h1_p("CHƯƠNG III: TRIỂN KHAI MÃ NGUỒN"))
    p_ch4.addprevious(make_body_p(
        "Chương III trình bày chi tiết cấu trúc dự án Maven Java Web MVC (pom.xml: JDK 21, Jakarta Servlet 6.0.0, "
        "JSTL 3.0.1, HikariCP 5.1.0, mssql-jdbc 13.4.0.jre11), cấu hình kết nối cơ sở dữ liệu và mã nguồn thực tế "
        "của các phân hệ cốt lõi trong hệ thống Website Badminton Shop."
    ))

    p_ch4.addprevious(make_h2_p("1. CẤU TRÚC MÃ NGUỒN (MÔ HÌNH JAVA WEB MVC)"))
    p_ch4.addprevious(make_body_p(
        "Toàn bộ hệ thống gồm 65 Servlet (trong đó có 22 Admin Servlet hoạt động + 5 stub chuyển hướng), 9 Bộ lọc Jakarta @WebFilter "
        "(kèm lớp bao XSSRequestWrapper), 16 lớp Service nghiệp vụ, 24 lớp DAO truy xuất SQL Server, "
        "143 tệp giao diện JSP phân tách V1/V2 và 93 lớp kiểm thử JUnit Jupiter 5.10.2 (582 @Test):"
    ))
    tree_str = (
        "website badminton/\n"
        "├── pom.xml                                # Maven WAR, JDK 21, Jakarta 6.0, HikariCP, JUnit 5\n"
        "├── Database/database.sql                  # 33 Bảng 3NF, 22 Index, 2 Trigger, 2 View, 2 SP, 100 Vợt\n"
        "├── src/main/java/com/javaweb/\n"
        "│   ├── connect/DBConnection.java          # Singleton HikariDataSource (BadmintonShopPool)\n"
        "│   ├── constant/                          # OrderStatus State Machine, PaymentStatus\n"
        "│   ├── filter/ (9 @WebFilter + Wrapper)   # Encoding, Utf8, Security, RateLimit, CSRF, XSS, Auth, V1/V2\n"
        "│   ├── model/                             # NguoiDung, SanPham, DonHang, DichVuDanCuoc, BaoHanh\n"
        "│   ├── dao/ (24 DAOs)                     # ProductDAO, OrderDAO, UserDAO, DichVuDanCuocDAO...\n"
        "│   ├── service/ (16 Services)             # OrderService, ProductService, Province, DocxInvoice\n"
        "│   ├── controller/ & servlet/ (65)        # Home, Products, Compare, Cart, Checkout, 22 Admin...\n"
        "│   └── utils/                             # PasswordUtil (PBKDF2), ViewResolver, CSRFUtils...\n"
        "├── src/main/webapp/views/\n"
        "│   ├── client/ (*_v1.jsp, *_v2.jsp)       # Giao diện người dùng V1 Corporate & V2 Cyber\n"
        "│   ├── admin/ (*_v1.jsp, *_v2.jsp)        # Quản trị Admin Dashboard, Kho, PnL, Đối soát VietQR\n"
        "│   ├── technician/ & error/ & layout/     # Bàn Kỹ thuật viên (/technician) & 403/404/500\n"
        "└── src/test/java/com/javaweb/test/        # 93 lớp kiểm thử JUnit 5 (582 phương thức @Test)"
    )
    p_ch4.addprevious(make_code_tree_p(tree_str))

    def add_ch3_subblock(sub_heading, desc_steps, code_blocks, page_break=True, img_width=6.15, img_max_h=5.20):
        if sub_heading:
            p_ch4.addprevious(make_styled_p(
                style_val="4",
                segments=[(sub_heading, True)],
                ind_left=560,
                space_before=0 if page_break else 26,
                space_after=18,
                line=230,
                jc="left",
                keep_next=True,
                sz=24,
                page_break_before=page_break,
            ))
        p_ch4.addprevious(make_bullet_p([("Mô tả:", True)], symbol="-", ind_left=640, hanging=240, keep_next=True))
        for lvl_sym, txt in desc_steps:
            if lvl_sym == "+":
                p_ch4.addprevious(make_bullet_p(txt, symbol="+", ind_left=980, hanging=260, keep_next=True))
            else:
                p_ch4.addprevious(make_bullet_p(txt, symbol="•", ind_left=1340, hanging=240, keep_next=True))
        for src_label, img_path, img_cap in code_blocks:
            p_ch4.addprevious(make_bullet_p([(src_label, True)], symbol="-", ind_left=640, hanging=240, keep_next=True))
            build_image_and_caption(doc, p_ch4, img_path, img_cap, width_in=img_width, max_h=img_max_h, cap_after=24)

    p_ch4.addprevious(make_h2_p("2. KẾT NỐI SQL SERVER 2022 & TỐI ƯU TRUY VẤN DỮ LIỆU", page_break_before=True))
    add_ch3_subblock(
        "2.1. Quản lý vùng kết nối cơ sở dữ liệu dùng chung (HikariCP)",
        [
            ("+", "Khởi tạo vùng kết nối dùng chung (HikariDataSource – BadmintonShopPool) một lần duy nhất khi nạp lớp."),
            ("+", "Đọc thông số kết nối SQL Server 2022 từ biến môi trường hệ thống (DB_URL, DB_USER, DB_PASSWORD) kèm giá trị dự phòng an toàn."),
            ("•", "Duy trì tối thiểu 3 kết nối chờ sẵn, tối đa 15 kết nối đồng thời, tự phát hiện rò rỉ kết nối sau 60 giây."),
            ("•", "Cấp phát kết nối tái sử dụng cho toàn bộ 23 lớp truy xuất dữ liệu (DAO) và tự động thu hồi khi hoàn tất."),
        ],
        [
            (
                "Mã nguồn:",
                "docs/Báo Cáo/figures/code_db_hikaricp.png",
                "Hình 47: Mã nguồn cấu hình vùng kết nối cơ sở dữ liệu (DBConnection.java)",
            ),
        ],
        page_break=False,
        img_width=5.95,
        img_max_h=4.95,
    )
    add_ch3_subblock(
        "2.2. Tối ưu truy vấn sản phẩm chống lặp truy vấn ảnh (chống lỗi N+1)",
        [
            ("+", "Loại bỏ hoàn toàn tình trạng lặp lại hàng trăm câu truy vấn phụ để lấy ảnh đại diện cho từng sản phẩm."),
            ("+", "Gộp trực tiếp câu lệnh lấy ảnh đại diện ưu tiên ảnh chính vào cùng một truy vấn duy nhất trên bảng Sản phẩm."),
            ("•", "Đọc trọn vẹn thông tin vợt, tên danh mục và đường dẫn ảnh chỉ trong một lượt trao đổi với SQL Server."),
        ],
        [
            (
                "Mã nguồn:",
                "docs/Báo Cáo/figures/code_product_nplus1.png",
                "Hình 48: Mã nguồn truy vấn gộp ảnh đại diện chống lặp N+1 (ProductDAO.java)",
            ),
        ],
        page_break=True,
        img_width=6.15,
        img_max_h=5.25,
    )

    p_ch4.addprevious(make_h2_p("3. TRIỂN KHAI CÁC CHỨC NĂNG CHÍNH & BẢO MẬT", page_break_before=True))

    p_ch4.addprevious(make_h3_p("3.1. Đăng ký, Đăng nhập & Bảo mật hệ thống", page_break_before=False))
    add_ch3_subblock(
        "3.1.1. Đăng ký tài khoản mới (kiểm tra đủ 18 tuổi & đồng bộ mã số thuế)",
        [
            ("+", "Tiếp nhận họ tên, email, mật khẩu, ngày sinh, số căn cước công dân và địa chỉ từ biểu mẫu đăng ký."),
            ("+", "Kiểm tra người dùng phải từ đủ 18 tuổi trở lên trước khi cho phép khởi tạo tài khoản thành viên."),
            ("+", "Kiểm tra email chưa tồn tại trong cơ sở dữ liệu và tự động đồng bộ mã số thuế từ căn cước công dân."),
            ("•", "Tạo tài khoản vai trò Khách hàng, khởi tạo phiên làm việc an toàn và chuyển về trang chủ."),
        ],
        [
            (
                "Mã nguồn:",
                "docs/Báo Cáo/figures/code_register_age18.png",
                "Hình 49: Mã nguồn kiểm tra độ tuổi >= 18 và đăng ký tài khoản (RegisterServlet.java)",
            ),
        ],
        page_break=False,
        img_width=5.95,
        img_max_h=4.75,
    )
    add_ch3_subblock(
        "3.1.2. Mã hóa mật khẩu một chiều bằng muối ngẫu nhiên",
        [
            ("+", "Sinh chuỗi muối ngẫu nhiên 16 byte riêng biệt cho từng người dùng nhằm chống tấn công bảng tra mật khẩu."),
            ("+", "Áp dụng thuật toán băm một chiều chuẩn bảo mật cao qua 210.000 vòng lặp (khóa 256 bit)."),
            ("•", "Đóng gói và lưu trữ an toàn cả chuỗi muối lẫn chuỗi mật khẩu đã băm vào cơ sở dữ liệu."),
        ],
        [
            (
                "Mã nguồn:",
                "docs/Báo Cáo/figures/code_pbkdf2_hash.png",
                "Hình 50: Mã nguồn băm mật khẩu một chiều 210.000 vòng (PasswordUtil.java)",
            ),
        ],
    )
    add_ch3_subblock(
        "3.1.3. Đăng nhập tài khoản, chống dò mật khẩu & bảo vệ phiên",
        [
            ("+", "Nhận tên đăng nhập hoặc email cùng mật khẩu từ người dùng."),
            ("+", "Kiểm tra trạng thái khóa tạm thời nếu tài khoản vừa nhập sai mật khẩu quá nhiều lần liên tiếp."),
            ("+", "Kiểm tra điều kiện đủ 18 tuổi đối với khách hàng trước khi cấp quyền vào hệ thống."),
            ("•", "Hủy mã phiên cũ và cấp phát phiên làm việc mới nhằm ngăn chặn nguy cơ chiếm đoạt phiên."),
        ],
        [
            (
                "Mã nguồn:",
                "docs/Báo Cáo/figures/code_login_bruteforce.png",
                "Hình 51: Mã nguồn đăng nhập và khóa tạm thời chống dò mật khẩu (LoginServlet.java)",
            ),
        ],
    )
    add_ch3_subblock(
        "3.1.4. Kiểm tra mã bảo mật chống giả mạo yêu cầu từ trang web khác",
        [
            ("+", "Kiểm duyệt toàn bộ yêu cầu thay đổi dữ liệu (thêm, sửa, xóa) trước khi chuyển tới bộ xử lý chức năng."),
            ("+", "Cho phép bỏ qua kiểm tra đối với một số đường dẫn công khai được cấu hình rõ ràng."),
            ("•", "Đối chiếu mã xác thực ngẫu nhiên lưu trong phiên người dùng với mã gửi kèm biểu mẫu; từ chối ngay nếu không khớp."),
        ],
        [
            (
                "Mã nguồn:",
                "docs/Báo Cáo/figures/code_csrf_filter.png",
                "Hình 52: Mã nguồn bộ lọc chống giả mạo yêu cầu liên trang (CSRFFilter.java)",
            ),
        ],
    )

    p_ch4.addprevious(make_h3_p("3.2. Tìm kiếm Sản phẩm & Điều hướng Giao diện", page_break_before=True))
    add_ch3_subblock(
        "3.2.1. Tìm kiếm và lọc sản phẩm theo hãng, mức giá, lối chơi",
        [
            ("+", "Tiếp nhận các tiêu chí lọc từ người dùng gồm danh mục, thương hiệu, khoảng giá, lối chơi và kiểu sắp xếp."),
            ("+", "Truy vấn đồng bộ ngưỡng giá thấp nhất – cao nhất và danh sách sản phẩm khớp điều kiện theo từng trang."),
            ("•", "Truyền đầy đủ kết quả và tổng số trang sang giao diện hiển thị cửa hàng."),
        ],
        [
            (
                "Mã nguồn:",
                "docs/Báo Cáo/figures/code_product_filter.png",
                "Hình 53: Mã nguồn xử lý lọc đa tiêu chí và phân trang sản phẩm (ProductListServlet.java)",
            ),
        ],
        page_break=False,
        img_width=5.95,
        img_max_h=4.95,
    )
    add_ch3_subblock(
        "3.2.2. Chuyển đổi linh hoạt giữa hai giao diện Sáng / Tối",
        [
            ("+", "Đọc tùy chọn phiên bản giao diện hiện tại (Sáng v1 hoặc Tối v2) được lưu trong phiên và trình duyệt người dùng."),
            ("+", "Chuẩn hóa tên trang yêu cầu để ánh xạ đúng vào thư mục giao diện tương ứng."),
            ("•", "Trả về đường dẫn tệp giao diện chính xác giúp một bộ xử lý dùng chung cho cả hai phong cách thiết kế."),
        ],
        [
            (
                "Mã nguồn:",
                "docs/Báo Cáo/figures/code_viewresolver_v1v2.png",
                "Hình 54: Mã nguồn phân giải đường dẫn giao diện Sáng / Tối (ViewResolver.java)",
            ),
        ],
    )

    p_ch4.addprevious(make_h3_p("3.3. Quy trình Đặt hàng & Toàn vẹn Dữ liệu", page_break_before=True))
    add_ch3_subblock(
        "3.3.1. Chống gửi trùng lặp đơn hàng khi người dùng nhấn đặt nhiều lần",
        [
            ("+", "Khởi tạo và đối chiếu mã kiểm soát duy nhất cho mỗi lần mở trang thanh toán."),
            ("+", "Khóa xử lý đồng bộ trên phiên làm việc của khách hàng nhằm chặn các yêu cầu nhấn nút đặt hàng liên tiếp."),
            ("•", "Xác thực địa giới hành chính và tính toán lại toàn bộ giá trị đơn hàng phía máy chủ bằng kiểu số chính xác cao."),
        ],
        [
            (
                "Mã nguồn:",
                "docs/Báo Cáo/figures/code_checkout_idempotency.png",
                "Hình 55: Mã nguồn kiểm soát chống gửi trùng lặp đơn hàng (CheckoutServlet.java)",
            ),
        ],
        page_break=False,
        img_width=5.95,
        img_max_h=4.95,
    )
    add_ch3_subblock(
        "3.3.2. Lưu đơn hàng và trừ tồn kho nguyên tử trong một giao dịch",
        [
            ("+", "Mở một giao dịch cơ sở dữ liệu thống nhất cho toàn bộ chuỗi thao tác tạo đơn."),
            ("+", "Trừ số lượng tồn kho kèm điều kiện kiểm tra còn đủ hàng để ngăn bán âm kho."),
            ("•", "Trừ lượt sử dụng mã giảm giá, lưu thông tin đơn hàng – chi tiết – thanh toán và tự động hoàn tác nếu phát sinh lỗi."),
        ],
        [
            (
                "Mã nguồn:",
                "docs/Báo Cáo/figures/code_order_acid.png",
                "Hình 56: Mã nguồn giao dịch toàn vẹn đặt hàng và trừ tồn kho (OrderDAO.java)",
            ),
        ],
    )

    p_ch4.addprevious(make_h3_p("3.4. Dịch vụ Căng cước & Bàn làm việc Kỹ thuật viên", page_break_before=True))
    add_ch3_subblock(
        "3.4.1. Cập nhật tiến độ đan vợt & gửi thông báo cho Khách và Quản trị viên",
        [
            ("+", "Kiểm tra quyền kỹ thuật viên / quản trị viên trước khi cho phép thao tác trên bàn kỹ thuật."),
            ("+", "Cập nhật trạng thái phiếu đan vợt theo đúng quy trình máy căng điện tử (Chờ thực hiện -> Đang đan -> Đan xong -> Đã giao)."),
            ("•", "Khi vợt hoàn thành, tự động tạo thông báo gửi đồng thời tới Khách hàng và tài khoản Quản trị viên."),
        ],
        [
            (
                "Mã nguồn:",
                "docs/Báo Cáo/figures/code_technician_stringing.png",
                "Hình 57: Mã nguồn xử lý phiếu căng cước và gửi thông báo kép (TechnicianServlet.java)",
            ),
        ],
        page_break=False,
        img_width=5.95,
        img_max_h=4.95,
    )

    p_ch4.addprevious(make_h3_p("3.5. Tài chính VietQR, Xuất Hóa đơn Word & Thống kê Lợi nhuận", page_break_before=True))
    add_ch3_subblock(
        "3.5.1. Tra cứu công nợ chưa thanh toán và đối soát chuyển khoản VietQR",
        [
            ("+", "Truy xuất riêng danh sách các đơn hàng còn nợ và đơn đã thanh toán của đúng người dùng đang đăng nhập."),
            ("+", "Tính tổng dư nợ cần thanh toán, sinh thông tin chuyển khoản VietQR kèm nội dung đối soát tự động."),
            ("•", "Cho phép khách hàng xác nhận đã chuyển khoản và xem trạng thái duyệt từ quản trị viên."),
        ],
        [
            (
                "Mã nguồn:",
                "docs/Báo Cáo/figures/code_debt_vietqr.png",
                "Hình 58: Mã nguồn quản lý công nợ và thanh toán VietQR (CustomerDebtServlet.java)",
            ),
        ],
        page_break=False,
        img_width=5.95,
        img_max_h=4.95,
    )
    add_ch3_subblock(
        "3.5.2. Kiểm tra quyền sở hữu trước khi xuất hóa đơn Word (.DOCX)",
        [
            ("+", "Xác thực người dùng đã đăng nhập trước khi cho phép tải tệp hóa đơn."),
            ("+", "Kiểm tra quyền sở hữu: chỉ chủ đơn hàng hoặc Quản trị viên mới được phép xuất tệp, ngăn chặn truy cập chéo trái phép."),
            ("•", "Truy xuất chi tiết đơn hàng, thông tin khách hàng và tạo tệp hóa đơn chuẩn Word (.DOCX) trả về trình duyệt."),
        ],
        [
            (
                "Mã nguồn:",
                "docs/Báo Cáo/figures/code_invoice_docx_idor.png",
                "Hình 59: Mã nguồn kiểm tra quyền và xuất hóa đơn Word (InvoiceDocxExportServlet)",
            ),
        ],
    )
    add_ch3_subblock(
        "3.5.3. Tổng hợp doanh thu, giá vốn nhập kho (COGS) và lợi nhuận ròng hàng kỳ",
        [
            ("+", "Tổng hợp doanh thu bán vợt và doanh thu dịch vụ đan cước từ các giao dịch đã hoàn tất."),
            ("+", "Cộng tổng giá vốn nhập hàng từ bảng chứng từ PHIEU_NHAP_KHO và ước tính chi phí vận hành."),
            ("•", "Tính toán lợi nhuận ròng, tỷ suất lợi nhuận chính xác và hiển thị lên bảng điều khiển tài chính."),
        ],
        [
            (
                "Mã nguồn:",
                "docs/Báo Cáo/figures/code_admin_pnl.png",
                "Hình 60: Mã nguồn tổng hợp doanh thu, giá vốn và lợi nhuận (FinancialPnlServlet)",
            ),
        ],
    )

    p_ch4.addprevious(make_sect_break_p())


def rebuild_chapter_4(doc):
    body = doc.element.body
    _, p_ch4 = find_body_p_by_prefix(body, "CHƯƠNG IV:")
    _, p_ch5 = find_body_p_by_prefix(body, "CHƯƠNG V:", start_idx=body.index(p_ch4))

    replace_body_range(body, p_ch4, p_ch5, [])

    p_ch5.addprevious(make_h1_p("CHƯƠNG IV: KIỂM THỬ"))
    p_ch5.addprevious(make_h2_p("1. CHIẾN LƯỢC KIỂM THỬ & BỘ JUNIT JUPITER 5.10.2"))
    p_ch5.addprevious(make_body_p(
        "Quá trình kiểm thử phần mềm Website Badminton Shop kết hợp bộ kiểm thử tự động JUnit Jupiter 5.10.2 "
        "(cấu hình qua maven-surefire-plugin 3.2.5) và kiểm thử tích hợp end-to-end trên trình duyệt cho cả hai giao diện V1/V2. "
        "Thư mục src/test/java hiện bao gồm 93 lớp kiểm thử với 582 phương thức @Test kiểm chứng bảo mật, ACID Transaction, dịch vụ kỹ thuật và tài chính PnL."
    ))
    p_ch5.addprevious(make_bullet_p("Kiểm thử Bảo mật & Xác thực: PasswordUtilTest (PBKDF2 210k), CSRFUtilsTest, SecurityValidationTest, Age18PlusAndFullScreen2026VerificationTest, FinalSecurityAndUserManagementHardeningTest."))
    p_ch5.addprevious(make_bullet_p("Kiểm thử Dữ liệu, HikariCP & Nghiệp vụ lõi: ConnectionPoolAndSchemaIntegrityTest, DatabaseSqlSyncTest, CartCalculationTest, VietnamAdministrativeUnits2025Test, OrderAndCheckoutMasterFRSVerificationTest."))
    p_ch5.addprevious(make_bullet_p("Kiểm thử Dịch vụ Chuyên ngành & Hậu mãi: RacketStringingAndFinancialPnlMasterFRSVerificationTest, TechnicianAndNotificationMasterVerificationTest, CustomerDebtAndInvoiceNotificationTest, DocxInvoiceAndSecurityAuditTest."))
    p_ch5.addprevious(make_bullet_p("Kiểm thử Biên, Đa luồng & Không thoái lui: BoundaryValueAndFuzzingMasterQATest, ConcurrencyAndChaosResilienceMasterTest, HighConcurrencyAndSecurityOptimizationTest, ZeroRegressionAnd5WhysMasterVerificationTest."))

    p_ch5.addprevious(make_h2_p("2. KỊCH BẢN KIỂM THỬ CHỨC NĂNG CHI TIẾT"))

    test_suites = [
        (
            "1. Đăng ký",
            "Đảm bảo người dùng đăng ký được tài khoản với thông tin hợp lệ",
            "Bảng 51: Kịch bản kiểm thử Chức năng Đăng ký tài khoản",
            [
                ("1", "Người dùng nhập đầy đủ thông tin hợp lệ", "Email: example@gmail.com\nMật khẩu: Password@123\nXác nhận mật khẩu: Password@123\nHọ tên: Nguyễn Văn A", "Hiển thị thông báo \"Đăng ký thành công\" đến chuyển về trang đăng nhập", "Pass"),
                ("2", "Email đã tồn tại", "Email: example@gmail.com\nMật khẩu: Password@123\nXác nhận mật khẩu: Password@123\nHọ tên: Nguyễn Văn A", "Hiển thị thông báo lỗi \"Tài khoản đã tồn tại\".", "Pass"),
                ("3", "Người dùng không nhập đủ các trường thông tin bắt buộc", "Email: example@gmail.com\nMật khẩu: (trống)\nXác nhận mật khẩu: (trống)\nHọ tên: (trống)", "Hệ thống hiển thị thông báo lỗi bên dưới các trường không nhập \"Vui lòng điền đầy đủ thông tin.\"", "Pass"),
                ("4", "Mật khẩu và xác nhận mật khẩu không khớp", "Email: example@gmail.com\nMật khẩu: Password@123\nXác nhận mật khẩu: Password@1234\nHọ tên: Nguyễn Văn A", "Hệ thống hiển thị thông báo lỗi: \"Mật khẩu và xác nhận mật khẩu không khớp.\"", "Pass"),
                ("5", "Nhập sai định dạng email hoặc chưa đủ 18 tuổi", "Email: abc.com\nNgày sinh: 2012 (< 18 tuổi)", "Hệ thống hiển thị thông báo lỗi định dạng email và từ chối tạo tài khoản khi chưa đủ 18 tuổi", "Pass"),
            ],
        ),
        (
            "2. Đăng nhập",
            "Đảm bảo người dùng đăng nhập thành công với thông tin hợp lệ và kiểm soát an toàn bảo mật",
            "Bảng 52: Kịch bản kiểm thử Chức năng Đăng nhập & Xác thực",
            [
                ("1", "Người dùng nhập đầy đủ thông tin hợp lệ", "Email: customer@gmail.com\nMật khẩu: Customer@123", "Đăng nhập thành công, cấp phiên HttpSession và chuyển hướng về Trang chủ", "Pass"),
                ("2", "Nhập sai mật khẩu", "Email: customer@gmail.com\nMật khẩu: SaiPass@123", "Hiển thị thông báo lỗi \"Tên đăng nhập hoặc mật khẩu không chính xác.\"", "Pass"),
                ("3", "Bỏ trống tài khoản hoặc mật khẩu", "Email: (trống)\nMật khẩu: (trống)", "Hệ thống cảnh báo \"Vui lòng nhập tài khoản và mật khẩu.\" ngay tại form", "Pass"),
                ("4", "Tấn công dò mật khẩu (Brute-force) liên tiếp", "Nhập sai mật khẩu > 5 lần trong 1 phút", "Kích hoạt LoginSecurityManager & RateLimitFilter tạm khóa tài khoản 60 giây", "Pass"),
                ("5", "Khách hàng dưới 18 tuổi đăng nhập", "Tài khoản có Ngày sinh < 18 tuổi", "LoginServlet từ chối cấp phiên làm việc, thông báo chưa đủ điều kiện giao dịch", "Pass"),
            ],
        ),
        (
            "3. Giỏ hàng & Thanh toán",
            "Đảm bảo thêm sản phẩm, cập nhật số lượng, áp mã giảm giá và tạo đơn hàng chính xác",
            "Bảng 53: Kịch bản kiểm thử Giỏ hàng & Thanh toán ACID",
            [
                ("1", "Thêm sản phẩm vào giỏ hàng", "Sản phẩm: Vợt Yonex Astrox 100ZZ\nSố lượng: 1", "Thêm thành công vào giỏ hàng (HttpSession/DB), tăng Badge giỏ hàng", "Pass"),
                ("2", "Thay đổi số lượng và tính lại tổng tiền", "Tăng số lượng từ 1 lên 3 cây vợt", "Hệ thống tự động tính lại tổng tiền bằng java.math.BigDecimal chính xác tuyệt đối", "Pass"),
                ("3", "Áp dụng mã giảm giá (Voucher) hợp lệ", "Mã: VOUCHER50K (đơn tối thiểu 1.000.000đ)", "Giảm trừ 50.000đ vào tổng thanh toán và trừ 1 lượt dùng trong MA_GIAM_GIA", "Pass"),
                ("4", "Đặt hàng vượt quá số lượng tồn kho (Overselling)", "Số lượng mua: 20 > Tồn kho: 5", "OrderDAO ném ngoại lệ, conn.rollback() toàn bộ giao dịch, bảo vệ tồn kho nguyên tử", "Pass"),
                ("5", "Nhấn đúp nút đặt hàng đồng thời (Double Submit)", "Gửi 2 yêu cầu POST /checkout cùng checkoutToken", "Idempotency token + synchronized(session) chặn yêu cầu thứ 2, chỉ tạo 1 đơn", "Pass"),
            ],
        ),
        (
            "4. Thanh toán Fintech VietQR & Quyết toán công nợ",
            "Đảm bảo tạo mã VietQR động chính xác, quản lý công nợ và quyết toán tài chính",
            "Bảng 54: Kịch bản kiểm thử Cổng Công nợ VietQR & Hóa đơn .DOCX",
            [
                ("1", "Khách hàng mở Cổng Quản lý Công nợ VietQR", "GET /customer/debt (đã đăng nhập)", "Hiển thị danh sách các đơn hàng chưa thanh toán kèm mã VietQR chuẩn ngân hàng", "Pass"),
                ("2", "Khách quét mã VietQR và gửi xác nhận", "Nhấn \"Tôi đã chuyển khoản\" tại đơn #DH01", "Cập nhật trạng thái thanh toán sang \"Chờ duyệt\", gửi thông báo tới Admin", "Pass"),
                ("3", "Admin phê duyệt đối soát tại /admin/payments", "Admin kiểm tra sao kê ngân hàng và nhấn \"Duyệt\"", "Đơn hàng đổi sang \"Đã thanh toán\", tự động xóa khỏi danh sách công nợ khách hàng", "Pass"),
                ("4", "Xuất hóa đơn điện tử định dạng Word (.DOCX)", "Chủ đơn hàng gọi GET /order/invoice/docx?id=DH01", "DocxInvoiceService xuất tệp OpenXML .DOCX hợp lệ chứa chữ ký số và dấu mộc bảo mật", "Pass"),
                ("5", "Kiểm tra bảo mật IDOR tải hóa đơn chéo", "Khách hàng A cố tình tải hóa đơn của Khách hàng B", "InvoiceDocxExportServlet chặn ngay với mã lỗi HTTP 403 Forbidden", "Pass"),
            ],
        ),
        (
            "5. Quản trị hệ thống (Admin)",
            "Đảm bảo quản trị viên quản lý toàn diện sản phẩm, danh mục, đơn hàng và báo cáo tài chính",
            "Bảng 55: Kịch bản kiểm thử Phân hệ Quản trị Admin, Căng cước & PnL",
            [
                ("1", "Thêm mới sản phẩm vợt cầu lông", "Tên: Victor Thruster Ryuga, Giá: 3.200.000đ, Tồn: 15", "Lưu thành công vào SQL Server kèm ảnh đại diện chính qua OUTER APPLY", "Pass"),
                ("2", "Chuyển trạng thái đơn hàng (Order State Machine)", "Đơn 'Đang xử lý' -> chuyển sang 'Đang giao hàng'", "OrderStatus.canTransition() chấp thuận chuyển trạng thái, ghi nhận lịch sử đơn", "Pass"),
                ("3", "Bàn kỹ thuật viên tiếp nhận và cập nhật đan cước", "Admin/KTV nhận phiếu đan, cập nhật kg thực tế = 11.5 kg", "Đổi trạng thái phiếu sang \"Đan xong\" và tự động gửi thông báo real-time tới Khách", "Pass"),
                ("4", "Tổng hợp Báo cáo Tài chính Lãi/Lỗ PnL", "Admin truy cập /admin/financial-pnl", "Tính đúng Doanh thu (bán hàng + cước), trừ Giá vốn COGS kho và chi phí vận hành", "Pass"),
                ("5", "Kiểm toán nhật ký hệ thống (Audit Log)", "Mọi thao tác thêm/sửa/xóa quyền và dữ liệu quản trị", "Ghi nhận đầy đủ MaNguoiDung, HanhDong, ChiTiet, DiaChiIP và ThoiGian vào LOG_HE_THONG", "Pass"),
            ],
        ),
    ]

    for sub_t, goal_txt, cap_txt, rows in test_suites:
        p_ch5.addprevious(make_h3_p(sub_t))
        p_ch5.addprevious(make_body_p([("Mục tiêu: ", True), (goal_txt, False)], space_before=16, space_after=24))
        p_ch5.addprevious(make_caption_p(cap_txt, space_before=18, space_after=28, keep_next=True))
        p_ch5.addprevious(build_test_table(rows))

    p_ch5.addprevious(make_sect_break_p())


def rebuild_chapter_5_and_6(doc):
    body = doc.element.body
    _, p_ch5 = find_body_p_by_prefix(body, "CHƯƠNG V:")
    _, p_ch6 = find_body_p_by_prefix(body, "CHƯƠNG VI:", start_idx=body.index(p_ch5))

    replace_body_range(body, p_ch5, p_ch6, [])

    p_ch6.addprevious(make_h1_p("CHƯƠNG V: TRIỂN KHAI"))
    p_ch6.addprevious(make_body_p(
        "Ứng dụng Website Badminton Shop được đóng gói thành tệp chuẩn Jakarta Web Application Archive (.war) "
        "bằng Apache Maven và vận hành trên hạ tầng Windows/Linux Server với SQL Server 2022 và Apache Tomcat 10.1+."
    ))

    p_ch6.addprevious(make_h2_p("1. MÔI TRƯỜNG VẬN HÀNH & PHẦN MỀM YÊU CẦU"))
    p_ch6.addprevious(make_bullet_p("Java Development Kit (JDK): Phiên bản 21 LTS (khớp thuộc tính <maven.compiler.release>21</maven.compiler.release> trong pom.xml)."))
    p_ch6.addprevious(make_bullet_p("Application Container: Apache Tomcat 10.1 trở lên (hỗ trợ chuẩn Jakarta Servlet 6.0 & JSP 3.1/JSTL 3.0.1)."))
    p_ch6.addprevious(make_bullet_p("Database Server: Microsoft SQL Server 2022 kết nối qua TCP port 51173 với driver mssql-jdbc 13.4.0.jre11 và HikariCP 5.1.0."))
    p_ch6.addprevious(make_bullet_p("Build Tool: Apache Maven 3.9+ sử dụng maven-war-plugin 3.4.0 và maven-surefire-plugin 3.2.5."))

    p_ch6.addprevious(make_h2_p("2. KHỞI TẠO CƠ SỞ DỮ LIỆU SQL SERVER (Database/database.sql)"))
    p_ch6.addprevious(make_body_p(
        "Quản trị viên mở SQL Server Management Studio (SSMS) hoặc công cụ dòng lệnh sqlcmd để thực thi "
        "tệp hợp nhất duy nhất Database/database.sql. Tập lệnh tự động tạo CSDL BadmintonShopDB, "
        "khởi tạo 33 bảng chuẩn 3NF, 22 chỉ mục, 2 Trigger, 2 View, 2 Stored Procedure và nạp dữ liệu gốc "
        "trên đúng 3 bảng (2 tài khoản mẫu, 5 thương hiệu, 100 sản phẩm vợt cầu lông thực chiến)."
    ))
    build_image_and_caption(doc, p_ch6, "docs/Báo Cáo/figures/hinh_48_deploy_sqlserver.png",
                            "Hình 61: Khởi tạo CSDL BadmintonShopDB (33 bảng, 100 vợt) trên SQL Server")

    p_ch6.addprevious(make_h2_p("3. ĐÓNG GÓI APACHE MAVEN WAR & TRIỂN KHAI TOMCAT 10.1"))
    p_ch6.addprevious(make_body_p(
        "Kiểm tra cấu hình DBConnection (hỗ trợ biến môi trường DB_URL, DB_USER, DB_PASSWORD hoặc JDBC mặc định "
        "jdbc:sqlserver://localhost:51173;databaseName=BadmintonShopDB;integratedSecurity=true), sau đó chạy lệnh "
        "mvn clean package tại thư mục gốc dự án. Maven sẽ biên dịch JDK 21, chạy bộ kiểm thử JUnit 5 (93 lớp / 582 @Test) "
        "và xuất tệp target/Java_web_mvc.war. Tiếp theo, sao chép tệp WAR vào thư mục webapps/ của Apache Tomcat 10.1+ "
        "(ví dụ đổi tên thành badmintonshop.war hoặc ROOT.war) và khởi động Tomcat."
    ))
    build_image_and_caption(doc, p_ch6, "docs/Báo Cáo/figures/hinh_47_deploy_maven.png",
                            "Hình 62: Đóng gói ứng dụng thành tệp Java_web_mvc.war bằng lệnh mvn clean package")

    p_ch6.addprevious(make_h2_p("4. KIỂM TRA SỨC KHỎE HỆ THỐNG (/health)"))
    p_ch6.addprevious(make_body_p(
        "Sau khi Tomcat giải nén và khởi động ứng dụng, truy cập endpoint /health (hoặc /api/system/health) "
        "do HealthCheckServlet cung cấp. Hệ thống thực hiện ping trực tiếp câu lệnh SELECT 1 qua HikariCP, đo đạc "
        "thời gian trễ CSDL, thống kê bộ nhớ JVM Heap và trả về trạng thái JSON 'UP' cùng thông số các phân hệ."
    ))
    build_image_and_caption(doc, p_ch6, "docs/Báo Cáo/figures/hinh_49_deploy_tomcat_health.png",
                            "Hình 63: Kiểm thử endpoint giám sát /health trên Apache Tomcat 10.1+")
    p_ch6.addprevious(make_sect_break_p())

    # Replace CHƯƠNG VI + PHỤ LỤC TÀI LIỆU THAM KHẢO up to body trailing sectPr
    children = list(body.iterchildren())
    idx_ch6 = children.index(p_ch6)
    for el in children[idx_ch6:]:
        if el.tag != qn("w:sectPr"):
            body.remove(el)

    final_sect = body.find(qn("w:sectPr"))

    def append_end(el):
        if final_sect is not None:
            final_sect.addprevious(el)
        else:
            body.append(el)

    def ch6_bullet(text):
        return make_styled_p(
            style_val="7",
            segments=[("+\t", True), (text, False)],
            ind_left=850,
            hanging=320,
            space_before=12,
            space_after=14,
            line=224,
            jc="left",
            sz=24,
        )

    def ch6_h2(title):
        return make_styled_p(
            style_val="3",
            segments=[(title, True)],
            ind_left=425,
            space_before=65,
            space_after=24,
            line=230,
            jc="left",
            keep_next=True,
            sz=26,
        )

    append_end(make_styled_p(style_val="2", segments=[("CHƯƠNG VI: HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN", True)],
                             space_before=40, space_after=36, line=240, jc="left", keep_next=True, sz=28))
    append_end(ch6_h2("1. KẾT QUẢ ĐẠT ĐƯỢC"))
    append_end(ch6_bullet("Hoàn thiện hệ thống Website Badminton Shop trên nền tảng Java Web MVC (JDK 21, Jakarta Servlet 6.0, SQL Server 2022) đáp ứng trọn vẹn quy trình bán vợt cầu lông, căng cước máy điện tử và bảo hành Serial Laser."))
    append_end(ch6_bullet("Áp dụng thành công kiến trúc giao diện kép V1/V2 trên 143 tệp JSP thông qua ViewResolver và VersionRoutingFilter, mang lại trải nghiệm nhất quán từ màn hình khách hàng tới quản trị Admin & Bàn Kỹ thuật viên."))
    append_end(ch6_bullet("Xây dựng hàng rào bảo mật nhiều lớp (9 @WebFilter + XSSRequestWrapper, PBKDF2WithHmacSHA256 210k vòng, Idempotency Token, chống IDOR .DOCX) với bộ 93 lớp kiểm thử JUnit 5 (582 @Test)."))
    append_end(ch6_bullet("Tích hợp Webhook ngân hàng hoặc nâng cấp thông báo thời gian thực giúp Bàn Kỹ thuật viên (/technician) và Khách hàng đồng bộ trạng thái ngay lập tức."))
    append_end(ch6_bullet("Mở rộng kết cấu phân hệ quản trị: đã tinh gọn các tuyến trùng lặp (/admin/suppliers, /admin/goods-receipts, /admin/shifts, /admin/system-config, /admin/cockpit) về /admin/dashboard và /admin/inventory giúp vận hành gọn nhẹ mà vẫn giữ nguyên vẹn schema CSDL 33 bảng."))

    append_end(ch6_h2("2. HẠN CHẾ TỒN ĐỌNG"))
    append_end(ch6_bullet("Đối soát chuyển khoản VietQR hiện theo cơ chế bán tự động: khách hàng xác nhận đã chuyển trên /customer/debt và Admin phê duyệt trên /admin/payments do chưa tích hợp Webhook ngân hàng/cổng trung gian thực tế."))
    append_end(ch6_bullet("Bộ đếm RateLimitFilter đang lưu trong ConcurrentHashMap cục bộ trên từng nút Tomcat, chưa chia sẻ trạng thái qua Redis nếu mở rộng triển khai cụm đa máy chủ (Cluster)."))
    append_end(ch6_bullet("Cơ chế phân quyền trong DB tập trung vào 2 vai trò chính ('Admin', 'Customer'), trong khi một số nhánh kiểm tra phương thức tiện ích cũ (isStaff, isWarehouse) vẫn còn lưu giữ để đảm bảo tương thích ngược với các bộ test."))

    append_end(ch6_h2("3. HƯỚNG PHÁT TRIỂN TRONG TƯƠNG LAI"))
    append_end(ch6_bullet("Tích hợp Webhook ngân hàng (VietQR Pro / SePay / Casso) để tự động gạch nợ và phát hành hóa đơn .DOCX tức thì ngay khi tiền về tài khoản."))
    append_end(ch6_bullet("Nâng cấp hệ thống thông báo lên Jakarta WebSocket hoặc Server-Sent Events (SSE) giúp Bàn Kỹ thuật viên (/technician) và Khách hàng nhận trạng thái máy đan real-time không cần tải lại trang."))
    append_end(ch6_bullet("Tích hợp Redis Cache cho danh mục 100+ vợt, giới hạn Rate Limit phân tán và phát triển AI Copilot kết nối mô hình LLM chuyên sâu hơn về thông số vợt và chiến thuật cầu lông."))

    append_end(ch6_h2("4. KẾT LUẬN"))
    append_end(make_styled_p(
        style_val="7",
        segments=[(
            "Dự án Website Badminton Shop đã hiện thực hóa đầy đủ yêu cầu phân tích, thiết kế, cài đặt mã nguồn và kiểm thử "
            "một hệ thống thương mại điện tử kiêm quản trị dịch vụ đặc thù ngành cầu lông. Việc làm chủ hoàn toàn luồng MVC thuần, "
            "tối ưu HikariCP/SQL Server và duy trì kỷ luật kiểm thử chặt chẽ (93 lớp JUnit 5 / 582 @Test) là tiền đề vững chắc để nhóm tiếp tục mở rộng sản phẩm "
            "vào thực tế vận hành doanh nghiệp.",
            False
        )],
        ind_left=425,
        space_before=14,
        space_after=24,
        line=226,
        jc="both",
        sz=24,
    ))

    append_end(make_styled_p(style_val="2", segments=[("PHỤ LỤC: TÀI LIỆU THAM KHẢO", True)],
                             space_before=60, space_after=30, line=235, jc="left", keep_next=True, sz=28))
    refs = [
        "1. Jakarta EE Specification — Jakarta Servlet 6.0 & Jakarta Server Pages 3.1 / JSTL 3.0 (https://jakarta.ee/specifications/).",
        "2. Apache Software Foundation — Apache Tomcat 10.1 Documentation & Apache Maven War/Surefire Plugins (https://tomcat.apache.org/).",
        "3. Microsoft Corporation — SQL Server 2022 T-SQL Reference & Microsoft JDBC Driver for SQL Server mssql-jdbc (https://learn.microsoft.com/en-us/sql/).",
        "4. Brett Wooldridge — HikariCP High-Performance JDBC Connection Pooling (https://github.com/brettwooldridge/HikariCP).",
        "5. OWASP Foundation — Password Storage Cheat Sheet (PBKDF2WithHmacSHA256), Cross-Site Request Forgery & XSS Prevention Cheat Sheets (https://cheatsheetseries.owasp.org/).",
        "6. JUnit Team — JUnit 5 (JUnit Jupiter 5.10.2) User Guide (https://junit.org/junit5/docs/current/user-guide/).",
        "7. Hệ thống danh mục 34 đơn vị hành chính cấp tỉnh và 3.321 đơn vị hành chính cấp xã Việt Nam áp dụng từ ngày 01/07/2025.",
    ]
    for r in refs:
        append_end(make_styled_p(style_val="7", segments=[(r, False)], ind_left=425,
                                 space_before=10, space_after=12, line=220, jc="left", sz=22))


def attach_bookmarks_and_rebuild_tocs(doc):
    """Ensure every Hình X and Bảng Y caption has a unique bookmark and rebuild List of Figures / List of Tables."""
    body = doc.element.body
    # Purge any pre-existing managed bookmarks (_Toc_*, bm_*) across the whole body first to prevent duplicate bookmark names
    stale_ids = set()
    for bs in list(body.xpath('.//*[local-name()="bookmarkStart"]')):
        b_name = bs.get(qn("w:name")) or ""
        if b_name.startswith(("_Toc_", "bm_")):
            stale_ids.add(bs.get(qn("w:id")))
            bs.getparent().remove(bs)
    if stale_ids:
        for be in list(body.xpath('.//*[local-name()="bookmarkEnd"]')):
            if be.get(qn("w:id")) in stale_ids:
                be.getparent().remove(be)

    bm_id = next_bookmark_id(doc)

    # Build MỤC LỤC (Main TOC) inside <w:sdt> from actual headings after PHẦN MỞ ĐẦU
    idx_open, _ = find_body_p_by_prefix(body, "PHẦN MỞ ĐẦU")
    _, p_ht = find_body_p_by_prefix(body, "PHÂN TÍCH HIỆN TRẠNG", start_idx=idx_open)
    _, p_nv = find_body_p_by_prefix(body, "PHÂN TÍCH NGHIỆP VỤ", start_idx=idx_open)
    open_nid_el = p_ht.find(f".//{qn('w:numId')}")
    ch2_nid_el = p_nv.find(f".//{qn('w:numId')}")
    open_num_id = open_nid_el.get(qn("w:val")) if open_nid_el is not None else ""
    ch2_num_id = ch2_nid_el.get(qn("w:val")) if ch2_nid_el is not None else ""

    toc_entries = []
    fig_entries = []
    tbl_entries = []

    children = list(body.iterchildren())
    in_open = True
    in_ch2 = False
    c_open = [0, 0]
    c_ch2 = [0, 0]

    for el in children[idx_open:]:
        if not isinstance(el, CT_P):
            continue
        p = Paragraph(el, doc)
        txt = " ".join(p.text.split())
        if not txt:
            continue

        pPr = el.find(qn("w:pPr"))
        pStyle = pPr.find(qn("w:pStyle")) if pPr is not None else None
        st_val = pStyle.get(qn("w:val")) if pStyle is not None else ""
        numPr = pPr.find(qn("w:numPr")) if pPr is not None else None
        num_id = ""
        ilvl_val = 0
        if numPr is not None:
            nid_el = numPr.find(qn("w:numId"))
            ilvl_el = numPr.find(qn("w:ilvl"))
            num_id = nid_el.get(qn("w:val")) if nid_el is not None else ""
            ilvl_val = int(ilvl_el.get(qn("w:val")) or "0") if ilvl_el is not None else 0

        if txt.startswith("CHƯƠNG I:"):
            in_open = False
        elif txt.startswith("CHƯƠNG II:"):
            in_ch2 = True
        elif txt.startswith("CHƯƠNG III:"):
            in_ch2 = False

        # 1) Main TOC headings (skip 33 Thực thể rows; they appear in MỤC LỤC BẢNG BIỂU Bảng 2..34)
        m_fig = re.match(r"^Hình\s+(\d+[a-z]?)\s*[:.]\s*(.+)$", txt, re.IGNORECASE)
        m_tbl = re.search(r"(?:Đặc tả:\s*)?Bảng\s+(\d+)\s*[:.]\s*(.+)$", txt, re.IGNORECASE)

        if not m_fig and not m_tbl and not txt.startswith("Thực thể "):
            if txt == "PHẦN MỞ ĐẦU" or re.match(r"^CHƯƠNG\s+[IVX]+\s*:", txt) or txt.startswith("PHỤ LỤC:"):
                bm_name = f"_Toc_sec_{len(toc_entries) + 1}"
                _inject_bookmark(el, bm_name, bm_id)
                bm_id += 1
                toc_entries.append((txt, bm_name, 1))
            elif st_val == "3":
                label = txt
                if num_id == open_num_id and in_open and open_num_id:
                    c_open[0] += 1
                    c_open[1] = 0
                    label = f"{c_open[0]}. {txt}"
                elif num_id == ch2_num_id and in_ch2 and ch2_num_id:
                    c_ch2[0] += 1
                    c_ch2[1] = 0
                    label = f"{c_ch2[0]}. {txt}"
                bm_name = f"_Toc_sec_{len(toc_entries) + 1}"
                _inject_bookmark(el, bm_name, bm_id)
                bm_id += 1
                toc_entries.append((label, bm_name, 2))
            elif st_val == "4":
                label = txt
                if num_id == open_num_id and in_open and open_num_id:
                    if ilvl_val == 0:
                        c_open[0] += 1
                        c_open[1] = 0
                        label = f"{c_open[0]}. {txt}"
                        lvl = 2
                    else:
                        c_open[1] += 1
                        label = f"{c_open[0]}.{c_open[1]}. {txt}"
                        lvl = 3
                elif num_id == ch2_num_id and in_ch2 and ch2_num_id:
                    c_ch2[1] += 1
                    label = f"{c_ch2[0]}.{c_ch2[1]}. {txt}"
                    lvl = 3
                else:
                    lvl = 3
                bm_name = f"_Toc_sec_{len(toc_entries) + 1}"
                _inject_bookmark(el, bm_name, bm_id)
                bm_id += 1
                toc_entries.append((label, bm_name, lvl))

        # 2) Figure & Table captions
        if m_fig:
            bm_name = f"_Toc_fig_{m_fig.group(1)}_{len(fig_entries) + 1}"
            _inject_bookmark(el, bm_name, bm_id)
            bm_id += 1
            fig_entries.append((f"Hình {m_fig.group(1)}: {m_fig.group(2)}", bm_name))
        elif m_tbl:
            tabs = pPr.find(qn("w:tabs")) if pPr is not None else None
            is_toc_row = (tabs is not None) or bool(el.xpath('.//*[local-name()="instrText" or local-name()="fldSimple"]'))
            if not is_toc_row:
                bm_name = f"_Toc_tbl_{m_tbl.group(1)}_{len(tbl_entries) + 1}"
                _inject_bookmark(el, bm_name, bm_id)
                bm_id += 1
                tbl_entries.append((f"Bảng {m_tbl.group(1)}: {m_tbl.group(2)}", bm_name))

    import json
    fig_json_path = os.path.join(_SCRIPT_DIR, "fig_captions.json")
    with open(fig_json_path, "w", encoding="utf-8") as f:
        json.dump({bm: lbl for lbl, bm in fig_entries}, f, ensure_ascii=False, indent=2)

    tbl_json_path = os.path.join(_SCRIPT_DIR, "tbl_captions.json")
    with open(tbl_json_path, "w", encoding="utf-8") as f:
        json.dump({bm: lbl for lbl, bm in tbl_entries}, f, ensure_ascii=False, indent=2)

    bm_pages = {}
    pages_json_path = os.path.join(_SCRIPT_DIR, "bookmark_pages.json")
    if os.path.isfile(pages_json_path):
        with open(pages_json_path, "r", encoding="utf-8-sig") as f:
            bm_pages = json.load(f)

    # Replace stale template entries inside <w:sdt> MỤC LỤC with live bookmarked TOC entries
    for el in children[:idx_open]:
        if el.tag == qn("w:sdt"):
            sdt_content = el.find(qn("w:sdtContent"))
            if sdt_content is not None:
                for ch in list(sdt_content):
                    sdt_content.remove(ch)
                for label, bm_name, lvl in toc_entries:
                    left_ind = {1: 0, 2: 320, 3: 640, 4: 960}.get(lvl, 640)
                    sz_val = "24" if lvl == 1 else "22"
                    bold_val = (lvl == 1)
                    sp_b = "60" if lvl == 1 else "16"
                    pg = bm_pages.get(bm_name, 1)
                    sdt_content.append(
                        _make_toc_hyperlink_p(
                            label, bm_name, page_num=pg, left_indent=left_ind,
                            sz_val=sz_val, bold=bold_val, space_before=sp_b,
                        )
                    )
            break

    # Deduplicate Ch II.3 captions already captured without duplicating Table 1..49 order
    # Replace MỤC LỤC HÌNH ẢNH entries between "MỤC LỤC HÌNH ẢNH" and "MỤC LỤC BẢNG BIỂU"
    _, p_mfig = find_body_p_by_prefix(body, "MỤC LỤC HÌNH ẢNH")
    _, p_mtbl = find_body_p_by_prefix(body, "MỤC LỤC BẢNG BIỂU")
    children = list(body.iterchildren())
    s_fig = children.index(p_mfig) + 1
    e_fig = children.index(p_mtbl)
    kept_sect_fig = None
    for el in children[s_fig:e_fig]:
        if isinstance(el, CT_P) and el.xpath('.//*[local-name()="sectPr"]'):
            kept_sect_fig = el
            continue
        body.remove(el)

    insert_anchor_fig = kept_sect_fig if kept_sect_fig is not None else p_mtbl
    for label, bm_name in fig_entries:
        pg = bm_pages.get(bm_name, 1)
        insert_anchor_fig.addprevious(_make_toc_hyperlink_p(label, bm_name, page_num=pg))

    # Replace MỤC LỤC BẢNG BIỂU entries between "MỤC LỤC BẢNG BIỂU" and "DANH SÁCH THUẬT NGỮ"
    _, p_mtbl = find_body_p_by_prefix(body, "MỤC LỤC BẢNG BIỂU")
    _, p_terms = find_body_p_by_prefix(body, "DANH SÁCH THUẬT NGỮ")
    children = list(body.iterchildren())
    s_tbl = children.index(p_mtbl) + 1
    e_tbl = children.index(p_terms)
    kept_sect_tbl = None
    for el in children[s_tbl:e_tbl]:
        if isinstance(el, CT_P) and el.xpath('.//*[local-name()="sectPr"]'):
            kept_sect_tbl = el
            continue
        body.remove(el)

    insert_anchor_tbl = kept_sect_tbl if kept_sect_tbl is not None else p_terms
    for label, bm_name in tbl_entries:
        pg = bm_pages.get(bm_name, 1)
        insert_anchor_tbl.addprevious(_make_toc_hyperlink_p(label, bm_name, page_num=pg))

    return len(fig_entries), len(tbl_entries)


def _inject_bookmark(p_el, bm_name, bm_id):
    managed_ids = set()
    for bs in p_el.findall(qn("w:bookmarkStart")):
        name = bs.get(qn("w:name")) or ""
        if name.startswith(("_Toc_", "bm_")):
            managed_ids.add(bs.get(qn("w:id")))
            p_el.remove(bs)
    for be in p_el.findall(qn("w:bookmarkEnd")):
        if be.get(qn("w:id")) in managed_ids:
            p_el.remove(be)

    bm_s = OxmlElement("w:bookmarkStart")
    bm_s.set(qn("w:id"), str(bm_id))
    bm_s.set(qn("w:name"), bm_name)
    bm_e = OxmlElement("w:bookmarkEnd")
    bm_e.set(qn("w:id"), str(bm_id))

    pPr = p_el.find(qn("w:pPr"))
    if pPr is not None:
        pPr.addnext(bm_s)
    else:
        p_el.insert(0, bm_s)
    p_el.append(bm_e)


def _make_toc_hyperlink_p(label, bm_name, page_num=1, left_indent=425, sz_val="22", bold=False, space_before="8", space_after="4"):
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

    # 1. Hyperlink for Label (with w:history="1" for WPS/Word compliance)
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

    # 2. Leader Tab
    r_tab = OxmlElement("w:r")
    rPr_t = OxmlElement("w:rPr")
    apply_rpr(rPr_t)
    r_tab.append(rPr_t)
    r_tab.append(OxmlElement("w:tab"))
    p.append(r_tab)

    # 3. Dynamic PAGEREF field with evaluated page number (NOT wrapped in hyperlink!)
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

    # 2. Leader Tab
    r_tab = OxmlElement("w:r")
    rPr_t = OxmlElement("w:rPr")
    apply_rpr(rPr_t)
    r_tab.append(rPr_t)
    r_tab.append(OxmlElement("w:tab"))
    p.append(r_tab)

    # 3. Dynamic PAGEREF field with evaluated page number (NOT wrapped in hyperlink!)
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

def main(docx_path=DEFAULT_DOCX):
    if not os.path.isfile(docx_path):
        raise FileNotFoundError(f"Document not found: {docx_path}")

    doc = Document(docx_path)
    fix_commitment_and_terms_table(doc)
    rebuild_chapter_1(doc)
    rebuild_chapter_2_section_3(doc)
    rebuild_chapter_3(doc)
    rebuild_chapter_4(doc)
    rebuild_chapter_5_and_6(doc)
    n_figs, n_tbls = attach_bookmarks_and_rebuild_tocs(doc)

    doc.save(docx_path)
    with zipfile.ZipFile(docx_path) as z:
        bad = z.testzip()
        if bad is not None:
            raise zipfile.BadZipFile(f"Corrupt ZIP entry: {bad}")

    print(f"FULL SYNC COMPLETE: {docx_path} ({os.path.getsize(docx_path):,} bytes) | Figures={n_figs} | Tables={n_tbls}")


if __name__ == "__main__":
    main()
