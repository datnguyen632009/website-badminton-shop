# -*- coding: utf-8 -*-
import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

OUT_DIR = "docs/LAB2"
OUT_DOCX = os.path.join(OUT_DIR, "LAB2.docx")
OUT_MD = os.path.join(OUT_DIR, "BAO_CAO_LAB_2_DU_AN_JAVA_1.md")

def set_table_borders(table, color="CCCCCC", sz="4"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>\n'
        f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>\n'
        f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>\n'
        f'  <w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>\n'
        f'  <w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>\n'
        f'  <w:left w:val="single" w:sz="6" w:space="0" w:color="000000"/>\n'
        f'  <w:right w:val="single" w:sz="6" w:space="0" w:color="000000"/>\n'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def update_documents():
    doc = docx.Document()

    # Thiết lập khổ giấy A4 và lề chuẩn đồ án (0.8 inch = ~2.0 cm)
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)

    # Style mặc định Times New Roman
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

    def add_image_with_caption(img_path, caption_text, width_inches=6.4):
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

    # ==============================================================
    # HEADER & THÔNG TIN DỰ ÁN
    # ==============================================================
    p_main = doc.add_paragraph()
    p_main.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_main.paragraph_format.space_before = Pt(4)
    p_main.paragraph_format.space_after = Pt(4)
    r_main = p_main.add_run("BÁO CÁO THỰC HÀNH LAB 2 - DỰ ÁN JAVA 1 (JAV102)")
    r_main.bold = True
    r_main.font.size = Pt(17)
    r_main.font.color.rgb = RGBColor(0, 51, 153)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(12)
    r_sub = p_sub.add_run("ĐỀ TÀI: THIẾT KẾ CƠ SỞ DỮ LIỆU QUAN HỆ (ERD) VÀ MÔ HÌNH KIẾN TRÚC TRIỂN KHAI\nHỆ THỐNG WEBSITE BÁN VỢT CẦU LÔNG (BADMINTON SHOP)")
    r_sub.bold = True
    r_sub.font.size = Pt(13.5)
    r_sub.font.color.rgb = RGBColor(178, 34, 34)

    # 1. BẢNG THÔNG TIN MÔN HỌC (4x2)
    table_info = doc.add_table(rows=4, cols=2)
    table_info.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table_info, color="B0B0B0", sz="4")

    info_rows = [
        ("Môn học:", "Dự án Java 1 (Java Servlet, JSP, MVC, SQL Server)"),
        ("Mã môn Học :", "JAV102 - Học kỳ Fall"),
        ("Tác nhân phân tích:", "Khách vãng lai (Guest), Khách hàng (Customer), Quản trị viên (Admin)"),
        ("Kiến trúc hệ thống:", "Mô hình 3 tầng (3-Tier) - Web Server Tomcat 10+ - SQL Server Database")
    ]
    for idx, (label, val) in enumerate(info_rows):
        row = table_info.rows[idx]
        cell_l, cell_r = row.cells[0], row.cells[1]
        cell_l.width = Inches(2.3)
        cell_r.width = Inches(4.3)
        
        pl = cell_l.paragraphs[0]
        pl.paragraph_format.space_after = Pt(2)
        rl = pl.add_run(label)
        rl.bold = True
        rl.font.size = Pt(11)
        
        pr = cell_r.paragraphs[0]
        pr.paragraph_format.space_after = Pt(2)
        rr = pr.add_run(val)
        rr.font.size = Pt(11)

    # Khoảng cách giữa 2 bảng
    p_space = doc.add_paragraph()
    p_space.paragraph_format.space_before = Pt(6)
    p_space.paragraph_format.space_after = Pt(2)
    r_team = p_space.add_run("DANH SÁCH THÀNH VIÊN NHÓM 6 THỰC HIỆN:")
    r_team.bold = True
    r_team.font.size = Pt(11.5)
    r_team.font.color.rgb = RGBColor(0, 51, 102)

    # 2. BẢNG DANH SÁCH THÀNH VIÊN NHÓM 6 (4 CỘT X 4 DÒNG)
    table_team = doc.add_table(rows=4, cols=4)
    table_team.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table_team, color="888888", sz="5")

    team_data = [
        ("STT", "Chức vụ", "MSSV", "Họ Và Tên"),
        ("1", "Nhóm Trưởng", "TD 01666", "Nguyễn Tiến Đạt"),
        ("2", "Thành Viên", "TD 01725", "Nguyễn Tấn Hưng"),
        ("3", "Thành Viên", "TD 01722", "Nguyễn Văn Phong")
    ]
    
    col_widths = [Inches(0.8), Inches(1.8), Inches(1.6), Inches(2.4)]
    
    for r_idx, row_vals in enumerate(team_data):
        row = table_team.rows[r_idx]
        is_header = (r_idx == 0)
        for c_idx, val in enumerate(row_vals):
            cell = row.cells[c_idx]
            cell.width = col_widths[c_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if is_header:
                set_cell_background(cell, "E6F0FA")
            
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(2)
            if c_idx < 3:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            
            run = p.add_run(val)
            run.font.name = 'Times New Roman'
            run.font.size = Pt(11)
            if is_header or r_idx == 1:
                run.bold = True

    # Phân cách
    p_sep = doc.add_paragraph()
    p_sep.paragraph_format.space_before = Pt(4)
    p_sep.paragraph_format.space_after = Pt(8)
    r_sep = p_sep.add_run("―" * 55)
    r_sep.font.color.rgb = RGBColor(180, 180, 180)

    # ==============================================================
    # BÀI 1: XÁC ĐỊNH ENTITY & RELATIONSHIP
    # ==============================================================
    add_h1("BÀI 1 (2 ĐIỂM): XÁC ĐỊNH ENTITY & RELATIONSHIP")
    p = doc.add_paragraph()
    p.add_run("Dựa trên đề xuất phân tích nghiệp vụ thực tế của hệ thống Website Bán Vợt Cầu Lông Badminton Shop và mã nguồn cơ sở dữ liệu Microsoft SQL Server (database.sql), nhóm tiến hành xác định danh mục các thực thể cốt lõi, thuộc tính chuẩn hóa và các mối quan hệ nghiệp vụ hai chiều:")

    add_h2("1.1. Danh sách các Thực thể (Entities) chính và Thuộc tính chi tiết (5 - 7 thuộc tính/entity)")

    entities_info = [
        ("1. users / NGUOI_DUNG (Người dùng hệ thống)", [
            ("id", "int identity", "PK - Mã định danh duy nhất người dùng."),
            ("email", "varchar(100) unique", "Email đăng nhập, ràng buộc UNIQUE, định dạng Regex chuẩn."),
            ("password", "varchar(255)", "Mật khẩu băm một chiều an toàn bằng thuật toán BCrypt."),
            ("full_name", "nvarchar(100)", "Họ và tên đầy đủ của khách hàng/nhân viên/quản trị viên."),
            ("phone", "varchar(15) unique", "Số điện thoại liên hệ nhận hàng/bàn giao vợt."),
            ("role", "varchar(20)", "Phân quyền RBAC: 'Admin', 'Staff', 'Customer'."),
            ("credit_limit", "decimal(18,2)", "Hạn mức ví công nợ B2B được cấp cho CLB/khách VIP."),
            ("credit_balance", "decimal(18,2)", "Số dư công nợ hiện tại."),
            ("active", "bit", "Trạng thái kích hoạt tài khoản (1: Hoạt động, 0: Khóa).")
        ]),
        ("2. categories / DANH_MUC (Danh mục phân loại sản phẩm)", [
            ("id", "int identity", "PK - Mã định danh danh mục hàng hóa."),
            ("name", "nvarchar(250)", "Tên danh mục: Vợt cầu lông, Cước đan vợt, Quấn cán, Giày..."),
            ("description", "nvarchar(500)", "Mô tả chi tiết phân loại và chính sách bảo hành theo nhóm."),
            ("active", "bit", "Trạng thái hiển thị danh mục trên menu website (1: Hiện, 0: Ẩn).")
        ]),
        ("3. products / SAN_PHAM (Kho 100 mẫu vợt cầu lông thực chiến)", [
            ("id", "int identity", "PK - Mã định danh sản phẩm vợt/phụ kiện."),
            ("name", "nvarchar(250)", "Tên thương mại: Yonex Astrox 100ZZ, Victor Thruster K, Lining Axforce..."),
            ("price", "decimal(18,2)", "Giá bán niêm yết chính hãng (VND)."),
            ("stock_quantity", "int", "Số lượng vợt tồn kho thực tế sẵn sàng xuất bán."),
            ("weight_u", "varchar(10)", "Thông số trọng lượng thực chiến: 3U (88g), 4U (83g), 5U (78g)."),
            ("grip_g", "varchar(10)", "Chu vi cán cầm: G5, G6."),
            ("balance_point_mm", "int", "Điểm cân bằng mm: Head Heavy (Nặng đầu), Even, Head Light."),
            ("max_tension_lbs", "int", "Mức căng cước tối đa khung vợt chịu được (20 - 32 lbs)."),
            ("shaft_flexibility", "nvarchar(50)", "Độ cứng thân vợt: Dẻo, Trung bình, Cứng."),
            ("image", "nvarchar(250)", "Đường dẫn hình ảnh chính hãng độ phân giải cao."),
            ("category_id", "int", "FK - Tham chiếu đến bảng categories(id).")
        ]),
        ("4. orders / DON_HANG (Đơn hàng mua sắm)", [
            ("id", "int identity", "PK - Mã định danh duy nhất của đơn hàng."),
            ("code", "varchar(20) unique", "Mã tra cứu đơn hàng (Ví dụ: DH-2026-001)."),
            ("total", "decimal(18,2)", "Tổng giá trị thanh toán của đơn sau khi trừ khuyến mãi."),
            ("shipping_address", "nvarchar(255)", "Địa chỉ chi tiết nhận hàng của khách."),
            ("shipping_phone", "varchar(15)", "Số điện thoại người nhận hàng."),
            ("payment_method", "varchar(50)", "Hình thức: 'COD', 'VietQR', 'Ví công nợ B2B'."),
            ("status", "varchar(30)", "Trạng thái: 'Chờ xác nhận', 'Đang xử lý', 'Đang giao', 'Hoàn tất'."),
            ("created_at", "datetime", "Thời điểm đặt hàng."),
            ("user_id", "int", "FK - Tham chiếu người mua users(id)."),
            ("voucher_id", "int", "FK - Tham chiếu voucher vouchers(id), cho phép NULL.")
        ]),
        ("5. order_details / CHI_TIET_DON_HANG (Chi tiết các mặt hàng trong đơn)", [
            ("id", "int identity", "PK - Mã dòng chi tiết đơn hàng."),
            ("quantity", "int", "Số lượng vợt đặt mua (ràng buộc CHECK quantity > 0)."),
            ("price", "decimal(18,2)", "Giá bán tại thời điểm mua (Snapshot Price - tránh sai lệch sau này)."),
            ("order_id", "int", "FK - Tham chiếu bảng orders(id) ON DELETE CASCADE."),
            ("product_id", "int", "FK - Tham chiếu bảng products(id).")
        ]),
        ("6. payments / THANH_TOAN (Giao dịch tài chính thanh toán)", [
            ("id", "int identity", "PK - Mã định danh giao dịch thanh toán."),
            ("transaction_code", "varchar(100)", "Mã tra cứu giao dịch ngân hàng / VietQR Transfer ID."),
            ("amount", "decimal(18,2)", "Số tiền thực tế khách đã thanh toán."),
            ("payment_method", "varchar(50)", "Kênh thanh toán thực tế (VietQR, COD, Chuyển khoản, Ví)."),
            ("status", "varchar(30)", "Trạng thái giao dịch: 'Chờ thanh toán', 'Đã thanh toán', 'Thất bại'."),
            ("payment_time", "datetime", "Thời điểm giao dịch thành công."),
            ("order_id", "int", "FK, UNIQUE - Tham chiếu 1-1 với đơn hàng orders(id).")
        ]),
        ("7. warranties / BAO_HANH_SAN_PHAM (Bảo hành điện tử theo mã khắc Laser FRS)", [
            ("id", "int identity", "PK - Mã hồ sơ bảo hành điện tử."),
            ("serial_cone_code", "varchar(100) unique", "Mã khắc Laser trên nón vợt (Cone Code FRS) - UNIQUE."),
            ("racket_name", "nvarchar(200)", "Tên cây vợt được kích hoạt bảo hành."),
            ("activated_date", "datetime", "Thời điểm kích hoạt bảo hành điện tử chính hãng."),
            ("duration_months", "int", "Thời gian bảo hành theo tháng (12 tháng tiêu chuẩn)."),
            ("status", "varchar(30)", "Trạng thái: 'Còn hạn', 'Hết hạn', 'Từ chối (nứt lún sườn)'."),
            ("product_id", "int", "FK - Tham chiếu mẫu vợt products(id)."),
            ("order_id", "int", "FK - Tham chiếu đơn hàng orders(id).")
        ]),
        ("8. stringing_services / DICH_VU_DAN_CUOC (Dịch vụ kỹ thuật căng cước vợt theo lbs)", [
            ("id", "int identity", "PK - Mã phiếu tiếp nhận căng cước."),
            ("customer_name", "nvarchar(150)", "Họ tên khách hàng yêu cầu đan vợt."),
            ("phone", "varchar(15)", "Số điện thoại khách hàng nhận tin thông báo."),
            ("racket_name", "nvarchar(200)", "Tên cây vợt mang tới đan."),
            ("string_type", "nvarchar(100)", "Loại cước lựa chọn: Yonex BG65, BG65Ti, BG80, BG66 Ultimax."),
            ("tension_lbs", "decimal(4,1)", "Lực căng yêu cầu (20.0 - 30.0 lbs, ví dụ: 24.5 lbs)."),
            ("knot_pattern", "nvarchar(50)", "Kỹ thuật đan: '4 nút Yonex chuẩn giải', '2 nút truyền thống'."),
            ("price", "decimal(18,2)", "Tiền công đan + tiền cước."),
            ("appointment_time", "datetime", "Khung giờ hẹn bàn giao vợt cho khách tại cửa hàng."),
            ("status", "varchar(30)", "Trạng thái: 'Đã nhận', 'Đang đan', 'Đã xong', 'Đã bàn giao'."),
            ("customer_id", "int", "FK - Tham chiếu khách hàng users(id).")
        ]),
        ("9. invoices / HOA_DON (Hóa đơn điện tử chuẩn FRS)", [
            ("id", "int identity", "PK - Mã định danh hóa đơn GTGT."),
            ("invoice_no", "varchar(50) unique", "Số hóa đơn chính thức (UNIQUE, tăng tuần tự)."),
            ("form_no", "varchar(20)", "Ký hiệu mẫu số hóa đơn điện tử: '01GTKT0/001'."),
            ("sign_no", "varchar(20)", "Ký hiệu phát hành hóa đơn: 'SM/26E'."),
            ("lookup_code", "varchar(50) unique", "Mã bảo mật tra cứu hóa đơn trực tuyến trên cổng FRS."),
            ("total_amount", "decimal(18,2)", "Tổng tiền thanh toán cuối cùng trên hóa đơn."),
            ("issued_date", "datetime", "Thời điểm lập hóa đơn điện tử."),
            ("order_id", "int", "FK, UNIQUE - Ràng buộc 1-1 với orders(id).")
        ]),
        ("10. vouchers / MA_GIAM_GIA (Voucher khuyến mãi)", [
            ("id", "int identity", "PK - Mã voucher trong hệ thống."),
            ("code", "varchar(50) unique", "Mã coupon nhập lúc thanh toán: 'YONEX2026', 'TRIANVIP'."),
            ("discount_val", "decimal(18,2)", "Giá trị tiền mặt giảm hoặc % giảm giá."),
            ("discount_type", "int", "0: Giảm trừ tiền mặt trực tiếp (VND), 1: Giảm theo phần trăm (%)."),
            ("min_order_amount", "decimal(18,2)", "Giá trị đơn hàng tối thiểu để được áp dụng voucher."),
            ("max_uses", "int", "Số lượng phát hành tối đa của voucher."),
            ("used_count", "int", "Số lượt đã áp dụng thành công."),
            ("expired_at", "datetime", "Thời hạn kết thúc hiệu lực của chương trình khuyến mãi.")
        ]),
        ("11. suppliers / NHA_CUNG_CAP (Nhà phân phối cung ứng)", [
            ("id", "int identity", "PK - Mã nhà phân phối ủy quyền."),
            ("code", "nvarchar(50) unique", "Mã ký hiệu nhà cung ứng (VD: 'NCC-YONEX-VN')."),
            ("name", "nvarchar(255)", "Tên nhà phân phối chính thức: Sunrise Sports, Lining VN..."),
            ("phone", "varchar(20)", "Đường dây nóng đại diện kinh doanh."),
            ("email", "varchar(100)", "Email đặt hàng nhập khẩu chính ngạch."),
            ("address", "nvarchar(500)", "Địa chỉ trụ sở văn phòng nhà phân phối.")
        ]),
        ("12. import_receipts / PHIEU_NHAP_KHO (Quản lý nhập hàng và giá vốn)", [
            ("id", "int identity", "PK - Mã phiếu nhập kho."),
            ("created_at", "datetime", "Thời điểm nhập kho hàng hóa."),
            ("total_amount", "decimal(18,2)", "Tổng chi phí vốn nhập kho lô vợt."),
            ("status", "varchar(50)", "Tình trạng thanh toán công nợ nhà cung cấp: 'DA_TT', 'CHUA_TT'."),
            ("supplier_id", "int", "FK - Tham chiếu đối tác cung cấp suppliers(id).")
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
        ("users - orders", "Quan hệ 1 - N", "Một người dùng có thể thực hiện đặt nhiều đơn hàng trong lịch sử mua sắm; mỗi đơn hàng thuộc về đúng 1 người mua."),
        ("orders - order_details", "Quan hệ 1 - N", "Một đơn hàng bao gồm nhiều dòng chi tiết sản phẩm; mỗi dòng chi tiết gắn chặt với đúng 1 đơn hàng xác định."),
        ("products - order_details", "Quan hệ 1 - N", "Một sản phẩm vợt có thể xuất hiện trong nhiều dòng chi tiết của nhiều đơn hàng khác nhau."),
        ("orders - products", "Quan hệ N - N (Nhiều - Nhiều)", "Được phân rã thông qua thực thể kết hợp trung gian order_details để đảm bảo chuẩn hóa 3NF."),
        ("categories - products", "Quan hệ 1 - N", "Một danh mục (Vợt cầu lông, Cước, Túi vợt) chứa nhiều sản phẩm; mỗi sản phẩm thuộc về duy nhất 1 danh mục chính."),
        ("orders - payments", "Quan hệ 1 - 1", "Mỗi đơn hàng có đúng 1 bản ghi xác nhận giao dịch thanh toán tài chính (COD, VietQR hoặc Ví công nợ)."),
        ("orders - invoices", "Quan hệ 1 - 1", "Mỗi đơn hàng hoàn thành được xuất duy nhất 1 hóa đơn điện tử hợp lệ mang mã tra cứu FRS."),
        ("orders - vouchers", "Quan hệ N - 0..1", "Một voucher có thể áp dụng cho nhiều đơn hàng; mỗi đơn hàng chỉ được sử dụng tối đa 1 mã giảm giá."),
        ("products - warranties", "Quan hệ 1 - N", "Một mẫu vợt có nhiều cây vợt xuất xưởng, mỗi cây vợt mang 1 mã khắc Laser nón vợt (serial_cone_code) và phiếu bảo hành riêng."),
        ("products - reviews", "Quan hệ 1 - N", "Một cây vợt có thể nhận được nhiều bài đánh giá và chấm sao từ cộng đồng người chơi cầu lông."),
        ("users - stringing_services", "Quan hệ 1 - N", "Một khách hàng có thể gửi căng cước cho nhiều cây vợt khác nhau theo nhiều đợt hẹn."),
        ("users - carts", "Quan hệ 1 - 1", "Mỗi người dùng sở hữu duy nhất 1 giỏ hàng cá nhân lưu trữ các món hàng dự kiến mua."),
        ("carts - cart_items", "Quan hệ 1 - N", "Một giỏ hàng chứa nhiều món hàng dự kiến mua."),
        ("suppliers - import_receipts", "Quan hệ 1 - N", "Một đối tác phân phối cung cấp nhiều lô hàng theo các đợt nhập kho khác nhau."),
        ("import_receipts - import_details", "Quan hệ 1 - N", "Một phiếu nhập kho chứa nhiều dòng sản phẩm nhập; mỗi dòng chi tiết thuộc đúng 1 phiếu nhập.")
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
              "1. Triệt tiêu quan hệ Nhiều - Nhiều (N - N): Các mối quan hệ N-N kinh điển giữa Đơn hàng - Sản phẩm và Phiếu nhập kho - Sản phẩm đều được hóa giải bằng hai thực thể kết hợp trung gian là order_details và import_details. Thiết kế này tuân thủ chuẩn hóa dạng 3 (3NF), ngăn chặn triệt để hiện tượng dư thừa dữ liệu lặp lại.\n"
              "2. Bảo toàn lịch sử tài chính bằng kỹ thuật Snapshot Giá: Giá bán tại thời điểm mua (price) được lưu độc lập tại order_details, không dùng phép tham chiếu động `products.price`. Nhờ đó, khi cửa hàng điều chỉnh giá niêm yết trong tương lai, toàn bộ báo cáo doanh thu và lịch sử đơn hàng cũ vẫn chính xác 100%.\n"
              "3. Tách biệt Hóa đơn và Thanh toán độc lập: Đơn hàng (orders) đóng vai trò trung tâm nghiệp vụ. Thực thể payments quản lý trạng thái luồng tiền ngân hàng/VietQR, trong khi invoices phục vụ nghĩa vụ thuế GTGT và xuất hóa đơn Word (DOCX). Tách biệt hai thực thể này giúp hệ thống dễ dàng mở rộng thêm các cổng thanh toán mới mà không làm xáo trộn cấu trúc hóa đơn điện tử.")

    # ==============================================================
    # BÀI 2: VẼ ERD LEVEL 1 & LEVEL 2
    # ==============================================================
    add_h1("BÀI 2 (2 ĐIỂM): VẼ SƠ ĐỒ ERD LEVEL 1 & LEVEL 2")
    p = doc.add_paragraph()
    p.add_run("Nhóm tiến hành thiết kế và kết xuất trực quan toàn bộ cấu trúc cơ sở dữ liệu hệ thống Website Bán Vợt Cầu Lông Badminton Shop theo chuẩn phong cách Microsoft SQL Server Designer (viền đen sắc nét trên nền trắng kèm lưới mờ chuẩn giáo trình):")

    add_h2("2.1. Sơ đồ ERD Level 1: Mức Khái niệm (Conceptual Entity Relationship Diagram)")
    p = doc.add_paragraph()
    p.add_run("Sơ đồ ERD Level 1 thể hiện rõ ràng tên các Thực thể (Entities) và chỉ báo bản số mối quan hệ bản thể (1-1, 1-N, N-N). Toàn bộ mối quan hệ được gắn nhãn nổi bật, giúp nhìn nhận bức tranh tổng quan cấu trúc dữ liệu toàn hệ thống một cách nhanh chóng và chính xác:")

    add_image_with_caption("docs/LAB2/erd_level_1_conceptual.png", "Hình 2.1: erd_level_1_conceptual.png - Sơ đồ Thực thể Quan hệ Mức Khái niệm - ERD Level 1 (Conceptual Model - Thấy rõ quan hệ 1-1, 1-N, N-N)", width_inches=6.5)

    add_h2("2.2. Sơ đồ ERD Level 2: Mức Vật lý (Physical Relational Database Schema)")
    p = doc.add_paragraph()
    p.add_run("Sơ đồ ERD Level 2 được thiết kế chính xác 100% theo đúng phong cách hình ảnh mẫu của giảng viên:\n"
              "• Hộp bảng chuẩn SQL Server: Icon bảng ở góc trái, tên bảng ở giữa header, đường kẻ dọc phân cách rõ ràng giữa cột khóa PK/FK và tên thuộc tính + kiểu dữ liệu.\n"
              "• Ký hiệu Chân quạ (Crow's Foot Notation): Ký hiệu (>|) thể hiện phía Nhiều (Many) và vạch kép (||) thể hiện phía Một (One) của mối quan hệ.\n"
              "• Bố cục khoa học, đường thẳng trực giao hoàn hảo: Các đường nối được dẫn hướng theo các kênh hành lang chuyên biệt, tuyệt đối không có bất kỳ đường nào cắt ngang qua thân của bất kỳ bảng nào trong sơ đồ:")

    add_image_with_caption("docs/LAB2/erd_level_2_physical.png", "Hình 2.2: erd_level_2_physical.png - Sơ đồ Cơ sở Dữ liệu Quan hệ Mức Vật lý - ERD Level 2 (Physical Schema - Chuẩn SQL Server 3NF)", width_inches=6.5)

    # ==============================================================
    # BÀI 3: DÙNG CHATGPT HỖ TRỢ PHÂN TÍCH VÀ CẢI TIẾN
    # ==============================================================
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
         "Nếu bảng order_details chỉ lưu product_id và số lượng mà không lưu trường price (hoặc liên kết động tới products.price), thì mỗi khi quản trị viên cập nhật giá vợt mới, tổng tiền các đơn hàng trong quá khứ sẽ bị tính toán lại sai lệch, làm hỏng toàn bộ báo cáo doanh thu tài chính PnL."),
        ("Lỗ hổng 2: Thiếu Non-Clustered Index trên cột tra cứu tần suất cao (serial_cone_code & email)",
         "Chức năng tra cứu bảo hành laser FRS công khai được hàng ngàn khách vãng lai truy cập tra cứu mã nón vợt liên tục. Nếu không tạo Non-Clustered Index trên `warranties(serial_cone_code)` và `users(email)`, máy chủ SQL Server sẽ phải quét toàn bộ bảng (Table Scan), gây nghẽn CPU nghiêm trọng khi dữ liệu vượt 100.000 bản ghi."),
        ("Lỗ hổng 3: Thiếu ràng buộc CHECK logic cho lực căng cước lbs và điểm chấm sao",
         "Dữ liệu lực căng cước vợt có biên độ giới hạn vật lý nghiêm ngặt (từ 20.0 đến 32.0 lbs) và điểm đánh giá sản phẩm chỉ từ 1 đến 5 sao. Việc thiếu ràng buộc `CHECK` ở mức CSDL tạo rủi ro người dùng có thể gửi dữ liệu dị biệt (như căng 99 lbs gây gãy khung vợt ảo hoặc chấm 0 sao, âm điểm)."),
        ("Lỗ hổng 4: Rủi ro Cascade Delete trên tài khoản người dùng làm mất vết giao dịch tài chính",
         "Nếu thiết lập `ON DELETE CASCADE` từ bảng users xuống orders và invoices, khi một khách hàng yêu cầu xóa tài khoản, toàn bộ dữ liệu đơn hàng và hóa đơn thuế VAT liên quan sẽ bị xóa sạch theo. Điều này vi phạm nghiêm trọng luật kế toán kiểm toán và làm thất thoát số liệu doanh thu."),
        ("Lỗ hổng 5: Thiếu cơ chế kiểm soát đồng thời (Concurrency Control) khi áp dụng Voucher",
         "Bảng vouchers có trường used_count và max_uses. Khi có đợt Flash Sale, nếu nhiều khách cùng bấm thanh toán đồng thời (Race Condition), hệ thống có thể bị phát hành vượt quá số lượng voucher tối đa nếu thiếu điều kiện khóa lạc quan hoặc ràng buộc CHECK.")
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
    p.add_run("Tiếp thu 100% các khuyến nghị chuyên môn của AI, nhóm đã tiến hành bổ sung và cập nhật ngay vào lược đồ ERD Level 2:\n"
              "1. Bổ sung trường Snapshot Giá: Thêm trường `price decimal(18,2) NOT NULL` vào `order_details` và `import_price decimal(18,2) NOT NULL` vào `import_details` để đóng băng giá trị giao dịch vĩnh viễn.\n"
              "2. Thêm chỉ mục chuyên dụng: Khai báo `CREATE UNIQUE NONCLUSTERED INDEX IX_SerialVot ON warranties(serial_cone_code)` và `CREATE UNIQUE NONCLUSTERED INDEX IX_UserEmail ON users(email)`.\n"
              "3. Bổ sung các ràng buộc CHECK: Thêm `CHECK (tension_lbs BETWEEN 20.0 AND 32.0)` tại bảng stringing_services; thêm `CHECK (rating BETWEEN 1 AND 5)` tại bảng reviews.\n"
              "4. Chuyển đổi luật toàn vẹn tham chiếu: Thay đổi từ `ON DELETE CASCADE` sang `ON DELETE NO ACTION` đối với quan hệ giữa `users` và `orders`, `invoices`. Thay vì xóa vật lý (Hard Delete), hệ thống chuyển sang áp dụng kỹ thuật xóa mềm (Soft Delete) qua trường `active = 0`.\n"
              "5. Ràng buộc an toàn Voucher: Thêm điều kiện `CHECK (used_count <= max_uses)` kết hợp câu lệnh UPDATE có điều kiện `WHERE used_count < max_uses` để ngăn chặn triệt để lỗi Race Condition.")

    add_h2("3.4. Báo cáo đánh giá: “AI đã giúp nhóm cải thiện thiết kế CSDL như thế nào?”")
    p = doc.add_paragraph()
    p.add_run(
        "Việc ứng dụng trí tuệ nhân tạo (AI) trong quá trình thiết kế cơ sở dữ liệu đã mang lại cho nhóm sinh viên những giá trị đột phá vượt xa phương pháp tự học truyền thống:\n\n"
        "Thứ nhất, nâng cao góc nhìn kiến trúc chuyên nghiệp: Sinh viên thường chỉ tập trung vào việc tạo đủ bảng và nối được khóa ngoại sao cho ứng dụng chạy được (functional perspective). AI đã đóng vai trò như một kiến trúc sư trưởng kỳ cựu, buộc nhóm phải nhìn nhận CSDL dưới lăng kính bảo toàn dữ liệu lịch sử tài chính, an toàn giao dịch đồng thời và phòng vệ các tình huống biên (edge cases) mà một người mới học rất dễ bỏ qua.\n\n"
        "Thứ hai, phát hiện sớm các lỗ hổng tốn kém: Những lỗi thiết kế như thiếu trường Snapshot Giá hay Cascade Delete sai vị trí là những lỗi cực kỳ nguy hiểm. Nếu không phát hiện ở giai đoạn thiết kế CSDL này mà để đến khi hệ thống đã đi vào vận hành thực tế mới phát hiện, chi phí tái cấu trúc mã nguồn Java và chuyển đổi dữ liệu (data migration) sẽ vô cùng tốn kém và phức tạp. AI đã giúp nhóm 'sửa sai ở chi phí rẻ nhất'.\n\n"
        "Thứ ba, chuẩn hóa tư duy lập trình và thiết kế dữ liệu: Nhờ sự phản biện của AI, các thành viên trong nhóm đã nắm vững bản chất vì sao cần đặt ràng buộc CHECK ở tầng cơ sở dữ liệu thay vì chỉ kiểm tra ở tầng JavaScript Client, hiểu rõ cơ chế hoạt động của Non-Clustered Index trên SQL Server và nâng cao năng lực chuẩn hóa dữ liệu 3NF chuẩn mực phục vụ bảo vệ đồ án tốt nghiệp sau này."
    )

    # ==============================================================
    # BÀI 4: MÔ HÌNH TRIỂN KHAI VÀ LƯU ĐỒ (FLOWCHART)
    # ==============================================================
    add_h1("BÀI 4 (2 ĐIỂM): XÂY DỰNG MÔ HÌNH TRIỂN KHAI VÀ LƯU ĐỒ (FLOWCHART)")
    p = doc.add_paragraph()
    p.add_run("Mô hình kiến trúc triển khai hệ thống Website Bán Vợt Cầu Lông Badminton Shop được quy hoạch theo chuẩn Enterprise 3 tầng (3-Tier Deployment Architecture), đảm bảo sự phân tách độc lập giữa tầng giao diện, tầng xử lý nghiệp vụ và tầng lưu trữ dữ liệu an toàn:")

    add_h2("4.1. Mô hình kiến trúc triển khai dự án 3 tầng (3-Tier Architecture)")
    add_image_with_caption("docs/LAB2/mo_hinh_trien_khai_lab2.png", "Hình 4.1: mo_hinh_trien_khai_lab2.png - Mô hình Kiến trúc Triển khai Dự án 3 Tầng (Client - Web Server Tomcat - SQL Server)", width_inches=6.4)

    p_tech = doc.add_paragraph()
    p_tech.add_run("Phân định công nghệ và nhiệm vụ cụ thể ở từng lớp triển khai:\n\n"
                   "1. Tầng Trình Diễn (Presentation Tier - Web Browser):\n"
                   "• Thiết bị & Môi trường: Máy tính để bàn, Laptop, Điện thoại thông minh chạy các trình duyệt web hiện đại (Google Chrome, Microsoft Edge, Safari, Firefox).\n"
                   "• Công nghệ Client-side: HTML5 Semantic chuẩn cấu trúc, CSS3 Modular kết hợp Bootstrap 5 tạo giao diện Responsive thích ứng mọi kích thước màn hình.\n"
                   "• JavaScript ES6: Module hóa logic với `cart-manager.js` (quản lý giỏ hàng offline và đồng bộ), `app-error.js` (bắt và hiển thị lỗi thân thiện).\n"
                   "• Kỹ thuật AJAX & Fetch API: Tương tác bất đồng bộ với Server (tìm kiếm sản phẩm tức thì không tải lại trang, sinh mã VietQR động, chat AI Copilot).\n\n"
                   "2. Tầng Ứng Dụng Nghiệp Vụ (Application Tier - Web Server):\n"
                   "• Máy chủ ứng dụng (Web Container): Apache Tomcat 10+ chạy trên nền tảng máy ảo Java Virtual Machine (JVM OpenJDK 17+).\n"
                   "• Chuỗi bộ lọc an ninh (Filter Chain): EncodingFilter (ép mã UTF-8), SecurityFilter & CSRFFilter (chống giả mạo request), XSSFilter (lọc mã độc script), RateLimitFilter (chống tấn công DDoS), AuthFilter (kiểm soát phân quyền theo vai trò RBAC).\n"
                   "• Bộ điều khiển MVC (64 Java Servlets): Tiếp nhận các HTTP Request, trích xuất tham số, gọi tầng Service xử lý nghiệp vụ và điều hướng View.\n"
                   "• Tầng dịch vụ (Service Layer): Xử lý tính toán hóa đơn, logic băm mật khẩu BCrypt, quy trình tự sinh mã nón vợt Laser FRS và tính toán PnL tài chính.\n"
                   "• Tầng kết xuất View: JavaServer Pages (JSP) phối hợp thư viện thẻ JSTL Core Tags và Gson Engine kết xuất dữ liệu JSON cho các API RESTful.\n\n"
                   "3. Tầng Dữ Liệu (Data Tier - Database Server):\n"
                   "• Hệ quản trị CSDL: Microsoft SQL Server Enterprise / Developer lắng nghe trên cổng mặc định TCP/IP Port 1433.\n"
                   "• Cấu trúc quan hệ: 25+ bảng lưu trữ chuẩn 3NF với đầy đủ ràng buộc khóa chính, khóa ngoại, chỉ mục Index và ràng buộc CHECK.\n"
                   "• Tầng truy cập dữ liệu (DAO Pattern): 23 lớp DAO chuyên trách thực thi các câu lệnh SQL an toàn thông qua `PreparedStatement` (loại trừ 100% lỗi SQL Injection).\n"
                   "• Cơ chế Connection Pool: Quản lý kết nối tự động thông qua `DBConnectionPoolListener`, tái sử dụng kết nối mở sẵn, ngăn ngừa cạn kiệt tài nguyên bộ nhớ.")

    add_h2("4.2. Luồng giao tiếp Request / Response hai chiều chi tiết")
    p = doc.add_paragraph()
    p.add_run(
        "Chu trình luân chuyển dữ liệu giữa các tầng trong hệ thống diễn ra theo các bước chuẩn mực:\n"
        "1. Khởi tạo Request: Khi người dùng tương tác trên trình duyệt (ví dụ: bấm nút 'Xác nhận Đặt hàng'), JavaScript Client thu thập thông tin giỏ hàng, đóng gói thành gói tin HTTP POST Request gửi tới URL `/checkout` kèm theo Header, Cookie lưu trữ Session ID và CSRF Token.\n"
        "2. Kiểm duyệt an ninh tại Filter: Tomcat tiếp nhận request tại cổng 8080/443 và đẩy qua chuỗi Filter Chain. `EncodingFilter` thiết lập mã hóa tiếng Việt UTF-8; `CSRFFilter` kiểm tra tính hợp lệ của token bảo mật; `AuthFilter` kiểm tra người dùng đã đăng nhập và có đúng quyền Customer hay không. Nếu phát hiện vi phạm, hệ thống lập tức chặn đứng và trả về mã lỗi HTTP 401 hoặc 403.\n"
        "3. Xử lý nghiệp vụ tại Servlet & Service: Request hợp lệ được bàn giao cho `CheckoutServlet`. Servlet đọc dữ liệu form, ánh xạ sang đối tượng DTO và gọi `OrderService`. Service thực hiện kiểm tra số lượng tồn kho còn đủ hay không, áp dụng giảm trừ mã Voucher, tạo bản ghi thanh toán VietQR và sinh mã bảo hành Laser nón vợt FRS.\n"
        "4. Tương tác CSDL qua DAO: Service gọi `OrderDAO` và `PaymentDAO`. DAO mượn một kết nối active từ `DBConnectionPool`, mở Transaction `setAutoCommit(false)`, thực thi các câu lệnh `INSERT INTO orders`, `INSERT INTO order_details` bằng `PreparedStatement`. Sau khi SQL Server trả về kết quả thành công, DAO commit transaction và hoàn trả connection vào pool.\n"
        "5. Đóng gói và phản hồi Response: Servlet tiếp nhận kết quả từ Service, gắn đối tượng đơn hàng vừa tạo vào thuộc tính `request.setAttribute(\"order\", order)` rồi điều hướng sang trang `order-success.jsp`. Tomcat biên dịch JSP thành mã HTML hoàn chỉnh, đóng gói thành HTTP 200 OK Response gửi trả về trình duyệt.\n"
        "6. Cập nhật giao diện: Trình duyệt nhận mã HTML/JSON, cập nhật DOM giao diện, xóa giỏ hàng tạm thời và hiển thị mã VietQR cùng hóa đơn điện tử cho người dùng."
    )

    add_h2("4.3. Lưu đồ (Flowchart) mô tả chu trình xử lý Request / Response")
    p = doc.add_paragraph()
    p.add_run("Lưu đồ dưới đây trực quan hóa từng bước di chuyển của dữ liệu từ Client qua chuỗi kiểm duyệt an ninh của Server Tomcat đến Database SQL Server và đường phản hồi View về cho người dùng:")

    add_image_with_caption("docs/LAB2/flowchart_luu_do_request_response.png", "Hình 4.2: flowchart_luu_do_request_response.png - Lưu đồ Xử lý Luồng Giao tiếp Request / Response (Flowchart)", width_inches=6.4)

    # Lưu file DOCX
    doc.save(OUT_DOCX)
    print(f"Đã cập nhật thành công tài liệu Word: {OUT_DOCX}")

if __name__ == '__main__':
    update_documents()
