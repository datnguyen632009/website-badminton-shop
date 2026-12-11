# -*- coding: utf-8 -*-
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
import os

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_REPO_ROOT = os.path.abspath(os.path.join(_SCRIPT_DIR, "..", ".."))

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

def create_report_docx():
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

    def add_image_with_caption(img_path, caption_text, width_inches=6.3):
        resolved_path = img_path if os.path.isabs(img_path) else os.path.join(_REPO_ROOT, img_path)
        if not os.path.exists(resolved_path):
            print(f"WARNING: Image not found {resolved_path}")
            return
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(8)
        p_img.paragraph_format.space_after = Pt(4)
        p_img.paragraph_format.keep_with_next = True
        run_img = p_img.add_run()
        run_img.add_picture(resolved_path, width=Inches(width_inches))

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
    # HEADER & THÔNG TIN DỰ ÁN (THEO ĐÚNG ẢNH MẪU USER)
    # ==============================================================
    p_main = doc.add_paragraph()
    p_main.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_main.paragraph_format.space_before = Pt(4)
    p_main.paragraph_format.space_after = Pt(4)
    r_main = p_main.add_run("BÁO CÁO THỰC HÀNH LAB 1 - DỰ ÁN JAVA 1 (JAV102)")
    r_main.bold = True
    r_main.font.size = Pt(17)
    r_main.font.color.rgb = RGBColor(0, 51, 153)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(12)
    r_sub = p_sub.add_run("ĐỀ TÀI: WEBSITE BÁN VỢT CẦU LÔNG VÀ DỊCH VỤ KỸ THUẬT\n(BADMINTON SHOP)")
    r_sub.bold = True
    r_sub.font.size = Pt(14)
    r_sub.font.color.rgb = RGBColor(178, 34, 34)

    # 1. BẢNG THÔNG TIN MÔN HỌC (ĐÚNG THEO ẢNH MẪU)
    table_info = doc.add_table(rows=4, cols=2)
    table_info.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table_info, color="B0B0B0", sz="4")

    info_rows = [
        ("Môn học:", "Dự án Java 1 (Java Servlet, JSP, MVC, SQL Server)"),
        ("Mã môn Học :", "JAV102 - Học kỳ Fall"),
        ("Tác nhân phân tích:", "Khách vãng lai (Guest), Khách hàng (Customer), Quản trị viên (Admin)"),
        ("Kiến trúc hệ thống:", "Mô hình 3 tầng (3-Tier) - Web Server Tomcat 10.1+ - SQL Server 2022 Database")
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
    r_team = p_space.add_run("DANH SÁCH THÀNH VIÊN NHÓM THỰC HIỆN:")
    r_team.bold = True
    r_team.font.size = Pt(11.5)
    r_team.font.color.rgb = RGBColor(0, 51, 102)

    # 2. BẢNG DANH SÁCH THÀNH VIÊN NHÓM (4 CỘT X 4 DÒNG THEO YÊU CẦU CHÍNH XÁC CỦA USER)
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
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                
            r = p.add_run(val)
            r.bold = is_header or (c_idx == 1 and r_idx == 1)
            r.font.size = Pt(11)

    p_loc = doc.add_paragraph()
    p_loc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_loc.paragraph_format.space_before = Pt(16)
    p_loc.paragraph_format.space_after = Pt(4)
    r_loc = p_loc.add_run("TP. HỒ CHÍ MINH, THÁNG 11 NĂM 2026")
    r_loc.bold = True
    r_loc.font.size = Pt(11)
    r_loc.font.color.rgb = RGBColor(0, 51, 102)

    doc.add_page_break()

    # ==============================================================
    # BÀI 1: DANH SÁCH PHẠM VI CHỨC NĂNG (FUNCTIONAL REQUIREMENTS)
    # ==============================================================
    add_h1("BÀI 1 (2 ĐIỂM): DANH SÁCH PHẠM VI CHỨC NĂNG CỦA DỰ ÁN (FUNCTIONAL REQUIREMENTS)")

    p = doc.add_paragraph()
    p.add_run("Dựa trên đề xuất yêu cầu khách hàng thực tế và mã nguồn 65 Java Servlets (62 Servlet trong com.javaweb.servlet gồm 22 Admin Servlets hoạt động + 5 Servlet chuyển hướng đã tinh gọn + 35 Servlet vận hành/khách hàng/kỹ thuật, và 3 Servlet trong com.javaweb.controller) của hệ thống Website Bán Vợt Cầu Lông Badminton Shop, toàn bộ phạm vi yêu cầu chức năng (Functional Requirements - FR) được chuẩn hóa theo 24 Use Cases (UC01–UC24) và 3 nhóm tác nhân chính (Guest, Customer, Admin kiêm vận hành phân hệ Kỹ thuật /technician):")

    add_h2("1.1. Phân hệ chức năng dành cho Khách vãng lai (Guest)")
    guest_frs = [
        ("FR1.1 - Khám phá, Lọc & So sánh Sản phẩm (UC03):", " Xem trang chủ/banner/flash sale, lọc theo danh mục & 5 thương hiệu (Yonex, Victor, Li-Ning, Mizuno, Apacs), mức giá min-max, độ cứng, điểm cân bằng, tìm kiếm tức thì và so sánh tối đa 4 mẫu vợt song song (/compare), hỗ trợ chuyển giao diện V1/V2 (/switch-version)."),
        ("FR1.2 - Tin tức, Chính sách, Liên hệ & Trợ lý AI (UC05):", " Xem bài viết tin tức cầu lông (/news), chính sách bảo hành & hướng dẫn kỹ thuật (/info/*), gửi form liên hệ hỗ trợ (/contact), đăng ký bản tin nhận mã SMASH10 (/newsletter) và hỏi đáp Trợ lý AI 24/7 (/api/ai-copilot, Rate Limit 30 req/60s)."),
        ("FR1.3 - Tra cứu Bảo hành mã Laser trên Vợt (UC04):", " Nhập mã khắc Laser trên vợt hoặc mã đơn tại /warranty/lookup để tra cứu nguồn gốc đại lý ủy quyền và thời hạn bảo hành điện tử 12 tháng mà không cần đăng nhập (ẩn PII chủ sở hữu nếu chưa đăng nhập)."),
        ("FR1.4 - Đăng ký & Xác thực Tài khoản (UC01, UC02, UC12):", " Tạo tài khoản mới (/register) với kiểm thực tuổi >= 18 tuổi, email hợp lệ, tự đồng bộ Mã số thuế từ CCCD, địa chỉ 34 đơn vị cấp tỉnh (3.321 đơn vị cấp xã), băm mật khẩu bằng PBKDF2WithHmacSHA256 (210.000 vòng lặp, salt 16 byte); đăng nhập/đăng xuất (/login, /auth/*, /logout) và quên/đặt lại mật khẩu (/forgot-password, /reset-password).")
    ]
    for code, desc in guest_frs:
        p_item = doc.add_paragraph()
        p_item.paragraph_format.left_indent = Inches(0.25)
        p_item.paragraph_format.space_after = Pt(3)
        r_c = p_item.add_run(f"• {code}")
        r_c.bold = True
        p_item.add_run(desc)

    add_h2("1.2. Phân hệ chức năng dành cho Khách hàng Thành viên (Customer)")
    cust_frs = [
        ("FR2.1 - Quản lý Giỏ hàng & Đặt hàng Trực tuyến (UC06):", " Thêm sản phẩm vào giỏ (/cart, /cart/reorder), điều chỉnh số lượng và đặt hàng trực tuyến (/checkout) qua ACID Transaction chống âm kho (OrderDAO.placeOrder) kèm Idempotency Token, áp dụng Mã giảm giá/Flash Sale, chọn thanh toán COD hoặc chuyển khoản VietQR NAPAS 24/7."),
        ("FR2.2 - Đặt lịch Dịch vụ Căng cước Vợt theo kg/lbs (UC07):", " Chọn thông số căng cước chuyên nghiệp (/stringing/booking): mức căng (kg/lbs, 20 - 30 lbs), kiểu đan (4 nút Yonex chuẩn thi đấu / 2 nút), loại dây cước (BG65, BG80, BG66 Ultimax) và theo dõi tiến độ đan vợt."),
        ("FR2.3 - Gửi Yêu cầu Bảo hành & Đánh giá Sản phẩm (UC08):", " Gửi hồ sơ yêu cầu bảo hành đính kèm hình ảnh (/warranty/claim); chấm 1-5 sao và viết đánh giá thực tế cho sản phẩm đã mua (/review, kiểm soát điều kiện đã mua và lọc Stored XSS)."),
        ("FR2.4 - Theo dõi Đơn hàng, Tra cứu & Xuất Hóa đơn Word (UC09):", " Theo dõi lịch sử & chi tiết đơn hàng (/order-history, /order-detail), tự hủy đơn chờ xác nhận (tự động hoàn tồn kho/mã giảm giá), tra cứu hóa đơn VAT & MST chống IDOR (/invoice/lookup, /order/invoice) và tải hóa đơn Microsoft Word .DOCX chuẩn OpenXML (DocxInvoiceService)."),
        ("FR2.5 - Quản lý Hồ sơ, Đổi Mật khẩu, Công nợ VietQR & Thông báo (UC10):", " Cập nhật hồ sơ (/profile/{username}), đổi mật khẩu (/change-password), xem dashboard (/customer/dashboard), tra cứu & thanh toán công nợ đơn hàng/phiếu đan vợt qua VietQR tại /customer/debt, xem lịch sử giao dịch (/payment-history) và thông báo chuông (/notifications)."),
        ("FR2.6 - Quản lý Danh sách Sản phẩm Yêu thích (UC11):", " Lưu và quản lý danh mục vợt yêu thích của cá nhân tại /wishlist và /wishlists.")
    ]
    for code, desc in cust_frs:
        p_item = doc.add_paragraph()
        p_item.paragraph_format.left_indent = Inches(0.25)
        p_item.paragraph_format.space_after = Pt(3)
        r_c = p_item.add_run(f"• {code}")
        r_c.bold = True
        p_item.add_run(desc)

    add_h2("1.3. Phân hệ chức năng dành cho Quản trị viên (Admin - kiêm Kỹ thuật viên /technician)")
    admin_frs = [
        ("FR3.1 - Quản lý Danh mục, Sản phẩm & Tồn kho (UC13, UC14, UC15):", " Thêm/sửa/ẩn 5 thương hiệu đối tác (AdminCategoryServlet), quản lý kho 100 mẫu vợt & thông số kỹ thuật vợt kèm đa ảnh Atomic / Soft Delete (AdminProductServlet), theo dõi cảnh báo tồn kho thấp & cập nhật nhanh số lượng tồn (AdminInventoryServlet; các tuyến nhập kho NCC & nhà cung cấp cũ đã tinh gọn)."),
        ("FR3.2 - Quản lý Đơn hàng, Duyệt Thanh toán VietQR & Hóa đơn VAT (UC16, UC17):", " Điều phối đơn hàng theo State Machine (AdminOrderServlet), đối soát duyệt thanh toán chuyển khoản VietQR (AdminPaymentServlet), quản lý & phát hành hóa đơn điện tử VAT/Word (AdminInvoiceServlet)."),
        ("FR3.3 - Quản lý Tài khoản & Phân quyền Người dùng (UC18):", " Quản lý tài khoản theo 2 vai trò chuẩn hóa CHECK VaiTro IN ('Admin', 'Customer') (Admin đồng thời vận hành phân hệ Kỹ thuật /technician qua isTechnicianOrAdmin()), cấp/đặt lại mật khẩu đồng bộ và kích hoạt/khóa tài khoản (AdminUserServlet)."),
        ("FR3.4 - Tiếp nhận, Thẩm định Bảo hành & Tiến độ Căng cước (UC19, UC20):", " Xử lý khiếu nại bảo hành mã Laser vợt (AdminWarrantyServlet) và vận hành Bàn làm việc Kỹ thuật /technician (TechnicianServlet, AdminStringingServlet) cập nhật lực căng thực tế và tiến độ (TIEP_NHAN -> DANG_DAN -> HOAN_THANH -> DA_TRA_KHACH), phát thông báo hai chiều."),
        ("FR3.5 - Quản lý Hồ sơ Khách hàng, Điểm thưởng, Khuyến mãi, Banner, Tin tức & Liên hệ (UC21, UC22, UC23):", " Tra cứu hồ sơ khách hàng (AdminCustomer360Servlet — chỉ đọc, không cấp hạn mức công nợ), quản lý điểm thưởng thành viên (AdminRewardServlet) & Yêu thích (AdminWishlistServlet); quản lý Mã giảm giá/Flash Sale (AdminDiscountServlet), Banner (AdminBannerServlet), Tin tức (AdminNewsServlet), kiểm duyệt Đánh giá (AdminReviewServlet) & xử lý Liên hệ khách hàng (AdminContactServlet)."),
        ("FR3.6 - Thống kê Doanh thu - Lợi nhuận, Xuất Báo cáo CSV & Nhật ký Hệ thống (UC24):", " Theo dõi KPI tổng quan tại /admin/dashboard (AdminDashboardServlet; đã tinh gọn /admin/cockpit, /admin/shifts, /admin/system-config), thống kê doanh thu - giá vốn COGS - lãi gộp (AdminFinancialPnlServlet), xuất báo cáo CSV (AdminExportServlet) và theo dõi nhật ký hệ thống LOG_HE_THONG (AdminAuditLogServlet).")
    ]
    for code, desc in admin_frs:
        p_item = doc.add_paragraph()
        p_item.paragraph_format.left_indent = Inches(0.25)
        p_item.paragraph_format.space_after = Pt(3)
        r_c = p_item.add_run(f"• {code}")
        r_c.bold = True
        p_item.add_run(desc)

    # ==============================================================
    # BÀI 2: MÔ HÌNH KIẾN TRÚC TRIỂN KHAI 3 TẦNG (3-TIER ARCHITECTURE)
    # ==============================================================
    add_h1("BÀI 2 (2 ĐIỂM): MÔ HÌNH KIẾN TRÚC TRIỂN KHAI DỰ ÁN 3 TẦNG (3-TIER ARCHITECTURE)")
    
    p = doc.add_paragraph()
    p.add_run("Hệ thống Website Bán Vợt Cầu Lông Badminton Shop được thiết kế và triển khai tuân thủ mô hình kiến trúc chuẩn 3 tầng (3-Tier Enterprise Architecture), phân tách độc lập giữa tầng giao diện, tầng xử lý nghiệp vụ và tầng lưu trữ dữ liệu:")

    add_image_with_caption("docs/LAB1/mo_hinh_trien_khai_3_tier.png", "Hình 2.1: mo_hinh_trien_khai_3_tier.png - Mô hình Kiến trúc Triển khai Dự án 3 Tầng (Client - Web Server Tomcat - SQL Server)", width_inches=6.4)

    add_h2("Chi tiết các tầng trong mô hình triển khai toàn bộ 100% hệ thống:")
    p = doc.add_paragraph()
    p.add_run("1. Tầng 1 - Presentation Tier (Client Tier):\n").bold = True
    p.add_run("• Thiết bị & Trình duyệt: Người dùng truy cập qua các trình duyệt web phổ biến (Google Chrome, Microsoft Edge, Safari) trên PC, Laptop hoặc Smartphone.\n")
    p.add_run("• Công nghệ sử dụng: HTML5 Semantic, CSS3 Modular, Bootstrap 5 Framework, FontAwesome Icons, Vanilla JavaScript ES6 (cart-manager.js, app-error.js) cùng 143 trang .jsp.\n")
    p.add_run("• Giao thức tương tác: Giao tiếp bất đồng bộ qua AJAX Fetch API trao đổi JSON UTF-8 thuần (tìm kiếm tức thì, cập nhật giỏ hàng không tải lại trang, sinh mã VietQR động, chat AI Copilot).")

    p = doc.add_paragraph()
    p.add_run("2. Tầng 2 - Application / Business Logic Tier (Web Server):\n").bold = True
    p.add_run("• Máy chủ ứng dụng (Web Container): Apache Tomcat 10.1+ chạy trên Java 21 (JDK 21 / Jakarta Servlet 6.0 / JSP 3.1 / JSTL 3.0.1).\n")
    p.add_run("• Kiến trúc phần mềm: Mô hình MVC (171 tệp Java: Filter - Servlet - Service - DAO - Model).\n")
    p.add_run("• Bộ lọc an ninh (Filter Chain): Chuỗi 10 tệp trong com.javaweb.filter (9 @WebFilter + XSSRequestWrapper): EncodingFilter, Utf8Filter, SecurityFilter, CSRFFilter, XSSFilter, RateLimitFilter, AuthFilter, RequestTracingFilter, VersionRoutingFilter.\n")
    p.add_run("• Bộ điều khiển (65 Servlets): Gồm 62 Servlet trong com.javaweb.servlet (22 Admin Servlets hoạt động + 5 Servlet chuyển hướng đã tinh gọn + 35 Servlet khách hàng/kỹ thuật) và 3 Servlet trong com.javaweb.controller (NewsServlet, WishlistServlet, WishlistsServlet).\n")
    p.add_run("• Tầng dịch vụ & trình diễn (16 Services + JSP Views): JavaServer Pages kết hợp JSTL xuất dữ liệu động; DocxInvoiceService xuất hóa đơn .DOCX qua ZipOutputStream & OpenXML.\n")
    p.add_run("• Tầng bảo mật: PasswordUtil băm PBKDF2WithHmacSHA256 (210.000 vòng lặp, salt 16 byte) và LoginSecurityManager khóa tài khoản tạm 5 phút sau 5 lần đăng nhập sai.")

    p = doc.add_paragraph()
    p.add_run("3. Tầng 3 - Data Tier (Database Server):\n").bold = True
    p.add_run("• Hệ quản trị cơ sở dữ liệu: Microsoft SQL Server 2022 (CSDL BadmintonShopDB).\n")
    p.add_run("• Cấu trúc thực thể: 33 bảng quan hệ chuẩn hóa 3NF (NGUOI_DUNG, SAN_PHAM 100 mẫu vợt, DANH_MUC, DON_HANG, DICH_VU_DAN_CUOC, BAO_HANH_SAN_PHAM, PHIEU_NHAP_KHO, HOA_DON, THANH_TOAN, MA_GIAM_GIA, LOG_HE_THONG...) cùng 22 Non-Clustered Index, 2 Triggers, 2 Views và 2 Stored Procedures.\n")
    p.add_run("• Tầng truy cập dữ liệu (DAO Pattern): 24 lớp DAO thực thi câu lệnh SQL qua PreparedStatement, phòng chống tấn công SQL Injection.\n")
    p.add_run("• Quản lý kết nối: DBConnection và DBConnectionPoolListener quản lý hồ bơi kết nối HikariCP 5.1.0 cùng driver mssql-jdbc 13.4.0.")

    # ==============================================================
    # BÀI 3: SƠ ĐỒ USE CASE CHO TỔNG QUÁT VÀ GUEST
    # ==============================================================
    add_h1("BÀI 3 (2 ĐIỂM): SƠ ĐỒ USE CASE CHO TỔNG QUÁT HỆ THỐNG VÀ TÁC NHÂN KHÁCH VÃNG LAI (GUEST)")

    p = doc.add_paragraph()
    p.add_run("Hệ thống Use Case của dự án được quy hoạch bao quát 24 Use Case chuẩn mực UML 2.5 (UC01–UC24), phân bổ thành hai cánh đối xứng: cánh trái dành cho Khách vãng lai & Khách hàng (Guest kế thừa sang Customer qua quan hệ Generalization), cánh phải dành cho Quản trị viên (Admin kiêm /technician), kết nối qua trục xác thực trung tâm UC02 cùng đầy đủ các quan hệ <<include>> (UC06–UC11 -> UC02, UC16 -> UC17) và <<extend>> (UC01 -> UC02, UC12 -> UC02, UC08 -> UC09).")

    add_image_with_caption("docs/LAB1/so_do_usecase_render.png", "Hình 3.1: so_do_usecase_render.png - Sơ đồ Use Case Tổng quát Toàn Hệ thống Badminton Shop (Chuẩn 24 Use Cases UML 2.5)", width_inches=6.4)

    add_h2("3.1. Sơ đồ Use Case Phân rã: Đăng ký Thành viên (Guest)")
    p = doc.add_paragraph()
    p.add_run("Khi Khách vãng lai thực hiện đăng ký tài khoản thành viên mới, hệ thống tự động kích hoạt chuỗi 4 Use Case thành phần thông qua quan hệ bắt buộc «include»:")

    add_image_with_caption("docs/LAB1/hinh_11_usecase_dang_ky.png", "Hình 3.2: hinh_11_usecase_dang_ky.png - Sơ đồ Use Case Phân rã: Đăng ký Thành viên (Khách vãng lai - Guest)", width_inches=5.8)

    add_h2("3.2. Sơ đồ Use Case Phân rã: Xác thực & Bảo mật Đăng nhập (User / Khách)")
    p = doc.add_paragraph()
    p.add_run("Tại màn hình Đăng nhập hệ thống, người dùng kết nối với cơ chế kiểm thực bảo mật an ninh cao cấp:")

    add_image_with_caption("docs/LAB1/hinh_10_usecase_dang_nhap.png", "Hình 3.3: hinh_10_usecase_dang_nhap.png - Sơ đồ Use Case Phân rã: Xác thực & Bảo mật Đăng nhập (Authentication)", width_inches=5.8)

    # ==============================================================
    # BÀI 4: SƠ ĐỒ USE CASE CHO CUSTOMER VÀ ADMIN
    # ==============================================================
    add_h1("BÀI 4 (2 ĐIỂM): SƠ ĐỒ USE CASE CHO TÁC NHÂN KHÁCH HÀNG (CUSTOMER) VÀ QUẢN TRỊ VIÊN (ADMIN)")

    add_h2("4.1. Sơ đồ Use Case Phân rã cho Khách hàng: Mua hàng & Giỏ hàng Trực tuyến")
    p = doc.add_paragraph()
    p.add_run("Khách hàng thành viên kích hoạt Use Case trung tâm Mua hàng online, tích hợp tuần tự chuỗi 6 bước «include» và 2 chức năng mở rộng «extend»:")

    add_image_with_caption("docs/LAB1/hinh_7_usecase_mua_hang.png", "Hình 4.1: hinh_7_usecase_mua_hang.png - Sơ đồ Use Case Phân rã: Mua hàng & Giỏ hàng Trực tuyến (Customer)", width_inches=6.2)

    add_h2("4.2. Sơ đồ Use Case Phân rã: Dịch vụ Kỹ thuật Căng cước Vợt theo lbs")
    p = doc.add_paragraph()
    p.add_run("Quy trình kỹ thuật số hóa tương tác hai chiều giữa Khách hàng (đặt lịch theo lbs, 4 nút Yonex, loại cước) và Quản trị viên kiêm vận hành Kỹ thuật tại /technician (tiếp nhận máy đan điện tử và kiểm tra bàn giao):")

    add_image_with_caption("docs/LAB1/hinh_8_usecase_cang_cuoc.png", "Hình 4.2: hinh_8_usecase_cang_cuoc.png - Sơ đồ Use Case Phân rã: Dịch vụ Kỹ thuật Căng cước Vợt theo lbs", width_inches=6.0)

    add_h2("4.3. Sơ đồ Use Case Phân rã: Bảo hành Laser nón vợt & Hóa đơn Điện tử FRS")
    p = doc.add_paragraph()
    p.add_run("Quy trình bảo hành điện tử chống hàng giả FRS kết nối chặt chẽ giữa Khách vãng lai (tra cứu công khai), Khách hàng (gửi khiếu nại online, xuất hóa đơn DOCX) và Quản trị viên (thẩm định kỹ thuật):")

    add_image_with_caption("docs/LAB1/hinh_9_usecase_bao_hanh_laser.png", "Hình 4.3: hinh_9_usecase_bao_hanh_laser.png - Sơ đồ Use Case Phân rã: Bảo hành Laser & Hóa đơn Điện tử FRS", width_inches=6.2)

    add_h2("4.4. Sơ đồ Use Case Phân rã cho Quản trị viên: Quản trị Hệ thống (Admin Operations)")
    p = doc.add_paragraph()
    p.add_run("Toàn bộ 12 Use Case quản trị kinh doanh và kỹ thuật (UC13–UC24) của Quản trị viên (22 Admin Servlets hoạt động + /technician) được quy hoạch đối xứng rõ ràng, đồng bộ 100% với Sơ đồ Tổng quát:")

    add_image_with_caption("docs/LAB1/hinh_6_usecase_quan_tri.png", "Hình 4.4: hinh_6_usecase_quan_tri.png - Sơ đồ Use Case Phân rã: Quản trị Hệ thống (12 Use Cases UC13–UC24)", width_inches=5.2)

    # Lưu tệp Word DOCX (đồng bộ cả hai đường dẫn trong docs/LAB1)
    out_targets = [
        os.path.join(_REPO_ROOT, "docs", "LAB1", "LAB1.docx"),
        os.path.join(_REPO_ROOT, "docs", "LAB1", "docs", "LAB1", "LAB1.docx"),
    ]
    for target_docx in out_targets:
        os.makedirs(os.path.dirname(target_docx), exist_ok=True)
        doc.save(target_docx)
        print(f"Đã tạo thành công tệp Word DOCX: {target_docx}")

if __name__ == '__main__':
    create_report_docx()
