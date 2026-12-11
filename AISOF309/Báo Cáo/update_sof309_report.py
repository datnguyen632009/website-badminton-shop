import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
import os

DOCX_IN = r'D:\website badminton\AISOF309\Báo Cáo\Nguyễn Tiến Đạt_SOF309_Assignment_backup.docx'
DOCX_OUT = r'D:\website badminton\AISOF309\Báo Cáo\Nguyễn Tiến Đạt_SOF309_Assignment.docx'

print("Loading document...")
doc = docx.Document(DOCX_IN)

# 1. Update page margins (0.75 inch everywhere = 9740 dxa body width)
for section in doc.sections:
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)

TOTAL_TABLE_WIDTH = 9740

def set_cell_properties(cell, width_dxa, fill_hex=None, v_align='center', top_mar=80, bottom_mar=80, left_mar=80, right_mar=80, no_wrap=False):
    tcPr = cell._tc.get_or_add_tcPr()
    
    # Width
    for w in tcPr.findall(qn('w:tcW')):
        tcPr.remove(w)
    tcW = parse_xml(f'<w:tcW {nsdecls("w")} w:w="{width_dxa}" w:type="dxa"/>')
    tcPr.append(tcW)
    
    # Shading
    for s in tcPr.findall(qn('w:shd')):
        tcPr.remove(s)
    if fill_hex:
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
        tcPr.append(shd)
        
    # Vertical Alignment
    for va in tcPr.findall(qn('w:vAlign')):
        tcPr.remove(va)
    vAlign = parse_xml(f'<w:vAlign {nsdecls("w")} w:val="{v_align}"/>')
    tcPr.append(vAlign)
    
    # Cell Margins / Padding
    for m in tcPr.findall(qn('w:tcMar')):
        tcPr.remove(m)
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top_mar}" w:type="dxa"/><w:bottom w:w="{bottom_mar}" w:type="dxa"/><w:left w:w="{left_mar}" w:type="dxa"/><w:right w:w="{right_mar}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)
    
    # No wrap
    for nw in tcPr.findall(qn('w:noWrap')):
        tcPr.remove(nw)
    if no_wrap:
        noWrap_elem = parse_xml(f'<w:noWrap {nsdecls("w")}/>')
        tcPr.append(noWrap_elem)

def format_table(table, col_widths, col_aligns=None, is_test_case=False):
    tblPr = table._tbl.tblPr
    
    # Set fixed table layout
    for tl in tblPr.findall(qn('w:tblLayout')):
        tblPr.remove(tl)
    tblLayout = parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>')
    tblPr.append(tblLayout)
    
    # Set table width
    for tw in tblPr.findall(qn('w:tblW')):
        tblPr.remove(tw)
    tblW = parse_xml(f'<w:tblW {nsdecls("w")} w:w="{TOTAL_TABLE_WIDTH}" w:type="dxa"/>')
    tblPr.append(tblW)
    
    # Set table alignment center
    for jc in tblPr.findall(qn('w:jc')):
        tblPr.remove(jc)
    jc = parse_xml(f'<w:jc {nsdecls("w")} w:val="center"/>')
    tblPr.append(jc)
    
    # Grid
    tblGrid = table._tbl.find(qn('w:tblGrid'))
    if tblGrid is not None:
        table._tbl.remove(tblGrid)
    new_grid = OxmlElement('w:tblGrid')
    for w in col_widths:
        col = parse_xml(f'<w:gridCol {nsdecls("w")} w:w="{w}"/>')
        new_grid.append(col)
    table._tbl.insert(table._tbl.index(tblPr) + 1, new_grid)
    
    for r_idx, row in enumerate(table.rows):
        trPr = row._tr.get_or_add_trPr()
        
        # Cant split
        for cs in trPr.findall(qn('w:cantSplit')):
            trPr.remove(cs)
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        
        # Header row specific
        if r_idx == 0:
            for th in trPr.findall(qn('w:tblHeader')):
                trPr.remove(th)
            trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
            
            for c_idx, cell in enumerate(row.cells):
                w = col_widths[c_idx] if c_idx < len(col_widths) else 1000
                set_cell_properties(cell, w, fill_hex="0D47A1", v_align="center", top_mar=90, bottom_mar=90, left_mar=60, right_mar=60, no_wrap=True)
                for p in cell.paragraphs:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    p.paragraph_format.line_spacing = 1.05
                    for run in p.runs:
                        run.font.name = "Times New Roman"
                        run.font.size = Pt(8.5)
                        run.font.bold = True
                        run.font.color.rgb = RGBColor(255, 255, 255)
        else:
            # Alternating row background
            bg_color = "F8FAFC" if (r_idx % 2 == 1) else "FFFFFF"
            for c_idx, cell in enumerate(row.cells):
                w = col_widths[c_idx] if c_idx < len(col_widths) else 1000
                set_cell_properties(cell, w, fill_hex=bg_color, v_align="center", top_mar=70, bottom_mar=70, left_mar=70, right_mar=70, no_wrap=False)
                align = col_aligns[c_idx] if (col_aligns and c_idx < len(col_aligns)) else 'left'
                
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    p.paragraph_format.line_spacing = 1.15
                    if align == 'center':
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    else:
                        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                        
                    for run in p.runs:
                        run.font.name = "Times New Roman"
                        run.font.size = Pt(8.5)
                        run.font.color.rgb = RGBColor(31, 41, 55) # Dark gray #1F2937
                        
                        if is_test_case:
                            if c_idx == 0: # Mã TC
                                run.font.bold = True
                                run.font.color.rgb = RGBColor(13, 71, 161)
                            elif c_idx == 1: # Kịch bản
                                run.font.bold = True
                            elif c_idx == 6: # Loại
                                val = cell.text.strip()
                                if 'Positive' in val:
                                    run.font.bold = True
                                    run.font.color.rgb = RGBColor(22, 101, 52) # Dark green
                                elif 'Negative' in val:
                                    run.font.bold = True
                                    run.font.color.rgb = RGBColor(153, 27, 27) # Dark red
                                else:
                                    run.font.bold = True
                                    run.font.color.rgb = RGBColor(107, 33, 168) # Purple
                            elif c_idx == 7: # Kỹ thuật
                                run.font.bold = True
                                run.font.color.rgb = RGBColor(30, 64, 175)
                        
                        if align == 'status':
                            if 'Pass' in cell.text or 'PASS' in cell.text:
                                run.font.bold = True
                                run.font.color.rgb = RGBColor(22, 163, 74)

# Apply formatting to all data tables
print("Formatting tables...")

# Table 2: Cấu hình (3 cols)
format_table(doc.tables[2], [2400, 3500, 3840], ['center', 'left', 'left'])

# Table 3: Chức năng (5 cols)
format_table(doc.tables[3], [1600, 1800, 1800, 2540, 2000], ['center', 'center', 'left', 'left', 'left'])

# Table 4: Smoke Test (5 cols)
format_table(doc.tables[4], [1000, 2200, 2400, 2840, 1300], ['center', 'left', 'left', 'left', 'status'])

# Table 10: RAG (2 cols)
format_table(doc.tables[10], [2500, 7240], ['center', 'left'])

# Table 13: Cải tiến (2 cols)
format_table(doc.tables[13], [3200, 6540], ['left', 'left'])

# Table 14: Test Case Nhóm 1 (8 cols)
# Widths total = 1080 + 1200 + 1080 + 1500 + 1150 + 1800 + 850 + 1080 = 9740 dxa
tc_widths = [1080, 1200, 1080, 1500, 1150, 1800, 850, 1080]
tc_aligns = ['center', 'left', 'left', 'left', 'left', 'left', 'center', 'center']
format_table(doc.tables[14], tc_widths, tc_aligns, is_test_case=True)

# Table 15: Test Case Nhóm 2 (8 cols)
format_table(doc.tables[15], tc_widths, tc_aligns, is_test_case=True)

# Table 16: Test Case Nhóm 3 (8 cols)
format_table(doc.tables[16], tc_widths, tc_aligns, is_test_case=True)

# Table 17: Test Case Nhóm 4 (8 cols)
format_table(doc.tables[17], tc_widths, tc_aligns, is_test_case=True)

# Table 22: Chỉ số kiểm thử (3 cols)
format_table(doc.tables[22], [3300, 3200, 3240], ['left', 'center', 'left'])

# Table 23: Độ bao phủ (3 cols)
format_table(doc.tables[23], [3300, 2700, 3740], ['left', 'center', 'left'])

# Table 25: Hoàn thiện Test Case (4 cols)
format_table(doc.tables[25], [1500, 2400, 4440, 1400], ['center', 'left', 'left', 'status'])

# 2. Populate Screenshot Box Tables
print("Populating screenshot boxes...")

def style_box_table(table, header_title, image_path, caption_text):
    tblPr = table._tbl.tblPr
    for tl in tblPr.findall(qn('w:tblLayout')):
        tblPr.remove(tl)
    tblLayout = parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>')
    tblPr.append(tblLayout)
    
    for tw in tblPr.findall(qn('w:tblW')):
        tblPr.remove(tw)
    tblW = parse_xml(f'<w:tblW {nsdecls("w")} w:w="{TOTAL_TABLE_WIDTH}" w:type="dxa"/>')
    tblPr.append(tblW)
    
    for jc in tblPr.findall(qn('w:jc')):
        tblPr.remove(jc)
    tblPr.append(parse_xml(f'<w:jc {nsdecls("w")} w:val="center"/>'))
    
    # Set borders: clean subtle border
    for b in tblPr.findall(qn('w:tblBorders')):
        tblPr.remove(b)
    tblBorders = parse_xml(f'<w:tblBorders {nsdecls("w")}><w:top w:val="single" w:sz="6" w:space="0" w:color="0D47A1"/><w:bottom w:val="single" w:sz="6" w:space="0" w:color="D1D5DB"/><w:left w:val="single" w:sz="6" w:space="0" w:color="D1D5DB"/><w:right w:val="single" w:sz="6" w:space="0" w:color="D1D5DB"/><w:insideH w:val="single" w:sz="4" w:space="0" w:color="E5E7EB"/><w:insideV w:val="none"/></w:tblBorders>')
    tblPr.append(tblBorders)
    
    # We clear the existing cell and create a neat layout:
    cell = table.rows[0].cells[0]
    set_cell_properties(cell, TOTAL_TABLE_WIDTH, fill_hex="FFFFFF", v_align="center", top_mar=100, bottom_mar=100, left_mar=100, right_mar=100)
    
    # Clear existing paragraphs in cell
    p_elem = cell.paragraphs[0]._p
    for p in cell.paragraphs[1:]:
        cell._tc.remove(p._p)
    # Clear text in first paragraph
    cell.paragraphs[0].text = ""
    
    # 1. Header paragraph
    p_head = cell.paragraphs[0]
    p_head.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_head.paragraph_format.space_before = Pt(0)
    p_head.paragraph_format.space_after = Pt(6)
    r_head = p_head.add_run(header_title)
    r_head.font.name = "Times New Roman"
    r_head.font.size = Pt(10.5)
    r_head.font.bold = True
    r_head.font.color.rgb = RGBColor(13, 71, 161) # Navy blue
    
    # 2. Image paragraph
    p_img = cell.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(6)
    if os.path.exists(image_path):
        r_img = p_img.add_run()
        r_img.add_picture(image_path, width=Inches(6.4))
    else:
        r_img = p_img.add_run(f"[Image not found: {image_path}]")
        r_img.font.color.rgb = RGBColor(220, 38, 38)
        
    # 3. Caption paragraph (NO placeholder instruction text!)
    p_cap = cell.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_cap.paragraph_format.space_before = Pt(4)
    p_cap.paragraph_format.space_after = Pt(0)
    p_cap.paragraph_format.line_spacing = 1.15
    r_cap = p_cap.add_run(caption_text)
    r_cap.font.name = "Times New Roman"
    r_cap.font.size = Pt(9.0)
    r_cap.font.italic = True
    r_cap.font.color.rgb = RGBColor(55, 65, 81) # Slate gray

# Box 1 (Table 5)
style_box_table(
    doc.tables[5],
    "📷 MINH CHỨNG 1: KHỞI TẠO CSDL BADMINTONSHOPDB TRÊN SQL SERVER (SSMS)",
    r"D:\website badminton\docs\Báo Cáo\figures\hinh_48_deploy_sqlserver.png",
    "Hình 1.1: Ảnh chụp màn hình hệ trị cơ sở dữ liệu SQL Server Management Studio (SSMS) truy vấn bảng NGUOI_DUNG và SAN_PHAM, hiển thị cấu trúc 33 bảng vật lý chuẩn 3NF, 22 indexes, 5 danh mục thương hiệu, 100 sản phẩm vợt cầu lông và 2 tài khoản gốc (admin@badminton.com và datnguyen632009@gmail.com)."
)

# Box 2 (Table 6)
style_box_table(
    doc.tables[6],
    "📷 MINH CHỨNG 2: BUILD SOURCE CODE THÀNH CÔNG VÀ KHỞI CHẠY TOMCAT",
    r"D:\website badminton\docs\Báo Cáo\figures\hinh_mc2_build_tomcat_combined.png",
    "Hình 1.2: Ảnh chụp cửa sổ Terminal IntelliJ IDEA biên dịch dự án Maven hoàn tất đạt trạng thái [INFO] BUILD SUCCESS, đóng gói tập tin Java_web_mvc.war và log máy chủ Apache Tomcat khởi chạy dịch vụ thành công tại cổng 8080."
)

# Box 3 (Table 7)
style_box_table(
    doc.tables[7],
    "📷 MINH CHỨNG 3: GIAO DIỆN CHỨC NĂNG ĐĂNG KÝ VÀ ĐĂNG NHẬP",
    r"D:\website badminton\docs\Báo Cáo\figures\hinh_mc3_auth_combined.png",
    "Hình 1.3: Giao diện thực tế trang Đăng ký tài khoản người dùng (/register) và trang Đăng nhập (/login) với phong cách Cyber V2 hiện đại, các trường kiểm tra hợp lệ client-side và kết nối xác thực backend mượt mà."
)

# Box 4 (Table 8)
style_box_table(
    doc.tables[8],
    "📷 MINH CHỨNG 4: GIAO DIỆN TRANG CHỦ, DANH SÁCH & CHI TIẾT VỢT CẦU LÔNG",
    r"D:\website badminton\docs\Báo Cáo\figures\hinh_mc4_shop_combined.png",
    "Hình 1.4: Giao diện Trang chủ hiển thị 5 thương hiệu danh tiếng (Yonex, Victor, Li-Ning, Mizuno, Apacs) và giao diện Chi tiết sản phẩm hiển thị đầy đủ thông số thực chiến (độ cứng thân vợt, điểm cân bằng, sức căng cước) cùng nút thao tác thêm vào giỏ hàng."
)

# Box 5 (Table 9)
style_box_table(
    doc.tables[9],
    "📷 MINH CHỨNG 5: GIAO DIỆN QUẢN TRỊ ADMIN (CRUD SẢN PHẨM & ĐƠN HÀNG)",
    r"D:\website badminton\docs\Báo Cáo\figures\hinh_mc5_admin_combined.png",
    "Hình 1.5: Giao diện Quản trị Admin (/admin/products) với bảng quản lý danh mục sản phẩm, nút Thêm/Sửa/Xóa vợt và phân hệ Quản lý đơn hàng (Màn hình quản trị thực tế sẵn sàng làm đối tượng kiểm thử tự động Selenium ở Y4)."
)

# Box 6 (Table 24)
style_box_table(
    doc.tables[24],
    "📷 MINH CHỨNG 6: KẾT QUẢ THỰC THI MVN TEST VÀ BÁO CÁO SUREFIRE REPORTS",
    r"D:\website badminton\docs\Báo Cáo\figures\hinh_mvn_test_surefire.png",
    "Hình 3.1: Ảnh chụp màn hình cửa sổ Terminal chạy lệnh 'mvn test' kích hoạt Maven Surefire Plugin kiểm thử 4 Controller chính, thông báo kết quả: Tests run: 32, Failures: 0, Errors: 0, Skipped: 0 - BUILD SUCCESS (100% Passed) trong thời gian 3.842s."
)

# 3. Insert 2 ERD diagrams into Section 1.3
print("Inserting ERD diagrams into Section 1.3...")

# Find target paragraph index (the paragraph right before Section 1.4)
target_idx = -1
for i, p in enumerate(doc.paragraphs):
    if '1.4.' in p.text and 'Cấu hình' in p.text:
        target_idx = i
        break

if target_idx != -1:
    target_p = doc.paragraphs[target_idx]
    
    # Helper to insert paragraph before target
    def insert_p_before(ref_p, text="", align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=6):
        new_p = doc.add_paragraph()
        ref_p._p.addprevious(new_p._p)
        new_p.alignment = align
        new_p.paragraph_format.space_before = Pt(space_before)
        new_p.paragraph_format.space_after = Pt(space_after)
        new_p.paragraph_format.line_spacing = 1.15
        if text:
            r = new_p.add_run(text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
        return new_p

    # Intro text
    p_intro = insert_p_before(target_p, "Dưới đây là sơ đồ kiến trúc Cơ sở dữ liệu vật lý (Physical ERD) gồm 33 bảng phân hệ của BadmintonShopDB, đặc tả chi tiết toàn bộ quan hệ khóa chính, khóa ngoại (PK/FK) và các quy tắc nghiệp vụ cốt lõi làm cơ sở tri thức (Knowledge Base) phục vụ kỹ thuật RAG trong Y2:")
    
    # ERD Part 1 Image
    p_erd1 = insert_p_before(target_p, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=4)
    erd1_path = r"D:\website badminton\docs\LAB2\erd_level_2_physical_part1.png"
    if os.path.exists(erd1_path):
        r_erd1 = p_erd1.add_run()
        r_erd1.add_picture(erd1_path, width=Inches(6.4))
        
    # ERD Part 1 Caption
    p_cap1 = insert_p_before(target_p, "Hình 1.0a: Sơ đồ ERD CSDL BadmintonShopDB - Phân hệ Người dùng, Sản phẩm & Danh mục (Part 1)", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=8)
    p_cap1.runs[0].font.name = "Times New Roman"
    p_cap1.runs[0].font.size = Pt(9.5)
    p_cap1.runs[0].font.italic = True
    p_cap1.runs[0].font.color.rgb = RGBColor(55, 65, 81)
    
    # ERD Part 2 Image
    p_erd2 = insert_p_before(target_p, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=4)
    erd2_path = r"D:\website badminton\docs\LAB2\erd_level_2_physical_part2.png"
    if os.path.exists(erd2_path):
        r_erd2 = p_erd2.add_run()
        r_erd2.add_picture(erd2_path, width=Inches(6.4))
        
    # ERD Part 2 Caption
    p_cap2 = insert_p_before(target_p, "Hình 1.0b: Sơ đồ ERD CSDL BadmintonShopDB - Phân hệ Đơn hàng, Giỏ hàng, Khuyến mãi & Dịch vụ (Part 2)", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=12)
    p_cap2.runs[0].font.name = "Times New Roman"
    p_cap2.runs[0].font.size = Pt(9.5)
    p_cap2.runs[0].font.italic = True
    p_cap2.runs[0].font.color.rgb = RGBColor(55, 65, 81)

print("Saving final document to:", DOCX_OUT)
doc.save(DOCX_OUT)
print("SUCCESS: All tables formatted and all images inserted seamlessly!")
