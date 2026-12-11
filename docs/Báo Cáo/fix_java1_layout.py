# -*- coding: utf-8 -*-
"""Normalize page flow, single-header table styling, typography & justification in Báo Cáo JAVA1.docx."""

import os
import posixpath
import re
import xml.etree.ElementTree as ET
import zipfile
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.oxml.table import CT_Tbl
from docx.oxml.text.paragraph import CT_P
from docx.table import Table
from docx.text.paragraph import Paragraph

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DOCX = os.path.join(_SCRIPT_DIR, "Báo Cáo JAVA1.docx")

HOUSE_BORDER_COLOR = "475569"
HOUSE_HEADER_FILL = "E2E8F0"

_TEXT_REPLACEMENTS = (
    ("quà tặng vô giá.Chúng em", "quà tặng vô giá. Chúng em"),
    ("Nguyễn Tiến Đạt- trưởng nhóm", "Nguyễn Tiến Đạt - trưởng nhóm"),
    ("bảo mật mật khẩu", "bảo mật cho mật khẩu"),
    ("Mã định danh danh mục sản phẩm", "Khóa chính định danh danh mục sản phẩm"),
)


def body_children(doc):
    return list(doc.element.body.iterchildren())


def find_body_p_idx(children, doc, predicate, start=0, label=""):
    for idx in range(start, len(children)):
        el = children[idx]
        if isinstance(el, CT_P):
            txt = Paragraph(el, doc).text.strip()
            if predicate(txt):
                return idx
    raise ValueError(f"Body anchor not found: {label or 'predicate'} (start={start})")


def has_media_el(el):
    return len(el.xpath('.//*[local-name()="blip"] | .//*[local-name()="drawing"] | .//*[local-name()="pict"]')) > 0


def is_empty_sect_para(el, doc):
    if not isinstance(el, CT_P):
        return False
    if not el.xpath('.//*[local-name()="sectPr"]'):
        return False
    p = Paragraph(el, doc)
    return (not p.text.strip()) and (not has_media_el(el))


def is_pure_blank_para(el, doc):
    if not isinstance(el, CT_P):
        return False
    if el.xpath('.//*[local-name()="sectPr"]') or has_media_el(el):
        return False
    return not Paragraph(el, doc).text.strip()


def remove_element(el):
    parent = el.getparent()
    if parent is not None:
        parent.remove(el)


def ensure_next_page_sectpr(p_el):
    """Ensure section starts on a new page and shares consistent footer margins."""
    sps = p_el.xpath('.//*[local-name()="sectPr"]')
    if not sps:
        return
    sp = sps[0]
    for t_el in sp.findall(qn("w:type")):
        sp.remove(t_el)
    mar = sp.find(qn("w:pgMar"))
    if mar is not None:
        mar.set(qn("w:top"), "1380")
        mar.set(qn("w:bottom"), "860")
        mar.set(qn("w:left"), "992")
        mar.set(qn("w:right"), "1275")
        mar.set(qn("w:header"), "0")
        mar.set(qn("w:footer"), "660")


def set_para_keep_with_next(p_el, enabled=True):
    pPr = p_el.find(qn("w:pPr"))
    if pPr is None:
        pPr = OxmlElement("w:pPr")
        p_el.insert(0, pPr)
    for kw in pPr.findall(qn("w:keepNext")):
        pPr.remove(kw)
    if enabled:
        pPr.append(OxmlElement("w:keepNext"))


def _set_cell_valign_center(tc_el):
    tcPr = tc_el.find(qn("w:tcPr"))
    if tcPr is None:
        tcPr = OxmlElement("w:tcPr")
        tc_el.insert(0, tcPr)
    for old_va in tcPr.findall(qn("w:vAlign")):
        tcPr.remove(old_va)
    va = OxmlElement("w:vAlign")
    va.set(qn("w:val"), "center")
    tcPr.append(va)


def _set_run_font_sz(p_el, sz_val):
    for r_el in p_el.findall(qn("w:r")):
        rPr = r_el.find(qn("w:rPr"))
        if rPr is None:
            rPr = OxmlElement("w:rPr")
            r_el.insert(0, rPr)
        for tag in ("w:sz", "w:szCs"):
            for old in rPr.findall(qn(tag)):
                rPr.remove(old)
            el = OxmlElement(tag)
            el.set(qn("w:val"), str(sz_val))
            rPr.append(el)


def set_table_pagination_rules(
    tbl_el,
    repeat_header=False,
    keep_last_row_with_next=False,
    keep_whole_table=False,
    keep_header_with_first_row=True,
    compact=True,
    style_house=True,
    body_sz=None,
    cell_mar=(26, 26, 65, 65),
    cell_sp=(12, 12, 206),
):
    tbl = Table(tbl_el, None)
    tblPr = tbl_el.tblPr
    if style_house and tblPr is not None:
        for old_b in tblPr.findall(qn("w:tblBorders")):
            tblPr.remove(old_b)
        borders = OxmlElement("w:tblBorders")
        for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
            b = OxmlElement(f"w:{side}")
            b.set(qn("w:val"), "single")
            b.set(qn("w:color"), HOUSE_BORDER_COLOR)
            b.set(qn("w:sz"), "6")
            b.set(qn("w:space"), "0")
            borders.append(b)
        tblPr.append(borders)

    if compact and tblPr is not None:
        for old_cm in tblPr.findall(qn("w:tblCellMar")):
            tblPr.remove(old_cm)
        cm = OxmlElement("w:tblCellMar")
        for side, val in zip(("top", "bottom", "left", "right"), cell_mar):
            el = OxmlElement(f"w:{side}")
            el.set(qn("w:w"), str(val))
            el.set(qn("w:type"), "dxa")
            cm.append(el)
        tblPr.append(cm)

    rows = tbl.rows
    n_rows = len(rows)
    is_ui_spec_tbl = (
        n_rows >= 5
        and len(rows[0].cells) >= 2
        and rows[0].cells[0].text.strip() == "Giao diện"
    )
    for r_i, row in enumerate(rows):
        trPr = row._tr.find(qn("w:trPr"))
        if trPr is None:
            trPr = OxmlElement("w:trPr")
            row._tr.insert(0, trPr)
        if not trPr.findall(qn("w:cantSplit")):
            trPr.append(OxmlElement("w:cantSplit"))
        existing_hdr = trPr.findall(qn("w:tblHeader"))
        if r_i == 0 and repeat_header:
            if not existing_hdr:
                trPr.append(OxmlElement("w:tblHeader"))
        else:
            for hdr_el in existing_hdr:
                trPr.remove(hdr_el)

        is_last = (r_i == n_rows - 1)
        row_keep_next = (
            (is_last and keep_last_row_with_next)
            or (not is_last and keep_whole_table)
            or (r_i == 0 and n_rows >= 2 and keep_header_with_first_row)
        )

        for c_i, cell in enumerate(row.cells):
            if style_house:
                _set_cell_valign_center(cell._tc)
            if style_house:
                should_shade = (
                    ((r_i in (0, 1, 2) and c_i == 0) or r_i == 4)
                    if is_ui_spec_tbl
                    else (r_i == 0)
                )
                if should_shade or is_ui_spec_tbl:
                    tcPr = cell._tc.find(qn("w:tcPr"))
                    if tcPr is None:
                        tcPr = OxmlElement("w:tcPr")
                        cell._tc.insert(0, tcPr)
                    for old_shd in tcPr.findall(qn("w:shd")):
                        tcPr.remove(old_shd)
                    if should_shade:
                        shd = OxmlElement("w:shd")
                        shd.set(qn("w:val"), "clear")
                        shd.set(qn("w:color"), "auto")
                        shd.set(qn("w:fill"), HOUSE_HEADER_FILL)
                        tcPr.append(shd)

            for p_el in cell._tc.findall(qn("w:p")):
                set_para_keep_with_next(p_el, row_keep_next)
                if body_sz is not None:
                    _set_run_font_sz(p_el, body_sz)
                if compact:
                    pPr = p_el.find(qn("w:pPr"))
                    if pPr is None:
                        pPr = OxmlElement("w:pPr")
                        p_el.insert(0, pPr)
                    sps = pPr.findall(qn("w:spacing"))
                    if not sps:
                        sp_new = OxmlElement("w:spacing")
                        pPr.append(sp_new)
                        sps = [sp_new]
                    for sp in sps:
                        sp.set(qn("w:before"), str(cell_sp[0]))
                        sp.set(qn("w:after"), str(cell_sp[1]))
                        sp.set(qn("w:line"), str(cell_sp[2]))
                        sp.set(qn("w:lineRule"), "auto")
                    for jc_el in pPr.findall(qn("w:jc")):
                        if jc_el.get(qn("w:val")) == "both":
                            jc_el.set(qn("w:val"), "left")
                    if style_house and r_i == 0:
                        for r_el in p_el.findall(qn("w:r")):
                            rPr = r_el.find(qn("w:rPr"))
                            if rPr is None:
                                rPr = OxmlElement("w:rPr")
                                r_el.insert(0, rPr)
                            if not rPr.findall(qn("w:b")):
                                rPr.append(OxmlElement("w:b"))


def tc_plain_text(tc_el):
    parts = [Paragraph(p_el, None).text for p_el in tc_el.findall(qn("w:p"))]
    return " ".join(" ".join(parts).split())


def is_schedule_header_row(tr_el):
    cells = tr_el.findall(qn("w:tc"))
    if len(cells) < 2:
        return False
    return tc_plain_text(cells[0]) == "STT" and tc_plain_text(cells[1]) == "Hạng mục"


def unify_schedule_tables(doc, idx_plan_hdr, idx_ch1):
    """Merge split Bảng 1 fragments into one table and keep only the first header row."""
    children = body_children(doc)
    tbl_indices = [i for i in range(idx_plan_hdr, idx_ch1) if isinstance(children[i], CT_Tbl)]
    if not tbl_indices:
        return

    main_tbl = children[tbl_indices[0]]
    if len(tbl_indices) > 1:
        first_idx, last_idx = tbl_indices[0], tbl_indices[-1]
        for extra_idx in tbl_indices[1:]:
            extra_tbl = children[extra_idx]
            for tr in extra_tbl.findall(qn("w:tr")):
                if is_schedule_header_row(tr):
                    continue
                for pr_ex in tr.findall(qn("w:tblPrEx")):
                    tr.remove(pr_ex)
                extra_tbl.remove(tr)
                main_tbl.append(tr)
            remove_element(extra_tbl)

        for i in range(first_idx + 1, last_idx):
            el = children[i]
            if isinstance(el, CT_P) and el.getparent() is not None and not el.xpath('.//*[local-name()="sectPr"]'):
                if not Paragraph(el, doc).text.strip() and not has_media_el(el):
                    remove_element(el)

    # Deduplicate any extra STT|Hạng mục rows after Row 0 if already merged earlier
    for row_idx, tr in enumerate(list(main_tbl.findall(qn("w:tr")))):
        if row_idx > 0 and is_schedule_header_row(tr):
            main_tbl.remove(tr)

    set_table_pagination_rules(
        main_tbl, repeat_header=False, keep_last_row_with_next=True,
        compact=True, style_house=True, cell_mar=(20, 20, 60, 60), cell_sp=(8, 8, 198),
    )


def _replace_text_in_p_runs(p_el):
    """Apply clean punctuation/spelling fixes and strip trailing spaces without breaking run styles."""
    t_els = [t for t in p_el.xpath('.//*[local-name()="t"]') if t.text]
    if not t_els:
        return
    full = "".join(t.text for t in t_els)
    updated = full
    for old_s, new_s in _TEXT_REPLACEMENTS:
        updated = updated.replace(old_s, new_s)
    if updated != full:
        # Try single-run replacement first to preserve bold/italic boundaries
        did_run = False
        for t in t_els:
            t_upd = t.text
            for old_s, new_s in _TEXT_REPLACEMENTS:
                t_upd = t_upd.replace(old_s, new_s)
            if t_upd != t.text:
                t.text = t_upd
                did_run = True
        if not did_run:
            t_els[0].text = updated
            for t in t_els[1:]:
                t.text = ""
    # Strip dangling trailing whitespace on non-field visible text runs at paragraph end
    if not p_el.xpath('.//*[local-name()="fldChar"]') and t_els[-1].text and t_els[-1].text.endswith(" "):
        t_els[-1].text = t_els[-1].text.rstrip(" ")


def _fix_stretched_justification_and_captions(p_el, txt, st, next_is_tbl=False):
    """Switch stretched w:jc='both' to 'left' for bullets/URLs/long tokens and tighten caption gaps."""
    pPr = p_el.find(qn("w:pPr"))
    if pPr is None:
        return
    has_url = ("http://" in txt) or ("https://" in txt) or ("jdbc:" in txt)
    has_long_tok = any(len(tok) >= 18 for tok in txt.split())
    is_bulletish = txt.startswith(("+", "•", "- ", "1.", "2.", "3.", "4.", "5.", "6.", "7."))
    if has_url or has_long_tok or is_bulletish:
        jc_el = pPr.find(qn("w:jc"))
        if jc_el is not None and jc_el.get(qn("w:val")) == "both":
            jc_el.set(qn("w:val"), "left")

    sp = pPr.find(qn("w:spacing"))
    if re.match(r"^Bảng\s+\d+\s*:", txt):
        # Only glue caption to the following element if the table is right below it (Bảng 35..49).
        # Bottom captions (Bảng 1..34) must stay glued to rows[-1] above, NEVER to the next heading!
        set_para_keep_with_next(p_el, next_is_tbl)
        if sp is not None:
            sp.set(qn("w:before"), "24")
            sp.set(qn("w:after"), "28")
    elif re.match(r"^Hình\s+\d+[a-zA-Z]?\s*:", txt):
        if sp is not None:
            sp.set(qn("w:before"), "18")
            sp.set(qn("w:after"), "36")
    elif st == "Heading 1" or txt.startswith("CHƯƠNG "):
        set_para_keep_with_next(p_el, True)
    elif st.startswith("Heading"):
        set_para_keep_with_next(p_el, True)
    elif next_is_tbl:
        set_para_keep_with_next(p_el, True)


def collapse_chapter_sections(doc, start_idx, end_idx, keep_last_sect=True):
    """Keep at most one clean boundary sectPr at the end of a chapter range."""
    children = body_children(doc)
    sect_indices = [i for i in range(start_idx, end_idx) if is_empty_sect_para(children[i], doc)]
    keep_el = children[sect_indices[-1]] if (keep_last_sect and sect_indices) else None
    if keep_el is not None:
        ensure_next_page_sectpr(keep_el)
    for i in sect_indices:
        if children[i] is not keep_el:
            remove_element(children[i])


def fix_layout(docx_path=DEFAULT_DOCX):
    if not os.path.isfile(docx_path):
        raise FileNotFoundError(f"Report file not found: {docx_path}")

    doc = Document(docx_path)
    # ------------------------------------------------------------------
    # 0. Clean global spelling/trailing-space typos & T01 terms table (keep LỜI CẢM ƠN & CAM KẾT page count!)
    # ------------------------------------------------------------------
    for p_el in doc.element.body.xpath('.//*[local-name()="p"]'):
        _replace_text_in_p_runs(p_el)

    children = body_children(doc)
    idx_intro = find_body_p_idx(children, doc, lambda t: t == "PHẦN MỞ ĐẦU", label="PHẦN MỞ ĐẦU")
    idx_terms = find_body_p_idx(children, doc, lambda t: "DANH SÁCH THUẬT NGỮ" in t, label="DANH SÁCH THUẬT NGỮ")
    for i in range(idx_terms, idx_intro):
        if isinstance(children[i], CT_Tbl):
            set_table_pagination_rules(children[i], repeat_header=False, keep_last_row_with_next=False, compact=True, style_house=True)

    # Remove pure empty spacer paragraphs across body [idx_intro .. end) without touching cover/thanks/commitment!
    children = body_children(doc)
    idx_intro = find_body_p_idx(children, doc, lambda t: t == "PHẦN MỞ ĐẦU", label="PHẦN MỞ ĐẦU")
    for el in children[idx_intro:]:
        if is_pure_blank_para(el, doc):
            remove_element(el)

    children = body_children(doc)
    idx_intro = find_body_p_idx(children, doc, lambda t: t == "PHẦN MỞ ĐẦU", label="PHẦN MỞ ĐẦU")
    idx_ch1 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG I:" in t, start=idx_intro, label="CHƯƠNG I")

    # Apply justification & caption spacing cleanup across [idx_intro .. end)
    for pos in range(idx_intro, len(children)):
        el = children[pos]
        if isinstance(el, CT_P) and not has_media_el(el):
            p = Paragraph(el, doc)
            txt = p.text.strip()
            st = p.style.name if p.style else ""
            next_is_tbl = (pos + 1 < len(children)) and isinstance(children[pos + 1], CT_Tbl)
            _fix_stretched_justification_and_captions(el, txt, st, next_is_tbl=next_is_tbl)

    # ------------------------------------------------------------------
    # 1. PHẦN MỞ ĐẦU: eliminate Page 10 break & keep Bảng 1 unified cleanly
    # ------------------------------------------------------------------
    end_intro_p = children[idx_ch1 - 1]
    if isinstance(end_intro_p, CT_P) and end_intro_p.xpath('.//*[local-name()="sectPr"]'):
        ensure_next_page_sectpr(end_intro_p)

    for i in range(idx_intro, idx_ch1):
        el = children[i]
        if el is end_intro_p:
            continue
        if isinstance(el, CT_P):
            p = Paragraph(el, doc)
            st = p.style.name if p.style else ""
            if st.startswith("Heading") or p.text.strip() in ("PHẦN MỞ ĐẦU", "MỤC ĐÍCH", "Lập kế hoạch dự án"):
                set_para_keep_with_next(el, True)
            else:
                pPr = el.find(qn("w:pPr"))
                if pPr is None:
                    pPr = OxmlElement("w:pPr")
                    el.insert(0, pPr)
                sps = pPr.findall(qn("w:spacing")) or [OxmlElement("w:spacing")]
                if not pPr.findall(qn("w:spacing")):
                    pPr.append(sps[0])
                for sp in sps:
                    sp.set(qn("w:before"), "16")
                    sp.set(qn("w:after"), "20")
                    sp.set(qn("w:line"), "232")
                    sp.set(qn("w:lineRule"), "auto")
            if is_empty_sect_para(el, doc):
                remove_element(el)

    children = body_children(doc)
    idx_ch1 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG I:" in t, label="CHƯƠNG I")
    idx_plan_hdr = find_body_p_idx(
        children, doc, lambda t: t == "Lập kế hoạch dự án", label="Lập kế hoạch dự án"
    )
    unify_schedule_tables(doc, idx_plan_hdr, idx_ch1)

    # ------------------------------------------------------------------
    # 2. CHƯƠNG I -> CHƯƠNG III: remove any leftover spurious mid-chapter sectPr
    # ------------------------------------------------------------------
    children = body_children(doc)
    idx_ch1 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG I:" in t, label="CHƯƠNG I")
    idx_ch2 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG II:" in t, start=idx_ch1, label="CHƯƠNG II")
    collapse_chapter_sections(doc, idx_ch1 + 1, idx_ch2, keep_last_sect=True)

    children = body_children(doc)
    idx_ch2 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG II:" in t, label="CHƯƠNG II")
    idx_ch3 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG III:" in t, start=idx_ch2, label="CHƯƠNG III")
    collapse_chapter_sections(doc, idx_ch2 + 1, idx_ch3, keep_last_sect=True)

    children = body_children(doc)
    idx_ch3 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG III:" in t, label="CHƯƠNG III")
    idx_ch4 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG IV:" in t, start=idx_ch3, label="CHƯƠNG IV")
    collapse_chapter_sections(doc, idx_ch3 + 1, idx_ch4, keep_last_sect=True)

    children = body_children(doc)
    idx_ch2 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG II:" in t, label="CHƯƠNG II")
    idx_ch4 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG IV:" in t, start=idx_ch2, label="CHƯƠNG IV")
    for i in range(idx_ch2, idx_ch4):
        el = children[i]
        if isinstance(el, CT_P):
            p = Paragraph(el, doc)
            txt = p.text.strip()
            st = p.style.name if p.style else ""
            next_is_tbl = (i + 1 < idx_ch4) and isinstance(children[i + 1], CT_Tbl)
            if st.startswith("Heading") or next_is_tbl:
                set_para_keep_with_next(el, True)
            # Prevent awkward table splitting: break before boundary entities
            for ent in ('MA_GIAM_GIA', 'DON_HANG', 'DANH_GIA', 'TIN_TUC', 'HOA_DON', 'HOA_DON_CHI_TIET', 'SYSTEM_CONFIG', 'CA_LAM_VIEC', 'PHIEU_NHAP_KHO', 'TIN_NHAN_ADMIN', 'ADMIN_REACT_QUICK_ACTIONS'):
                if f'Thực thể {ent}' in txt and not txt.startswith('Bảng'):
                    pPr = el.find(qn('w:pPr'))
                    if pPr is None:
                        pPr = OxmlElement('w:pPr')
                        el.insert(0, pPr)
                    if not pPr.findall(qn('w:pageBreakBefore')):
                        pPr.append(OxmlElement('w:pageBreakBefore'))
        elif isinstance(el, CT_Tbl):
            n_rows = len(Table(el, None).rows)
            next_is_cap = (
                (i + 1 < idx_ch4)
                and isinstance(children[i + 1], CT_P)
                and bool(re.match(r"^Bảng\s+\d+\s*:", Paragraph(children[i + 1], doc).text.strip()))
            )
            # Keep every Entity Data Dictionary (4..27 rows) & UI spec table (4..6 rows) intact on ONE page!
            is_tall = n_rows >= 20
            set_table_pagination_rules(
                el,
                repeat_header=True,
                keep_last_row_with_next=next_is_cap,
                keep_whole_table=(n_rows <= 28),
                keep_header_with_first_row=True,
                compact=True,
                style_house=True,
                body_sz=19 if n_rows >= 24 else 20,
                cell_mar=(12, 12, 52, 52) if is_tall else (18, 18, 60, 60),
                cell_sp=(6, 6, 186) if is_tall else (8, 8, 196),
            )

    # ------------------------------------------------------------------
    # 3. CHƯƠNG IV: unify split test-case section breaks & single-row headers
    # ------------------------------------------------------------------
    children = body_children(doc)
    idx_ch4 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG IV:" in t, label="CHƯƠNG IV")
    idx_ch5 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG V:" in t, start=idx_ch4, label="CHƯƠNG V")
    collapse_chapter_sections(doc, idx_ch4 + 1, idx_ch5, keep_last_sect=True)

    children = body_children(doc)
    idx_ch4 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG IV:" in t, label="CHƯƠNG IV")
    idx_ch5 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG V:" in t, start=idx_ch4, label="CHƯƠNG V")
    for i in range(idx_ch4, idx_ch5):
        el = children[i]
        if isinstance(el, CT_P):
            p = Paragraph(el, doc)
            txt = p.text.strip()
            st = p.style.name if p.style else ""
            next_is_tbl = (i + 1 < idx_ch5) and isinstance(children[i + 1], CT_Tbl)
            if st.startswith("Heading") or txt.startswith("Mục tiêu:") or next_is_tbl:
                set_para_keep_with_next(el, True)
        elif isinstance(el, CT_Tbl):
            set_table_pagination_rules(
                el,
                repeat_header=False,
                keep_last_row_with_next=False,
                keep_whole_table=True,
                keep_header_with_first_row=True,
                compact=True,
                style_house=True,
                body_sz=20,
                cell_mar=(18, 18, 60, 60),
                cell_sp=(8, 8, 198),
            )

    # ------------------------------------------------------------------
    # 4. CHƯƠNG V: remove per-page section breaks, glue step labels & images
    # ------------------------------------------------------------------
    children = body_children(doc)
    idx_ch5 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG V:" in t, label="CHƯƠNG V")
    idx_ch6 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG VI:" in t, start=idx_ch5, label="CHƯƠNG VI")
    collapse_chapter_sections(doc, idx_ch5 + 1, idx_ch6, keep_last_sect=True)

    # Remove empty non-media spacer paragraphs in CHƯƠNG V so screenshots flow naturally
    children = body_children(doc)
    idx_ch5 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG V:" in t, label="CHƯƠNG V")
    idx_ch6 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG VI:" in t, start=idx_ch5, label="CHƯƠNG VI")
    for i in range(idx_ch5 + 1, idx_ch6):
        el = children[i]
        if is_pure_blank_para(el, doc):
            remove_element(el)

    children = body_children(doc)
    idx_ch5 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG V:" in t, label="CHƯƠNG V")
    idx_ch6 = find_body_p_idx(children, doc, lambda t: "CHƯƠNG VI:" in t, start=idx_ch5, label="CHƯƠNG VI")
    for i in range(idx_ch5, idx_ch6):
        el = children[i]
        if not isinstance(el, CT_P) or has_media_el(el):
            continue
        p = Paragraph(el, doc)
        txt = p.text.strip()
        st = p.style.name if p.style else ""
        next_has_media = (i + 1 < idx_ch6) and isinstance(children[i + 1], CT_P) and has_media_el(children[i + 1])
        if st.startswith("Heading") or txt.startswith("Kết quả:") or next_has_media:
            set_para_keep_with_next(el, True)

    try:
        doc.save(docx_path)
    except PermissionError as exc:
        raise RuntimeError(
            f"Cannot save '{docx_path}'. Close Microsoft Word/WPS holding a lock and retry."
        ) from exc

    pruned_count, pruned_bytes = prune_orphan_media(docx_path)

    with zipfile.ZipFile(docx_path) as z:
        bad_member = z.testzip()
        if bad_member is not None:
            raise zipfile.BadZipFile(f"Corrupt ZIP entry in saved docx: {bad_member}")

    print(
        f"LAYOUT FIXED CLEANLY: {docx_path} ({os.path.getsize(docx_path):,} bytes) "
        f"| Pruned orphan media={pruned_count} ({pruned_bytes:,} bytes)"
    )


def prune_orphan_media(docx_path):
    """Remove unreferenced word/media/* blobs and stale Relationship entries safely."""
    tmp_path = docx_path + ".prune.tmp"
    rel_ns = "http://schemas.openxmlformats.org/package/2006/relationships"
    ET.register_namespace("", rel_ns)

    with zipfile.ZipFile(docx_path, "r") as zin:
        names = set(zin.namelist())
        media_files = {n for n in names if n.startswith("word/media/")}
        if not media_files:
            return 0, 0

        part_used_rids = {}
        for name in names:
            if not (name.startswith("word/") and name.endswith(".xml")):
                continue
            root = ET.fromstring(zin.read(name))
            rids = {
                v
                for el in root.iter()
                for k, v in el.attrib.items()
                if "officeDocument/2006/relationships" in k and v
            }
            part_used_rids[name] = rids

        used_media = set()
        updated_rels = {}
        for rel_name in names:
            if not (rel_name.startswith("word/_rels/") and rel_name.endswith(".rels")):
                continue
            part_name = "word/" + rel_name[len("word/_rels/") : -len(".rels")]
            active_rids = part_used_rids.get(part_name, set())
            rel_root = ET.fromstring(zin.read(rel_name))
            removed_any = False
            for rel_el in list(rel_root):
                target = rel_el.attrib.get("Target", "")
                mode = rel_el.attrib.get("TargetMode", "")
                rid = rel_el.attrib.get("Id", "")
                if mode.lower() == "external" or "media/" not in target:
                    continue
                base_dir = posixpath.dirname(part_name)
                norm_target = posixpath.normpath(posixpath.join(base_dir, target))
                if rid in active_rids:
                    used_media.add(norm_target)
                else:
                    rel_root.remove(rel_el)
                    removed_any = True
            if removed_any:
                updated_rels[rel_name] = ET.tostring(rel_root, encoding="utf-8", xml_declaration=True)

        if not used_media:
            return 0, 0

        orphans = media_files - used_media
        if not orphans:
            return 0, 0

        pruned_bytes = sum(zin.getinfo(o).file_size for o in orphans)
        with zipfile.ZipFile(tmp_path, "w", compression=zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                if item.filename in orphans:
                    continue
                data = updated_rels.get(item.filename, zin.read(item.filename))
                zout.writestr(item, data)

    os.replace(tmp_path, docx_path)
    return len(orphans), pruned_bytes


if __name__ == "__main__":
    fix_layout()
