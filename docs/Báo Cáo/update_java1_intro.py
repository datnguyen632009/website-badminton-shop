# -*- coding: utf-8 -*-
"""Update PHAN MO DAU of Báo Cáo JAVA1.docx for Website Badminton Shop."""

import copy
import os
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


def strip_sectpr(ppr_el):
    for sp in ppr_el.findall(qn("w:sectPr")):
        ppr_el.remove(sp)
    return ppr_el


def has_sectpr(paragraph):
    return len(paragraph._p.xpath('.//*[local-name()="sectPr"]')) > 0


def find_para_idx(paragraphs, predicate, start=0, label=""):
    for idx in range(start, len(paragraphs)):
        if predicate(paragraphs[idx].text.strip()):
            return idx
    raise ValueError(f"Anchor paragraph not found: {label or 'predicate'} (start={start})")


def build_base_rpr(paragraph):
    if paragraph.runs:
        rpr = paragraph.runs[0]._r.find(qn("w:rPr"))
        if rpr is not None:
            base_rpr = copy.deepcopy(rpr)
            for sp in base_rpr.findall(qn("w:spacing")):
                base_rpr.remove(sp)
            return base_rpr

    base_rpr = OxmlElement("w:rPr")
    for tag in ("w:sz", "w:szCs"):
        el = OxmlElement(tag)
        el.set(qn("w:val"), "24")
        base_rpr.append(el)
    return base_rpr


def emit_text_with_tabs_and_breaks(run_el, text):
    for line_idx, line in enumerate(text.split("\n")):
        if line_idx > 0:
            run_el.append(OxmlElement("w:br"))
        parts = line.split("\t")
        for part_idx, part in enumerate(parts):
            if part_idx > 0:
                run_el.append(OxmlElement("w:tab"))
            t = OxmlElement("w:t")
            if part.startswith(" ") or part.endswith(" "):
                t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
            t.text = part
            run_el.append(t)


def append_segments(paragraph, base_rpr, segments):
    for text, bold in segments:
        run_el = OxmlElement("w:r")
        rpr = copy.deepcopy(base_rpr)
        for tag in ("w:b", "w:bCs"):
            for b_el in rpr.findall(qn(tag)):
                rpr.remove(b_el)
        if bold:
            rpr.insert(0, OxmlElement("w:b"))
        run_el.append(rpr)
        emit_text_with_tabs_and_breaks(run_el, text)
        paragraph._p.append(run_el)


def set_paragraph_runs(paragraph, segments):
    """Replace all runs in paragraph while preserving exact pPr and base rPr."""
    base_rpr = build_base_rpr(paragraph)
    for child in list(paragraph._p):
        if child.tag != qn("w:pPr"):
            paragraph._p.remove(child)
    append_segments(paragraph, base_rpr, segments)


def insert_cloned_paragraph_after(ref_p, doc, segments):
    """Clone ref_p's pPr (excluding sectPr) and insert a new paragraph immediately after it."""
    new_p_el = OxmlElement("w:p")
    ref_ppr = ref_p._p.find(qn("w:pPr"))
    if ref_ppr is not None:
        new_p_el.append(strip_sectpr(copy.deepcopy(ref_ppr)))
    ref_p._p.addnext(new_p_el)

    new_p = Paragraph(new_p_el, doc)
    base_rpr = build_base_rpr(ref_p)
    append_segments(new_p, base_rpr, segments)
    return new_p


def set_cell_text(cell, text, bold=False, center=False):
    p = cell.paragraphs[0]
    for extra in cell.paragraphs[1:]:
        extra._p.getparent().remove(extra._p)

    pPr = p._p.find(qn("w:pPr"))
    if pPr is None:
        pPr = OxmlElement("w:pPr")
        p._p.insert(0, pPr)
    for tag in ("w:jc", "w:ind"):
        for old_el in pPr.findall(qn(tag)):
            pPr.remove(old_el)
    jc = OxmlElement("w:jc")
    jc.set(qn("w:val"), "center" if center else "left")
    pPr.append(jc)
    set_paragraph_runs(p, [(text, bold)])


def find_schedule_tables(doc):
    in_intro = False
    collecting = False
    tables = []
    for child in doc.element.body.iterchildren():
        if isinstance(child, CT_P):
            text = Paragraph(child, doc).text.strip()
            if text == "PHẦN MỞ ĐẦU":
                in_intro = True
            elif in_intro and text == "Lập kế hoạch dự án":
                collecting = True
            elif collecting and ("Bảng 1: Lập kế hoạch dự án" in text or "CHƯƠNG I" in text):
                break
        elif collecting and isinstance(child, CT_Tbl):
            tables.append(Table(child, doc))
    if len(tables) not in (1, 3):
        raise ValueError(f"Expected 1 or 3 schedule tables for Bảng 1, found {len(tables)}")
    return tables


def update_bao_cao_intro(docx_path=DEFAULT_DOCX):
    if not os.path.isfile(docx_path):
        raise FileNotFoundError(f"Report file not found: {docx_path}")

    doc = Document(docx_path)
    paras = doc.paragraphs

    idx_intro = find_para_idx(paras, lambda t: t == "PHẦN MỞ ĐẦU", label="PHẦN MỞ ĐẦU")
    idx_hien_trang = find_para_idx(
        paras, lambda t: "PHÂN TÍCH HIỆN TRẠNG" in t, start=idx_intro, label="PHÂN TÍCH HIỆN TRẠNG"
    )
    idx_muc_dich = find_para_idx(
        paras, lambda t: t == "MỤC ĐÍCH", start=idx_hien_trang, label="MỤC ĐÍCH"
    )

    # Verify downstream anchors exist before mutating
    find_para_idx(paras, lambda t: "Mục đích của sản phẩm" in t, start=idx_muc_dich, label="Mục đích của sản phẩm")
    find_para_idx(paras, lambda t: "Mục tiêu hệ thống" in t, start=idx_muc_dich, label="Mục tiêu hệ thống")
    find_para_idx(
        paras, lambda t: "Tính năng cơ bản của hệ thống" in t, start=idx_muc_dich, label="Tính năng cơ bản của hệ thống"
    )
    find_para_idx(paras, lambda t: t == "Đối tượng sử dụng", start=idx_muc_dich, label="Đối tượng sử dụng")
    find_para_idx(
        paras,
        lambda t: "Công nghệ dùng để phát triển dự án" in t,
        start=idx_muc_dich,
        label="Công nghệ dùng để phát triển dự án",
    )
    find_para_idx(paras, lambda t: "CHƯƠNG I" in t, start=idx_muc_dich, label="CHƯƠNG I")

    # ------------------------------------------------------------------
    # 1. PHÂN TÍCH HIỆN TRẠNG
    # ------------------------------------------------------------------
    set_paragraph_runs(
        paras[idx_hien_trang + 1],
        [(
            "Với sự phát triển mạnh mẽ của phong trào cầu lông tại Việt Nam, nhu cầu tìm mua vợt cầu lông chính hãng theo đúng thông số kỹ thuật (trọng lượng 3U/4U, độ cứng thân vợt, điểm cân bằng, lối chơi công/thủ) kết hợp đặt lịch dịch vụ căng cước điện tử chuyên nghiệp (kg/lbs, kiểu đan) và tra cứu bảo hành điện tử ngày càng tăng cao. Khách hàng cần một nền tảng thương mại điện tử chuyên biệt giúp minh bạch thông số, so sánh sản phẩm, tư vấn chọn vợt thông minh, thanh toán an toàn đa kênh và theo dõi toàn trình đơn hàng/dịch vụ trực tuyến.",
            False,
        )],
    )
    set_paragraph_runs(
        paras[idx_hien_trang + 2],
        [(
            "Những hạn chế của mô hình cửa hàng bán vợt cầu lông và dịch vụ kỹ thuật truyền thống bao gồm:",
            False,
        )],
    )

    pain_points = [
        (
            "+\tQuản lý danh mục & tồn kho thông số phức tạp: ",
            "Quản lý thủ công 100 mẫu vợt từ nhiều thương hiệu lớn (Yonex, Victor, Li-Ning, Mizuno, Apacs) kèm hàng loạt thông số kỹ thuật (3U/4U, độ cứng, chất liệu Carbon, đặc tính thực chiến) và đa hình ảnh dễ gây sai lệch tồn kho hoặc nhầm lẫn đơn giá khi có nhiều đơn đặt đồng thời.",
        ),
        (
            "+\tQuy trình đặt lịch căng cước & bảo hành rời rạc: ",
            "Ghi chép phiếu đan vợt (loại dây cước BG65/BG80, lực căng kg/lbs, kiểu đan 2/4 nút) và phiếu bảo hành giấy dễ thất lạc, khiến khách hàng khó theo dõi tiến độ đan vợt trên máy cũng như khó tra cứu thời hạn bảo hành chính hãng 12 tháng.",
        ),
        (
            "+\tThanh toán, đối soát & hóa đơn thiếu đồng bộ: ",
            "Đối soát chuyển khoản ngân hàng VietQR, kiểm soát voucher Flash Sale, xử lý hoàn tồn kho khi hủy đơn và xuất hóa đơn GTGT định dạng văn bản chuẩn (.DOCX) mất nhiều thời gian nếu không có giao dịch nguyên tử (ACID Transaction).",
        ),
        (
            "+\tThiếu công cụ so sánh, tư vấn 24/7 & báo cáo PnL: ",
            "Người chơi mới gặp khó khăn khi đối chiếu thông số kỹ thuật giữa các dòng vợt; đồng thời người quản lý thiếu hệ thống cảnh báo tồn kho thấp, kiểm soát tồn kho nhanh và báo cáo lợi nhuận PnL theo thời gian thực.",
        ),
    ]
    bullet_slots = [
        p for p in paras[idx_hien_trang + 3 : idx_muc_dich] if p.text.strip()
    ]
    for p_el, (prefix, body) in zip(bullet_slots, pain_points):
        set_paragraph_runs(p_el, [(prefix, True), (body, False)])
    if len(bullet_slots) < len(pain_points):
        cursor_p = bullet_slots[-1]
        for prefix, body in pain_points[len(bullet_slots) :]:
            cursor_p = insert_cloned_paragraph_after(cursor_p, doc, [(prefix, True), (body, False)])

    # Re-index paragraphs cleanly after any insertion in section 1
    paras = doc.paragraphs
    idx_intro = find_para_idx(paras, lambda t: t == "PHẦN MỞ ĐẦU", label="PHẦN MỞ ĐẦU")

    # ------------------------------------------------------------------
    # 2.1 Mục đích của sản phẩm
    # ------------------------------------------------------------------
    idx_prod_purpose = find_para_idx(
        paras, lambda t: "Mục đích của sản phẩm" in t, start=idx_intro, label="Mục đích của sản phẩm"
    )
    prod_paragraphs = [
        "Xây dựng Website Bán Vợt Cầu Lông và Dịch vụ Kỹ thuật (Badminton Shop) trên nền tảng Java Web MVC (Java 21, Jakarta Servlet 6.0, JSP/JSTL, HikariCP & SQL Server 2022) nhằm số hóa 100% quy trình mua bán vợt chính hãng trực tuyến và quản trị vận hành cửa hàng.",
        "Hệ thống giúp khách hàng dễ dàng tìm kiếm, lọc đa tiêu chí 100 mẫu vợt cầu lông thực chiến, so sánh trực quan tối đa 4 sản phẩm cùng lúc, nhận gợi ý từ trợ lý ảo AI Copilot 24/7, đặt hàng với giao dịch nguyên tử ACID (chống bán âm kho/gửi trùng đơn) và thanh toán linh hoạt qua COD hoặc VietQR NAPAS 24/7.",
        "Bên cạnh thương mại điện tử, sản phẩm số hóa trọn vẹn dịch vụ kỹ thuật chuyên sâu gồm đặt lịch căng cước vợt điện tử (kg/lbs, kiểu đan), bàn làm việc kỹ thuật viên (/technician), bảo hành điện tử bằng mã Serial khắc Laser nón vợt 12 tháng và xuất hóa đơn GTGT chuẩn Word (.DOCX).",
    ]
    for offset, text in enumerate(prod_paragraphs, start=1):
        set_paragraph_runs(paras[idx_prod_purpose + offset], [(text, False)])

    # ------------------------------------------------------------------
    # 2.2 Mục tiêu hệ thống
    # ------------------------------------------------------------------
    idx_sys_goal = find_para_idx(paras, lambda t: "Mục tiêu hệ thống" in t, start=idx_prod_purpose, label="Mục tiêu hệ thống")
    sys_goals = [
        "Cung cấp trải nghiệm mua sắm hiện đại (hỗ trợ 2 phiên bản giao diện v1/v2): cho phép tra cứu nhanh 100 mẫu vợt theo thương hiệu, tầm giá, trọng lượng 3U/4U, lối chơi; so sánh thông số kỹ thuật, lưu danh sách yêu thích và trò chuyện tư vấn cùng AI Copilot.",
        "Đảm bảo tính toàn vẹn dữ liệu tuyệt đối ở tầng nghiệp vụ và CSDL (33 bảng SQL Server 2022): xử lý tiền tệ bằng BigDecimal, chống gửi trùng thanh toán (Idempotency Token), khóa trừ tồn kho nguyên tử trong 1 transaction (OrderDAO.placeOrder) và tự động hoàn kho/Voucher khi hủy đơn.",
        "Chuẩn hóa quy trình dịch vụ hậu mãi cầu lông: quản lý phiếu đặt lịch đan vợt theo công nợ (/customer/debt), cập nhật tiến độ từ máy căng (TIEP_NHAN -> DANG_DAN -> HOAN_THANH -> DA_TRA_KHACH), giám định bảo hành Laser, xuất hóa đơn .DOCX và tự động gửi thông báo chuông đồng bộ.",
        "Trao cho Quản trị viên bộ công cụ quản trị tập trung và bảo mật đa lớp: CRUD sản phẩm/danh mục (Atomic đa ảnh, Soft Delete), cập nhật tồn kho & cảnh báo ngưỡng tồn kho thấp, đối soát VietQR, quản lý người dùng/Voucher/điểm VIP, kiểm duyệt đánh giá XSS, thống kê doanh thu PnL và ghi nhật ký Audit Log (LOG_HE_THONG).",
    ]
    for offset, text in enumerate(sys_goals, start=1):
        set_paragraph_runs(paras[idx_sys_goal + offset], [(text, False)])

    # ------------------------------------------------------------------
    # 2.3 Tính năng cơ bản của hệ thống (10 phân hệ Website Badminton Shop)
    # ------------------------------------------------------------------
    idx_features_hdr = find_para_idx(
        paras, lambda t: "Tính năng cơ bản của hệ thống" in t, start=idx_sys_goal, label="Tính năng cơ bản"
    )
    idx_roles_hdr = find_para_idx(
        paras, lambda t: t == "Đối tượng sử dụng", start=idx_features_hdr, label="Đối tượng sử dụng"
    )
    features = [
        (
            "Catalog 100 Mẫu Vợt & Tìm kiếm Lọc Đa tiêu chí (HomeServlet, ProductListServlet, SearchServlet, ProductDetailServlet): ",
            "Hiển thị Banner CMS, tin tức cầu lông, 5 thương hiệu đối tác (DANH_MUC) và 100 mẫu vợt cầu lông chính hãng (SAN_PHAM) đầy đủ thông số 3U/4U, độ cứng, chất liệu Carbon, đặc tính thực chiến và bộ sưu tập ảnh; tối ưu truy vấn OUTER APPLY chống N+1 Query kèm phân trang OFFSET/FETCH SQL Server.",
        ),
        (
            "So sánh Vợt Trực quan, Yêu thích & AI Copilot 24/7 (CompareServlet, WishlistServlet, AICopilotServlet): ",
            "Cho phép đối chiếu thông số kỹ thuật và điểm đánh giá trung bình của tối đa 4 cây vợt song song (/compare), lưu sản phẩm yêu thích (SAN_PHAM_YEU_THICH) và hỏi đáp trợ lý AI Copilot (/api/ai-copilot) có giới hạn tần suất Rate Limit (30 yêu cầu/60 giây) trả về thẻ hành động gợi ý chọn vợt.",
        ),
        (
            "Quản lý Tài khoản, Khôi phục Mật khẩu & Hồ sơ Cá nhân Chống IDOR (RegisterServlet, LoginServlet, ForgotPasswordServlet, ResetPasswordServlet, ProfileServlet, ChangePasswordServlet): ",
            "Kiểm tra điều kiện >= 18 tuổi (isDu18Tuoi), băm mật khẩu PBKDF2WithHmacSHA256 (PasswordUtil: 210.000 vòng lặp & salt 16 byte), tự đồng bộ Mã số thuế từ số CCCD, khóa chống Brute-force 5 lần sai trong 5 phút (LoginSecurityManager), đặt lại mật khẩu bằng Token tiêu thụ nguyên tử, chống Session Fixation, trang hồ sơ động /profile/{username} hỗ trợ upload Avatar tối đa 20MB và địa chỉ 34 tỉnh/thành (3.321 đơn vị cấp xã theo cơ cấu 01/07/2025 qua ProvinceService).",
        ),
        (
            "Giỏ hàng Đồng bộ Đa phiên & Đặt hàng Nguyên tử ACID Transaction (CartServlet, CheckoutServlet, OrderDAO): ",
            "Quản lý giỏ hàng 1-1 theo tài khoản (GIO_HANG, CHI_TIET_GIO_HANG), kiểm tra Voucher / Flash Sale (MA_GIAM_GIA) còn hiệu lực và đơn tối thiểu, xác thực Idempotency checkoutToken và thực thi OrderDAO.placeOrder() trong một transaction duy nhất: trừ tồn kho (SoLuongTon >= ?), trừ lượt Voucher, lưu DON_HANG, batch insert CHI_TIET_DON_HANG, ghi THANH_TOAN và cấp mã bảo hành Laser.",
        ),
        (
            "Thanh toán Đa kênh COD & VietQR NAPAS 24/7 (CustomerDebtServlet, PaymentHistoryServlet, AdminPaymentServlet): ",
            "Hỗ trợ thanh toán tiền mặt khi nhận hàng (COD) và sinh mã QR chuyển khoản động VietQR cho từng đơn mua hàng hoặc phí dịch vụ đan vợt tại cổng công nợ (/customer/debt), cho phép Quản trị viên đối soát xác nhận giao dịch tức thì và tự động đồng bộ trạng thái đơn hàng.",
        ),
        (
            "Đặt lịch Căng cước Vợt Điện tử & Bàn làm việc Kỹ thuật (CustomerStringingServlet, AdminStringingServlet, TechnicianServlet): ",
            "Khách hàng chọn vợt, loại dây cước (BG65, BG80...), lực căng (kg/lbs) và kiểu đan 2/4 nút để tạo phiếu DICH_VU_DAN_CUOC kèm đơn công nợ; Bàn làm việc kỹ thuật (/technician) hỗ trợ nhận phiếu lên máy căng điện tử, cập nhật lực căng thực tế, chuyển tiến độ (TIEP_NHAN -> DANG_DAN -> HOAN_THANH -> DA_TRA_KHACH) và đồng bộ thông báo tới Khách hàng & Admin.",
        ),
        (
            "Bảo hành Điện tử Khắc Laser 12 Tháng & Xuất Hóa đơn GTGT Word .DOCX (CustomerWarrantyServlet, AdminWarrantyServlet, InvoiceLookupServlet, InvoiceServlet, InvoiceDocxExportServlet): ",
            "Tự động cấp phát mã Serial khắc Laser nón vợt (BAO_HANH_SAN_PHAM) theo từng đơn hàng, cho phép tra cứu công khai thời hạn bảo hành 12 tháng, giám định lỗi khung vợt kèm ngày hẹn trả, tra cứu hóa đơn FRS (HOA_DON) và xuất hóa đơn GTGT định dạng .DOCX chuẩn qua DocxInvoiceService.",
        ),
        (
            "Trung tâm Khách hàng, Theo dõi & Hủy đơn Tự phục vụ, Đánh giá, Điểm VIP & CSKH (CustomerCommandCenterServlet, OrderHistoryServlet, UserOrderDetailServlet, ReviewServlet, ContactServlet, NewsletterServlet, NotificationServlet): ",
            "Tổng hợp chi tiêu 360, lịch sử đơn hàng và hạng thẻ VIP (LoyaltyService); cho phép khách tự hủy đơn hàng chờ xử lý qua cancelOrderByCustomer() để tự động hoàn tồn kho; gửi đánh giá 1-5 sao (chỉ tài khoản đã mua & lọc Stored XSS), gửi form liên hệ CSKH (LIEN_HE), nhận bản tin và thông báo chuông thời gian thực (THONG_BAO).",
        ),
        (
            "Hệ sinh thái Quản trị Toàn diện, Kho vận & Tài chính PnL (22 Admin Servlets hoạt động: AdminDashboardServlet, AdminProductServlet, AdminCategoryServlet, AdminOrderServlet, AdminUserServlet, AdminDiscountServlet, AdminRewardServlet, AdminInventoryServlet, AdminFinancialPnlServlet, AdminPaymentServlet, AdminInvoiceServlet, AdminCustomer360Servlet, AdminStringingServlet, AdminWarrantyServlet, AdminWishlistServlet, AdminReviewServlet, AdminContactServlet, AdminBannerServlet, AdminNewsServlet, AdminAuditLogServlet, AdminExportServlet, AdminExportOrderDocxServlet): ",
            "Cung cấp Admin Dashboard KPI (/admin/dashboard) & báo cáo doanh thu - lợi nhuận PnL (SP_THONG_KE_DOANH_THU kết hợp giá vốn COGS từ PHIEU_NHAP_KHO); CRUD 5 danh mục và 100 sản phẩm (Atomic đa ảnh, Soft Delete); điều phối State Machine đơn hàng (executeCancelOrderTransaction() hoàn kho & rollback Voucher); cảnh báo ngưỡng tồn kho thấp & cập nhật tồn nhanh (/admin/inventory — các tuyến /admin/suppliers, /admin/goods-receipts, /admin/shifts, /admin/system-config, /admin/cockpit cũ đã tinh gọn chuyển hướng); quản lý người dùng (Admin/Customer), khuyến mãi, điểm VIP, CMS Banner/Tin tức, kiểm duyệt đánh giá/CSKH, xuất CSV và nhật ký kiểm toán.",
        ),
        (
            "Kiến trúc An ninh 9 Bộ lọc @WebFilter (+ XSSRequestWrapper) & Nhật ký Kiểm toán Hệ thống (EncodingFilter, Utf8Filter, XSSFilter, CSRFFilter, AuthFilter, RateLimitFilter, SecurityFilter, RequestTracingFilter, VersionRoutingFilter, VersionSwitchServlet): ",
            "Kiểm soát mã hóa UTF-8, lọc mã độc XSS (XSSRequestWrapper), xác thực CSRFToken trên mọi hành động ghi, giới hạn tần suất truy cập chống DoS, phân quyền tuyến quản trị qua AuthFilter, gắn mã truy vết Request Tracing, ghi nhật ký hành vi vào bảng LOG_HE_THONG và hỗ trợ chuyển đổi linh hoạt giữa giao diện v1/v2.",
        ),
    ]

    # Preserve the blank sectPr paragraph splitting column/page layout inside 2.3
    feature_slots = [p for p in paras[idx_features_hdr + 1 : idx_roles_hdr] if not has_sectpr(p)]
    for p_el, (prefix, body) in zip(feature_slots, features):
        set_paragraph_runs(p_el, [(prefix, True), (body, False)])
    if len(feature_slots) < len(features):
        cursor_p = feature_slots[-1]
        for prefix, body in features[len(feature_slots) :]:
            cursor_p = insert_cloned_paragraph_after(cursor_p, doc, [(prefix, True), (body, False)])

    paras = doc.paragraphs

    # ------------------------------------------------------------------
    # 2.4 Đối tượng sử dụng
    # ------------------------------------------------------------------
    idx_roles_hdr = find_para_idx(
        paras, lambda t: t == "Đối tượng sử dụng", start=idx_intro, label="Đối tượng sử dụng"
    )
    roles = [
        (
            "Quản trị viên (Admin - kiêm vận hành Kỹ thuật viên tại /technician): ",
            "Tài khoản quản trị tối cao (VaiTro = 'Admin', đồng thời isTechnicianOrAdmin() cho phép điều hành /technician) phụ trách quản lý danh mục, sản phẩm, đơn hàng, hóa đơn VAT, đối soát thanh toán VietQR, theo dõi cảnh báo tồn kho & cập nhật số lượng tồn, xử lý phiếu căng cước vợt/thẩm định bảo hành, quản lý người dùng (Admin/Customer), Voucher, điểm VIP, kiểm duyệt CSKH và theo dõi báo cáo lợi nhuận PnL.",
        ),
        (
            "Khách hàng (Customer): ",
            "Người dùng đã đăng ký và xác thực tài khoản (>= 18 tuổi, VaiTro = 'Customer') thực hiện mua sắm vợt cầu lông, sử dụng giỏ hàng 1-1, áp dụng mã giảm giá Flash Sale, thanh toán COD/VietQR, đặt lịch căng cước vợt (kg/lbs), theo dõi đơn hàng & tự hủy đơn chờ, tra cứu bảo hành Laser, tải hóa đơn .DOCX, tích điểm thành viên VIP và viết đánh giá sản phẩm đã mua.",
        ),
        (
            "Khách vãng lai (Guest): ",
            "Người truy cập tự do không cần đăng nhập để xem trang chủ, banner, tin tức, tìm kiếm và lọc 100 mẫu vợt, so sánh tối đa 4 cây vợt song song, hỏi đáp trợ lý AI Copilot 24/7, tra cứu công khai bảo hành Laser/hóa đơn VAT và thêm tạm sản phẩm vào giỏ hàng trước khi đăng nhập thanh toán.",
        ),
    ]
    for offset, (prefix, body) in enumerate(roles, start=1):
        set_paragraph_runs(paras[idx_roles_hdr + offset], [(prefix, True), (body, False)])

    # ------------------------------------------------------------------
    # 2.5 Công nghệ dùng để phát triển dự án
    # ------------------------------------------------------------------
    idx_tech_hdr = find_para_idx(
        paras, lambda t: "Công nghệ dùng để phát triển dự án" in t, start=idx_roles_hdr, label="Công nghệ"
    )
    techs = [
        ("Ngôn ngữ lập trình: ", "Java 21 (JDK 21), HTML5, CSS3, JavaScript (ES6+ Modules), T-SQL."),
        ("Công nghệ Web & Kiến trúc: ", "Jakarta Servlet API 6.0.0, Jakarta Server Pages (JSP 3.1.0), JSTL 3.0.1 (GlassFish), mô hình phân tầng MVC (9 @WebFilter + XSSRequestWrapper - 65 Servlets [22 Admin hoạt động + 5 stub chuyển hướng] - 16 Services - 24 DAOs - 32 Models), Apache Tomcat 10.1+, Maven WAR (171 tệp Java & 143 tệp JSP)."),
        ("Thư viện & Tích hợp hệ thống: ", "HikariCP 5.1.0 Connection Pool, SLF4J 2.0.9, ZipOutputStream & OpenXML thuần (DocxInvoiceService xuất hóa đơn GTGT .DOCX), ProvinceService (34 đơn vị cấp tỉnh & 3.321 đơn vị cấp xã), thanh toán động VietQR NAPAS 24/7 & AICopilotService (JSON UTF-8 thuần)."),
        ("Cơ sở dữ liệu (Database): ", "Microsoft SQL Server 2022 (CSDL BadmintonShopDB gồm 33 bảng vật lý chuẩn 3NF, 22 chỉ mục Non-Clustered Index, 2 Triggers, 2 Views & 2 Stored Procedures), Driver mssql-jdbc 13.4.0.jre11."),
        ("Kiểm thử (Testing): ", "JUnit Jupiter 5.10.2 (93 lớp kiểm thử Java với 582 phương thức @Test tại src/test/java) kết hợp kiểm thử giao diện/luồng nghiệp vụ trên trình duyệt."),
        ("Bảo mật & Xác thực (Security & Authentication): ", "Session-based Authentication (chống Session Fixation), PasswordUtil (PBKDF2WithHmacSHA256), chuỗi 9 @WebFilter + XSSRequestWrapper (10 tệp trong com.javaweb.filter: CSRFFilter/CSRFUtils, XSSFilter, RateLimitFilter, AuthFilter, SecurityFilter, EncodingFilter, Utf8Filter, RequestTracingFilter, VersionRoutingFilter), LoginSecurityManager & ghi vết LOG_HE_THONG."),
    ]
    for offset, (prefix, body) in enumerate(techs, start=1):
        set_paragraph_runs(paras[idx_tech_hdr + offset], [(prefix, True), (body, False)])

    # ------------------------------------------------------------------
    # 2.6 Lập kế hoạch dự án -> Bảng 1 (1 bảng hợp nhất hoặc 3 bảng nối tiếp)
    # ------------------------------------------------------------------
    schedule_tables = find_schedule_tables(doc)
    t2_rows = [
        (["STT", "Hạng mục", "Người làm", "Bắt đầu", "Kết thúc", "Kết quả"], True),
        (["Phân tích yêu cầu"], True),
        (["1", "Phân tích kiến trúc & công nghệ Java Web MVC", "Tiến Đạt\nVăn Phong\nTấn Hưng", "04/11/2026", "06/11/2026", "Hoàn thành"], False),
        (["2", "Phân tích yêu cầu Khách hàng (Mua, Đan vợt, Bảo hành)", "Tiến Đạt\nVăn Phong", "06/11/2026", "08/11/2026", "Hoàn thành"], False),
        (["3", "Phân tích yêu cầu Quản trị & Kỹ thuật (Kho, PnL, KTV)", "Tiến Đạt\nTấn Hưng", "06/11/2026", "08/11/2026", "Hoàn thành"], False),
        (["Thiết kế ứng dụng"], True),
        (["1", "Thiết kế sơ đồ Use Case tổng quát & chi tiết", "Tiến Đạt\nVăn Phong", "09/11/2026", "11/11/2026", "Hoàn thành"], False),
        (["2", "Thiết kế Sitemap & luồng màn hình giao diện v1 / v2", "Tiến Đạt", "09/11/2026", "11/11/2026", "Hoàn thành"], False),
        (["3", "Thiết kế CSDL BadmintonShopDB (33 bảng SQL Server)", "Tiến Đạt", "10/11/2026", "12/11/2026", "Hoàn thành"], False),
        (["4", "Thiết kế sơ đồ ERD Level 1 & Level 2 (33 bảng chuẩn 3NF)", "Tiến Đạt", "11/11/2026", "13/11/2026", "Hoàn thành"], False),
        (["5", "Thiết kế Activity Diagram (Tổng thể 4 Swimlanes & 15 sơ đồ)", "Tiến Đạt\nTấn Hưng", "12/11/2026", "14/11/2026", "Hoàn thành"], False),
        (["6", "Thiết kế giao diện UI/UX Shop 100 Vợt, Cart, Checkout & Admin", "Tiến Đạt\nVăn Phong", "13/11/2026", "15/11/2026", "Hoàn thành"], False),
    ]
    t3_rows = [
        (["STT", "Hạng mục", "Người làm", "Bắt đầu", "Kết thúc", "Kết quả"], True),
        (["Thực hiện dự án"], True),
        (["1", "Tạo giao diện (143 tệp JSP v1/v2, CSS3, ES6 Modules)"], True),
        (["1.1", "Giao diện Khách hàng (Trang chủ, 100 Vợt, So sánh, Giỏ, Căng cước)", "Tiến Đạt\nTấn Hưng", "16/11/2026", "19/11/2026", "Hoàn thành"], False),
        (["1.2", "Giao diện Quản trị & Kỹ thuật (Dashboard, Kho, PnL, KTV)", "Tiến Đạt", "17/11/2026", "20/11/2026", "Hoàn thành"], False),
        (["2", "Tạo chức năng (171 tệp Java: Servlet, Filter, Service, DAO, Model)"], True),
        (["2.1", "Chức năng phân hệ Khách hàng & Tương tác"], True),
        (["2.1.1", "Xác thực, Đăng ký (>=18t), Quên/Reset MK, Hồ sơ & Bộ lọc Bảo mật", "Tiến Đạt", "20/11/2026", "22/11/2026", "Hoàn thành"], False),
        (["2.1.2", "Catalog 100 Vợt (OUTER APPLY chống N+1), Lọc, Tìm kiếm & So sánh", "Tiến Đạt\nVăn Phong", "21/11/2026", "23/11/2026", "Hoàn thành"], False),
        (["2.1.3", "Giỏ hàng 1-1, Voucher Flash Sale & Checkout ACID Transaction", "Tiến Đạt", "22/11/2026", "24/11/2026", "Hoàn thành"], False),
        (["2.1.4", "Thanh toán COD, VietQR NAPAS 24/7 (/customer/debt) & Công nợ", "Tiến Đạt\nTấn Hưng", "23/11/2026", "25/11/2026", "Hoàn thành"], False),
        (["2.1.5", "Đặt lịch Căng cước vợt (kg/lbs, kiểu đan) & Bàn làm việc KTV", "Tiến Đạt", "24/11/2026", "26/11/2026", "Hoàn thành"], False),
        (["2.1.6", "Bảo hành điện tử Serial Laser 12T & Tra cứu Hóa đơn FRS", "Tiến Đạt", "25/11/2026", "27/11/2026", "Hoàn thành"], False),
        (["2.1.7", "Xuất Hóa đơn GTGT chuẩn Word (.DOCX) qua DocxInvoiceService", "Tiến Đạt", "26/11/2026", "28/11/2026", "Hoàn thành"], False),
        (["2.1.8", "Trợ lý AI Copilot tư vấn chọn vợt & Rate Limiting 30 req/60s", "Tiến Đạt\nVăn Phong", "27/11/2026", "28/11/2026", "Hoàn thành"], False),
        (["2.1.9", "Theo dõi & Hủy đơn khách hàng (hoàn tồn kho), Điểm VIP & Thông báo", "Tiến Đạt", "27/11/2026", "29/11/2026", "Hoàn thành"], False),
        (["2.1.10", "Đánh giá sao (1-5*, lọc XSS), Sản phẩm Yêu thích & Liên hệ CSKH", "Tiến Đạt\nTấn Hưng", "28/11/2026", "29/11/2026", "Hoàn thành"], False),
        (["2.2", "Chức năng phân hệ Quản trị viên (Admin Dashboard)"], True),
    ]
    t4_rows = [
        (["2.2.1", "Quản trị Người dùng, Phân quyền & Audit Log (LOG_HE_THONG)", "Tiến Đạt", "30/11/2026", "01/12/2026", "Hoàn thành"], False),
        (["2.2.2", "Quản trị Danh mục 5 hãng & 100 Sản phẩm (Atomic Ảnh, Soft Delete)", "Tiến Đạt", "30/11/2026", "02/12/2026", "Hoàn thành"], False),
        (["2.2.3", "Quản trị Mã giảm giá / Flash Sale & Tích điểm VIP (LoyaltyService)", "Tiến Đạt\nTấn Hưng", "01/12/2026", "03/12/2026", "Hoàn thành"], False),
        (["2.2.4", "Quản trị Tồn kho, Cảnh báo hết hàng & Tinh gọn tuyến Kho", "Tiến Đạt", "02/12/2026", "03/12/2026", "Hoàn thành"], False),
        (["2.2.5", "Quản trị Đơn hàng State Machine, Hoàn đơn & Đối soát VietQR", "Tiến Đạt", "02/12/2026", "04/12/2026", "Hoàn thành"], False),
        (["2.2.6", "Quản trị Kỹ thuật Căng cước & Giám định Bảo hành khung vợt", "Tiến Đạt\nVăn Phong", "03/12/2026", "05/12/2026", "Hoàn thành"], False),
        (["2.2.7", "Quản trị CMS Banner, Tin tức, Kiểm duyệt Đánh giá & Phản hồi CSKH", "Tiến Đạt", "04/12/2026", "05/12/2026", "Hoàn thành"], False),
        (["2.2.8", "Quản lý Nhật ký Kiểm toán & Xuất báo cáo CSV (AdminExport)", "Tiến Đạt", "05/12/2026", "06/12/2026", "Hoàn thành"], False),
        (["2.2.9", "Thống kê Doanh thu & Báo cáo Lợi nhuận PnL (SP_THONG_KE_DOANH_THU)", "Tiến Đạt", "05/12/2026", "06/12/2026", "Hoàn thành"], False),
        (["Kiểm thử"], True),
        (["1", "Xây dựng bộ kiểm thử JUnit 5 (93 lớp / 582 @Test) & kiểm thử trình duyệt", "Tiến Đạt\nVăn Phong\nTấn Hưng", "07/12/2026", "08/12/2026", "Hoàn thành"], False),
        (["Triển khai"], True),
        (["1", "Đóng gói WAR, khởi tạo SQL Server BadmintonShopDB & chạy Tomcat", "Tiến Đạt", "09/12/2026", "10/12/2026", "Hoàn thành"], False),
    ]

    def write_schedule_rows(tbl, row_specs):
        col_widths = [680, 2320, 1660, 1340, 1340, 1360]
        tbl_grid = tbl._tbl.tblGrid
        if tbl_grid is not None:
            for g_el, w in zip(tbl_grid.findall(qn("w:gridCol")), col_widths):
                g_el.set(qn("w:w"), str(w))

        for r_idx, (vals, is_hdr) in enumerate(row_specs):
            row = tbl.rows[r_idx]
            if len(vals) == 1:
                set_cell_text(row.cells[0], vals[0], bold=True, center=False)
            elif len(vals) == 2:
                set_cell_text(row.cells[0], vals[0], bold=True, center=True)
                set_cell_text(row.cells[1], vals[1], bold=True, center=False)
                for tc_el, w in zip(row._tr.findall(qn("w:tc")), [col_widths[0], sum(col_widths[1:])]):
                    tcW = tc_el.xpath("./w:tcPr/w:tcW")
                    if tcW:
                        tcW[0].set(qn("w:w"), str(w))
            else:
                for c_idx, val in enumerate(vals):
                    tc_el = row._tr.findall(qn("w:tc"))[c_idx]
                    tcW = tc_el.xpath("./w:tcPr/w:tcW")
                    if tcW:
                        tcW[0].set(qn("w:w"), str(col_widths[c_idx]))
                    set_cell_text(
                        row.cells[c_idx],
                        val,
                        bold=is_hdr,
                        center=(is_hdr or c_idx in (0, 3, 4, 5)),
                    )

    if len(schedule_tables) == 3:
        write_schedule_rows(schedule_tables[0], t2_rows)
        write_schedule_rows(schedule_tables[1], t3_rows)
        write_schedule_rows(schedule_tables[2], t4_rows)
    else:
        write_schedule_rows(schedule_tables[0], t2_rows + t3_rows[1:] + t4_rows)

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

    print(f"UPDATED CLEANLY: {docx_path} ({os.path.getsize(docx_path):,} bytes)")


if __name__ == "__main__":
    update_bao_cao_intro()

