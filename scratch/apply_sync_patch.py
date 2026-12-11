import re

with open('docs/Báo Cáo/update_java1_full_sync.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Update import
code = code.replace(
    'from ch2_ui_specs_data import UI_SCREENS_DATA',
    'from ch2_ui_specs_data_6col import UI_SCREENS_6COL_DATA'
)

# 2. Add build_6col_ui_spec_table
old_build_tbl = """def build_ui_spec_table(screen_name, screen_desc, access_desc, component_rows):
    \"\"\"Build Sample-2-style unified UI specification table:
    Rows 0..2: Giao diện / Mô tả / Truy cập (col 0 shaded, cols 1..2 merged).
    Row 3: Đặc tả giao diện (merged 3 cols, bold centered).
    Row 4: Mục | Loại component | Mô tả (1 shaded gray header row).
    Rows 5+: component breakdown rows.
    \"\"\"
    tbl = OxmlElement("w:tbl")
    w0, w1, w2 = UI_SPEC_COL_WIDTHS
    w_span2 = w1 + w2
    w_span3 = w0 + w1 + w2
    style_table_borders_and_layout(tbl, w_span3, UI_SPEC_COL_WIDTHS, ind_val=280)

    def _add_row(cells):
        tr = OxmlElement("w:tr")
        trPr = OxmlElement("w:trPr")
        trPr.append(OxmlElement("w:cantSplit"))
        tr.append(trPr)
        for tc in cells:
            tr.append(tc)
        tbl.append(tr)

    for k, v in (("Giao diện", screen_name), ("Mô tả", screen_desc), ("Truy cập", access_desc)):
        _add_row([
            make_tc(k, w0, bold=True, fill=HOUSE_HEADER_FILL),
            make_tc(v, w_span2, bold=False, fill=None, span=2),
        ])

    _add_row([
        make_tc("Đặc tả giao diện", w_span3, bold=True, fill=None, jc="center", span=3),
    ])

    _add_row([
        make_tc("Mục", w0, bold=True, fill=HOUSE_HEADER_FILL),
        make_tc("Loại component", w1, bold=True, fill=HOUSE_HEADER_FILL),
        make_tc("Mô tả", w2, bold=True, fill=HOUSE_HEADER_FILL),
    ])

    for item_name, comp_type, desc in component_rows:
        _add_row([
            make_tc(item_name, w0, bold=False, fill=None),
            make_tc(comp_type, w1, bold=False, fill=None),
            make_tc(desc, w2, bold=False, fill=None),
        ])

    return tbl"""

new_build_tbl = """UI_SPEC_6COL_WIDTHS = (650, 1850, 1100, 1900, 1400, 2390)  # total 9290 dxa

def build_6col_ui_spec_table(screen_name, source_jsp, url_servlet, actor, ui_design, components_6col):
    \"\"\"Build comprehensive 6-column UI specification table matching actual JSP files.\"\"\"
    tbl = OxmlElement("w:tbl")
    w0, w1, w2, w3, w4, w5 = UI_SPEC_6COL_WIDTHS
    total_w = sum(UI_SPEC_6COL_WIDTHS)
    w_rest = total_w - w0
    style_table_borders_and_layout(tbl, total_w, UI_SPEC_6COL_WIDTHS, ind_val=280)

    def _add_row(cells):
        tr = OxmlElement("w:tr")
        trPr = OxmlElement("w:trPr")
        trPr.append(OxmlElement("w:cantSplit"))
        tr.append(trPr)
        for tc in cells:
            tr.append(tc)
        tbl.append(tr)

    # 5 metadata rows
    meta = [
        ("Tên giao diện", screen_name),
        ("Tập tin nguồn (JSP)", source_jsp),
        ("URL / Servlet", url_servlet),
        ("Tác nhân (Actor)", actor),
        ("Mô tả thiết kế & UI", ui_design),
    ]
    for label, val in meta:
        _add_row([
            make_tc(label, w0, bold=True, fill=HOUSE_HEADER_FILL, sz=17),
            make_tc(val, w_rest, bold=False, fill=None, span=5, sz=17),
        ])

    # Sub-header banner across 6 columns
    _add_row([
        make_tc("BẢNG ĐẶC TẢ CHI TIẾT CÁC THÀNH PHẦN GIAO DIỆN (UI ELEMENTS SPECIFICATION)", total_w, bold=True, fill="F2F4F7", jc="center", span=6, sz=18),
    ])

    # 6-column header
    headers = [
        ("STT", w0),
        ("Tên thành phần / Nhãn hiển thị", w1),
        ("Loại điều khiển", w2),
        ("Định danh kỹ thuật JSP", w3),
        ("Ràng buộc & Mặc định", w4),
        ("Sự kiện / Luồng xử lý khi tương tác", w5),
    ]
    _add_row([
        make_tc(h_text, h_w, bold=True, fill=HOUSE_HEADER_FILL, jc="center" if h_text == "STT" else "left", sz=17)
        for h_text, h_w in headers
    ])

    # Component rows
    for stt, label, ctype, tech_id, constraints, flow in components_6col:
        _add_row([
            make_tc(stt, w0, bold=True, fill=None, jc="center", sz=16),
            make_tc(label, w1, bold=True, fill=None, jc="left", sz=16),
            make_tc(ctype, w2, bold=False, fill=None, jc="left", sz=16),
            make_tc(tech_id, w3, bold=False, fill=None, jc="left", sz=16),
            make_tc(constraints, w4, bold=False, fill=None, jc="left", sz=16),
            make_tc(flow, w5, bold=False, fill=None, jc="left", sz=16),
        ])

    return tbl

def build_ui_spec_table(screen_name, screen_desc, access_desc, component_rows):
    # Backward compatibility wrapper
    return build_6col_ui_spec_table(screen_name, "", "", access_desc, screen_desc, [
        (f"[{i+1}]", name, ctype, "", "", desc) for i, (name, ctype, desc) in enumerate(component_rows)
    ])"""

if old_build_tbl in code:
    code = code.replace(old_build_tbl, new_build_tbl)
    print("[OK] Replaced build_ui_spec_table with build_6col_ui_spec_table")
else:
    print("[WARN] old_build_tbl not found exactly, searching via regex")
    code = re.sub(r'def build_ui_spec_table\(.*?\n(?=def build_test_table)', new_build_tbl + '\n\n', code, flags=re.DOTALL)
    print("[OK] Replaced via regex")

# 3. Update rebuild_chapter_2_section_3 loop
old_ch2_loop = """    for idx, item in enumerate(UI_SCREENS_DATA, 1):
        p_ch3.addprevious(make_h3_p(item["title"], num_id=ch2_num_id, ilvl=1, page_break_before=True))
        build_image_and_caption(
            doc,
            p_ch3,
            item["img_rel"],
            f"Hình {30 + idx}: {item['img_cap']}",
            width_in=5.85,
            max_h=2.70,
            cap_after=10,
        )
        p_ch3.addprevious(make_caption_p(f"Bảng {34 + idx}: {item['tbl_cap']}", space_before=4, space_after=10, keep_next=True))
        p_ch3.addprevious(build_ui_spec_table(
            item["screen_name"],
            item["screen_desc"],
            item["access_desc"],
            item["components"],
        ))"""

new_ch2_loop = """    for idx, item in enumerate(UI_SCREENS_6COL_DATA, 1):
        p_ch3.addprevious(make_h3_p(item["title"], num_id=ch2_num_id, ilvl=1, page_break_before=True))
        build_image_and_caption(
            doc,
            p_ch3,
            item["img_rel"],
            f"Hình {30 + idx}: {item['img_cap']}",
            width_in=5.85,
            max_h=2.70,
            cap_after=10,
        )
        p_ch3.addprevious(make_caption_p(f"Bảng {34 + idx}: {item['tbl_cap']}", space_before=4, space_after=10, keep_next=True))
        p_ch3.addprevious(build_6col_ui_spec_table(
            item["screen_name"],
            item["source_jsp"],
            item["url_servlet"],
            item["actor"],
            item["ui_design"],
            item["components_6col"],
        ))"""

if old_ch2_loop in code:
    code = code.replace(old_ch2_loop, new_ch2_loop)
    print("[OK] Replaced ch2 loop with UI_SCREENS_6COL_DATA")
else:
    print("[WARN] old_ch2_loop not found exactly, searching via regex")
    code = re.sub(r'for idx, item in enumerate\(UI_SCREENS_DATA, 1\):.*?(?=\n\s+p_ch3\.addprevious\(make_sect_break_p\(\)\))', new_ch2_loop, code, flags=re.DOTALL)
    print("[OK] Replaced ch2 loop via regex")

# 4. Fix is_toc_row in attach_bookmarks_and_rebuild_tocs
old_is_toc = 'is_toc_row = tabs is not None and len(el.xpath(\'.//*[local-name()="instrText"]\')) > 0'
new_is_toc = 'is_toc_row = (tabs is not None) or bool(el.xpath(\'.//*[local-name()="instrText" or local-name()="fldSimple"]\'))'
if old_is_toc in code:
    code = code.replace(old_is_toc, new_is_toc)
    print("[OK] Replaced is_toc_row check")

with open('docs/Báo Cáo/update_java1_full_sync.py', 'w', encoding='utf-8') as f:
    f.write(code)

print("[DONE] Successfully patched update_java1_full_sync.py")
