package com.javaweb.service;

import com.javaweb.ai.registry.ActionRegistry;
import com.javaweb.ai.registry.HelpRegistry;
import com.javaweb.ai.registry.PageInfo;
import com.javaweb.ai.registry.PageRegistry;
import com.javaweb.dao.BaoHanhSanPhamDAO;
import com.javaweb.dao.DichVuDanCuocDAO;
import com.javaweb.dao.DiscountDAO;
import com.javaweb.dao.OrderDAO;
import com.javaweb.dao.ProductDAO;
import com.javaweb.dao.TinTucDAO;
import com.javaweb.model.*;

import java.math.BigDecimal;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.text.Normalizer;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Enterprise Website-Aware AI Copilot Service & Action Agent.
 * Hỗ trợ đầy đủ tiếng Việt có dấu & không dấu, truy vấn trực tiếp database thật
 * (ProductDAO, OrderDAO, DiscountDAO, CouponService, BaoHanhSanPhamDAO, DichVuDanCuocDAO, TinTucDAO)
 * và tuân thủ phân quyền RBAC nghiêm ngặt.
 */
public class AICopilotService {
    private static final AICopilotService INSTANCE = new AICopilotService();

    private static final String SHOWROOM_ADDRESS = "498/6 Nguyễn Tri Phương, Phường Hòa Cường, Quận Hải Châu, Thành phố Đà Nẵng";
    private static final String SHOWROOM_HOTLINE = "0914 340 309";
    private static final String SHOWROOM_EMAIL = "datnguyen632009@gmail.com";
    private static final String COMPANY_NAME = "CÔNG TY TNHH THƯƠNG MẠI & THỂ THAO BADMINTON SHOP PRO";
    private static final String COMPANY_TAX_CODE = "048209002281";

    private static final List<String> STORE_BRANDS = Arrays.asList("Yonex", "Victor", "Li-Ning", "Mizuno", "Apacs");
    private static final Pattern ORDINAL_PATTERN = Pattern.compile("(?:cai|cay|vot|mau|san pham|mon|item)\\s*(?:thu|so)?\\s*([1-9]|nhat|hai|ba|bon|nam)");
    private static final Pattern ORDER_ID_PATTERN = Pattern.compile("(?:don hang|don|ma don|order)\\s*#?([0-9]+)");
    private static final Pattern PRICE_MAX_PATTERN = Pattern.compile("(?:duoi|toi da|khong qua|max|tam|khoang)\\s*([0-9]+(?:[.,][0-9]+)?)\\s*(trieu|tr|m|k|nghin)?");
    private static final Pattern PRICE_MIN_PATTERN = Pattern.compile("(?:tren|tu)\\s*([0-9]+(?:[.,][0-9]+)?)\\s*(trieu|tr|m|k|nghin)?");
    private static final Pattern DEBT_EXACT_WORD_PATTERN = Pattern.compile("(?:công nợ|dư nợ|thanh toán nợ|chưa thanh toán|\\bnợ\\b)");
    private static final Pattern WARRANTY_TOKEN_PATTERN = Pattern.compile("(?:serial|ma phieu|phieu bao hanh|bao hanh|ma)\\s*[:#]?\\s*([a-z0-9_-]*\\d[a-z0-9_-]*)", Pattern.CASE_INSENSITIVE);
    private static final Pattern STANDALONE_SERIAL_PATTERN = Pattern.compile("\\b((?:YNX|VCT|LN|MZN|APAC|BH|DH)[-_]?[A-Z0-9]*\\d+[A-Z0-9-]*)\\b", Pattern.CASE_INSENSITIVE);
    private static final Pattern PROMO_CODE_PATTERN = Pattern.compile("(?:mã\\s*(?:giảm(?:\\s*giá)?|khuyến\\s*mãi|ưu\\s*đãi)|ma\\s*(?:giam(?:\\s*gia)?|khuyen\\s*mai|uu\\s*dai)|voucher|coupon|code|mã)\\s*[:#]?\\s*([A-Za-z0-9_-]{3,20})", Pattern.CASE_INSENSITIVE);

    private final ProductDAO productDAO = new ProductDAO();
    private final OrderDAO orderDAO = new OrderDAO();
    private final DiscountDAO discountDAO;
    private final CouponService couponService;
    private final BaoHanhSanPhamDAO warrantyDAO = new BaoHanhSanPhamDAO();
    private final DichVuDanCuocDAO stringingDAO = new DichVuDanCuocDAO();
    private final TinTucDAO newsDAO = new TinTucDAO();
    private final PageRegistry pageRegistry = PageRegistry.getInstance();
    private final HelpRegistry helpRegistry = HelpRegistry.getInstance();

    public AICopilotService() {
        this(new DiscountDAO());
    }

    public AICopilotService(DiscountDAO discountDAO) {
        this.discountDAO = discountDAO != null ? discountDAO : new DiscountDAO();
        this.couponService = new CouponService(this.discountDAO);
    }

    public static AICopilotService getInstance() {
        return INSTANCE;
    }

    public AICopilotResponse processQuery(String query, NguoiDung user, String contextPath) {
        return processQuery(query, user, contextPath, new ConversationContext());
    }

    public AICopilotResponse processQuery(String query, NguoiDung user, String contextPath, ConversationContext context) {
        String safeContext = contextPath != null ? contextPath : "";
        String normalizedQuery = normalizeNoAccent(query);
        AICopilotResponse resp = executeQueryInternal(query, normalizedQuery, user, safeContext, context);
        return finalizeResponse(resp, normalizedQuery, safeContext);
    }

    private AICopilotResponse executeQueryInternal(String query, String qNorm, NguoiDung user, String contextPath, ConversationContext context) {
        if (context == null) {
            context = new ConversationContext();
        }

        if (query == null || query.trim().isEmpty()) {
            AICopilotResponse resp = new AICopilotResponse(
                    "Xin chào! Tôi là **Smash AI Copilot**, trợ lý thông minh của **SMASH Badminton**.\n\n" +
                    "Tôi hỗ trợ trực tiếp trên dữ liệu thật của cửa hàng: tư vấn **vợt cầu lông chính hãng** (Yonex, Victor, Li-Ning, Mizuno, Apacs), " +
                    "**đặt lịch căng cước 8.0kg - 14.0kg**, **tra cứu bảo hành Laser FRS**, **hóa đơn VAT**, **mã giảm giá** và **đơn hàng/công nợ**. Bạn cần hỗ trợ gì hôm nay?");
            resp.setSuggestions(Arrays.asList("Chỉ tôi cách đặt hàng", "Tư vấn vợt thiên công", "Bảng giá căng cước", "Xem mã giảm giá"));
            return resp;
        }

        String rawQuery = query.trim();
        String q = rawQuery.toLowerCase();
        context.addQuery(rawQuery);

        // 0. Từ chối trung thực các sản phẩm & dịch vụ website không cung cấp
        AICopilotResponse unsupportedResp = handleUnsupportedFeature(qNorm);
        if (unsupportedResp != null) {
            return unsupportedResp;
        }

        // 1. Giải thích trang hiện tại ("trang này làm gì")
        AICopilotResponse pageExplainResp = handleCurrentPageExplanation(qNorm, contextPath, context);
        if (pageExplainResp != null) {
            return pageExplainResp;
        }

        // 2. Chọn sản phẩm theo thứ tự từ kết quả vừa tìm ("cái thứ 2", "cây thứ 1")
        AICopilotResponse ordinalResp = handleOrdinalSelection(qNorm, contextPath, context);
        if (ordinalResp != null) {
            return ordinalResp;
        }

        // 3. Kiểm tra thông số/tồn kho/sức căng cho sản phẩm đang xem hoặc vừa chọn
        if (!hasAny(qNorm, "bang gia cang", "gia cang", "loai cuoc", "day cuoc", "dat lich cang", "cang cuoc o dau")) {
            AICopilotResponse currentProductResp = handleCurrentProductCheck(qNorm, contextPath, context);
            if (currentProductResp != null) {
                return currentProductResp;
            }
        }

        // 4. Tra cứu đơn hàng cụ thể theo ID (RBAC bắt buộc, kèm chi tiết sản phẩm & hóa đơn/hủy đơn)
        AICopilotResponse orderByIdResp = handleOrderLookupById(qNorm, user, contextPath, context);
        if (orderByIdResp != null) {
            return orderByIdResp;
        }

        // 5. Tra cứu phiếu căng cước, công nợ, đơn hàng của tài khoản và bảo hành theo mã Serial/BH
        AICopilotResponse personalOrWarrantyLookup = handleAccountAndWarrantyLookups(rawQuery, q, qNorm, user, contextPath);
        if (personalOrWarrantyLookup != null) {
            return personalOrWarrantyLookup;
        }

        // 5.5. Phân hệ Kỹ thuật viên & Quản trị viên (RBAC nghiêm ngặt)
        AICopilotResponse staffResp = handleAdminAndTechnicianNavigation(qNorm, user, contextPath);
        if (staffResp != null) {
            return staffResp;
        }

        // 6. Hướng dẫn thao tác quy trình, tài khoản & VIP
        AICopilotResponse workflowResp = handleWorkflowAndAccountGuides(qNorm, user, contextPath);
        if (workflowResp != null) {
            return workflowResp;
        }

        // 7. Điều hướng nghiệp vụ, vận chuyển, thanh toán, showroom, bảo hành, tin tức & hệ thống
        AICopilotResponse navResp = handleNavigationAndStoreInfo(qNorm, user, contextPath);
        if (navResp != null) {
            return navResp;
        }

        // 8. Mã giảm giá & Flash Sale thật từ hệ thống
        if (hasAny(qNorm, "voucher", "coupon", "ma giam", "ma khuyen", "khuyen mai", "uu dai", "flash sale", "giam gia")
                || q.matches(".*\\b(?:mã|code)\\s+[a-z0-9_-]{3,20}\\b.*")) {
            return buildPromotionsResponse(rawQuery, contextPath);
        }

        // 9. Thống kê tổng quan kho hàng / thương hiệu của cửa hàng
        if (hasAny(qNorm, "co nhung hang", "hang nao", "thuong hieu nao", "bao nhieu vot", "bao nhieu mau", "ban nhung gi", "danh muc nao")) {
            return buildCatalogOverviewResponse(contextPath);
        }

        // 10. Tư vấn & đặt lịch căng cước / chọn dây cước
        AICopilotResponse stringingResp = handleStringingConsultation(qNorm, contextPath);
        if (stringingResp != null) {
            return stringingResp;
        }

        // 11. Tư vấn & lọc tìm vợt thật từ database theo thương hiệu, lối đánh, mức giá hoặc từ khóa
        AICopilotResponse productSearchResp = handleProductConsultationAndSearch(qNorm, contextPath, context);
        if (productSearchResp != null) {
            return productSearchResp;
        }

        // 12. Trí tuệ chuyên môn cầu lông (Gemini có neo dữ liệu thật -> fallback tri thức offline chuẩn hệ thống)
        String outsideAnswer = resolveOmniscientAIAnswer(rawQuery, qNorm);
        if (outsideAnswer != null && !outsideAnswer.isEmpty()) {
            AICopilotResponse resp = new AICopilotResponse(outsideAnswer);
            resp.setSuggestions(Arrays.asList("Tư vấn vợt thiên công", "Bảng giá căng cước", "Xem mã giảm giá", "Chỉ tôi cách đặt hàng"));
            return resp;
        }

        AICopilotResponse fallback = new AICopilotResponse(
                "Chào bạn! Tôi là **Smash AI Copilot** của **SMASH Badminton**.\n\n" +
                "Bạn có thể hỏi tôi về:\n" +
                "• **Tìm & tư vấn vợt thật trong kho:** *\"Tìm vợt Yonex thiên công dưới 3 triệu\"*, *\"Vợt cân bằng giá rẻ\"*\n" +
                "• **Dịch vụ căng cước BWF:** *\"Bảng giá căng cước\"*, *\"Nên căng bao nhiêu kg?\"*\n" +
                "• **Bảo hành & Hóa đơn:** *\"Chính sách bảo hành\"*, *\"Tra cứu mã số thuế và hóa đơn VAT\"*\n" +
                "• **Tài khoản & đơn hàng:** *\"Đơn hàng của tôi\"*, *\"Kiểm tra công nợ\"*, *\"Xem mã giảm giá\"*");
        fallback.setSuggestions(Arrays.asList("Tìm vợt thiên công", "Bảng giá căng cước", "Chính sách bảo hành", "Chỉ tôi cách đặt hàng"));
        return fallback;
    }

    private AICopilotResponse handleUnsupportedFeature(String qNorm) {
        boolean unsupportedExternal = hasAny(qNorm,
                "ve may bay", "dat ve", "may bay", "khach san", "du lich", "dat phong",
                "dat san", "thue san", "book san", "san cau long");

        boolean buyIntent = hasAny(qNorm, "ban ", "mua ", "tim ", "co ban", "shop co", "cua hang co", "gia ");
        boolean unsupportedProduct = (qNorm.contains("giay") && (buyIntent || hasAny(qNorm, "giay cau long", "giay yonex", "giay victor", "giay lining")))
                || hasAny(qNorm, "ao cau long", "quan cau long", "quan ao", "vay cau long", "balo", "tui vot", "tui dung vot", "ong cau", "qua cau")
                || (buyIntent && hasAny(qNorm, "phu kien", "quan can", "tat cau long", "vo cau long"));

        if (!unsupportedExternal && !unsupportedProduct) {
            return null;
        }

        AICopilotResponse resp = new AICopilotResponse();
        if (unsupportedProduct) {
            resp.setReply("Dạ, **Website hiện tại chưa cung cấp** mặt hàng giày, trang phục, balo hay phụ kiện này. " +
                    "Hệ thống **SMASH Badminton** hiện tập trung kinh doanh **100% vợt cầu lông chính hãng** thuộc 5 thương hiệu " +
                    "(**Yonex, Victor, Li-Ning, Mizuno, Apacs**) cùng dịch vụ **căng cước chuẩn BWF** và **bảo hành Laser FRS**.");
        } else {
            resp.setReply("Dạ, **Website hiện tại chưa cung cấp** dịch vụ này. Hệ thống **SMASH Badminton** chỉ chuyên phân phối " +
                    "**vợt cầu lông chính hãng** (Yonex, Victor, Li-Ning, Mizuno, Apacs) cùng dịch vụ **căng cước BWF** (`/stringing/booking`), " +
                    "**bảo hành điện tử** và **xuất hóa đơn VAT**.");
        }
        resp.setActionType(null);
        resp.setActionUrl(null);
        resp.setSuggestions(Arrays.asList("Có những hãng vợt nào?", "Bảng giá căng cước", "Chính sách bảo hành"));
        return resp;
    }

    private AICopilotResponse handleCurrentPageExplanation(String qNorm, String contextPath, ConversationContext context) {
        if (!hasAny(qNorm, "trang nay", "trang hien tai", "o day lam gi", "day la dau", "muc nay", "huong dan trang")) {
            return null;
        }
        AICopilotResponse resp = new AICopilotResponse();
        String currPage = context.getCurrentPage();
        PageInfo pageInfo = pageRegistry.getPage(currPage, contextPath);
        if (pageInfo != null) {
            StringBuilder sb = new StringBuilder();
            sb.append("📄 **Bạn đang ở trang: ").append(pageInfo.getName()).append("** (`").append(pageInfo.getUrl()).append("`)\n\n");
            sb.append("• **Mục đích:** ").append(pageInfo.getPurpose()).append("\n\n");
            if (!pageInfo.getFeatures().isEmpty()) {
                sb.append("• **Các tính năng khả dụng:**\n");
                for (String f : pageInfo.getFeatures()) {
                    sb.append("  - ").append(f).append("\n");
                }
            }
            if (!pageInfo.getKeyUiElements().isEmpty()) {
                sb.append("\n• **Các nút bấm chính trên giao diện:**\n");
                for (Map.Entry<String, String> entry : pageInfo.getKeyUiElements().entrySet()) {
                    sb.append("  - **").append(entry.getKey()).append(":** ").append(entry.getValue()).append("\n");
                }
            }
            if (!pageInfo.getNavigablePages().isEmpty()) {
                sb.append("\n• **Trang liên quan tiếp theo:** ");
                for (int i = 0; i < pageInfo.getNavigablePages().size(); i++) {
                    if (i > 0) sb.append(" ");
                    sb.append("`").append(pageInfo.getNavigablePages().get(i)).append("`");
                }
            }
            resp.setReply(sb.toString());
            resp.setActionType(ActionRegistry.ACTION_EXPLAIN_PAGE);
            resp.setSuggestions(Arrays.asList("Chỉ tôi cách đặt hàng", "Tìm vợt Yonex", "Mở giỏ hàng"));
            return resp;
        }

        resp.setReply("Bạn đang ở trang: **" + (context.getPageTitle() != null ? context.getPageTitle() : "SMASH Badminton")
                + "** (`" + (currPage != null ? currPage : "/home") + "`). Bạn cần tôi hướng dẫn quy trình nào trên hệ thống?");
        resp.setSuggestions(Arrays.asList("Chỉ tôi cách đặt hàng", "Mở giỏ hàng", "Tìm vợt Yonex"));
        return resp;
    }

    private AICopilotResponse handleOrdinalSelection(String qNorm, String contextPath, ConversationContext context) {
        Matcher ordinalMatcher = ORDINAL_PATTERN.matcher(qNorm);
        if (!ordinalMatcher.find()) {
            return null;
        }
        AICopilotResponse resp = new AICopilotResponse();
        int index = parseOrdinal(ordinalMatcher.group(1));
        List<SanPham> lastResults = context.getLastSearchResults();
        if (lastResults == null || lastResults.isEmpty()) {
            resp.setReply("Hiện tại chưa có danh sách vợt nào vừa tìm kiếm. Bạn hãy nhập nhu cầu tìm vợt trước (Ví dụ: *\"Tìm vợt Yonex\"* hoặc *\"Tìm vợt thiên công dưới 3 triệu\"*) nhé!");
            resp.setSuggestions(Arrays.asList("Tìm vợt Yonex", "Tìm vợt Victor", "Tìm vợt thiên công"));
            return resp;
        }
        if (index < 1 || index > lastResults.size()) {
            resp.setReply("Danh sách vừa tìm kiếm chỉ có **" + lastResults.size() + "** sản phẩm. Vui lòng chọn từ 1 đến " + lastResults.size() + ".");
            return resp;
        }

        SanPham selected = lastResults.get(index - 1);
        context.setLastSelectedProduct(selected);
        resp.setReply("🏸 **Đã chọn sản phẩm thứ " + index + ": " + selected.getTenSanPham() + "**\n\n" +
                "• **Giá bán:** " + formatMoney(selected.getGia()) + "\n" +
                "• **Tồn kho thực tế:** " + (selected.getSoLuongTon() > 0 ? selected.getSoLuongTon() + " cây (Còn hàng)" : "Tạm hết hàng") + "\n" +
                formatProductSpecsLine(selected) + "\n\n" +
                "Bạn có thể nhấn nút bên dưới để mở ngay trang chi tiết sản phẩm.");
        resp.setActionType(ActionRegistry.ACTION_OPEN_PRODUCT);
        resp.setActionUrl(contextPath + "/product/detail?id=" + selected.getMaSanPham());
        resp.setActionLabel("Xem Chi Tiết: " + selected.getTenSanPham());
        resp.setSuggestions(Arrays.asList("Sản phẩm này còn hàng không?", "Nên căng cây này bao nhiêu kg?", "Chỉ tôi cách đặt hàng"));
        return resp;
    }

    private AICopilotResponse handleCurrentProductCheck(String qNorm, String contextPath, ConversationContext context) {
        if (!hasAny(qNorm, "san pham nay", "cay vot nay", "cay nay", "cai nay", "con hang khong", "ton kho bao nhieu", "gia bao nhieu", "nang may", "thong so", "cang cay nay")) {
            return null;
        }
        Integer targetProductId = extractCurrentProductId(context);
        if (targetProductId == null) {
            return null;
        }
        SanPham sp = null;
        try {
            sp = productDAO.getProductById(targetProductId);
        } catch (Exception ignored) {
        }
        if (sp == null && context.getLastSelectedProduct() != null && context.getLastSelectedProduct().getMaSanPham() == targetProductId) {
            sp = context.getLastSelectedProduct();
        }
        if (sp == null) {
            return null;
        }

        context.setLastSelectedProduct(sp);
        boolean inStock = sp.getSoLuongTon() > 0;
        StringBuilder sb = new StringBuilder();
        sb.append("🏸 **Thông tin sản phẩm hiện tại: ").append(sp.getTenSanPham()).append("**\n\n")
          .append("• **Tình trạng kho:** ").append(inStock ? "✅ Còn " + sp.getSoLuongTon() + " cây sẵn sàng giao" : "❌ Tạm hết hàng").append("\n")
          .append("• **Giá niêm yết:** ").append(formatMoney(sp.getGia())).append("\n")
          .append(formatProductSpecsLine(sp));
        if (sp.getDacTinhThucChien() != null && !sp.getDacTinhThucChien().trim().isEmpty()) {
            sb.append("\n• **Đặc tính thực chiến:** ").append(sp.getDacTinhThucChien().trim());
        }
        if (qNorm.contains("cang") || qNorm.contains("kg")) {
            sb.append("\n\n⚖️ **Gợi ý mức căng:** Người mới nên căng **9.0kg - 10.0kg**, phong trào khá **10.5kg - 11.5kg**, chuyên nghiệp **12.0kg - 13.5kg** (dải hệ thống **8.0kg - 14.0kg** tại `/stringing/booking`).");
        } else {
            sb.append("\n\n").append(inStock ? "💡 Để đặt mua, hãy nhấn **\"Thêm vào giỏ hàng\"** trên trang chi tiết." : "⚠️ Sản phẩm đang tạm hết hàng, bạn có thể xem các mẫu cùng lối đánh.");
        }

        AICopilotResponse resp = new AICopilotResponse(sb.toString());
        resp.setActionType(ActionRegistry.ACTION_CHECK_STOCK);
        resp.setActionUrl(contextPath + "/product/detail?id=" + sp.getMaSanPham());
        resp.setActionLabel("Xem Tại Trang Chi Tiết");
        resp.setSuggestions(Arrays.asList("Chỉ tôi cách đặt hàng", "So sánh vợt", "Mở giỏ hàng"));
        return resp;
    }

    private AICopilotResponse handleOrderLookupById(String qNorm, NguoiDung user, String contextPath, ConversationContext context) {
        Matcher orderMatcher = ORDER_ID_PATTERN.matcher(qNorm);
        if (!orderMatcher.find()) {
            return null;
        }
        int orderId = Integer.parseInt(orderMatcher.group(1));
        AICopilotResponse resp = new AICopilotResponse();
        DonHang dh = null;
        try {
            dh = orderDAO.getOrderById(orderId);
        } catch (Exception ignored) {
        }
        if (dh == null) {
            resp.setReply("Hệ thống kiểm tra thực tế: Không tìm thấy đơn hàng nào có mã **#" + orderId + "**. Vui lòng kiểm tra lại tại `/order-history`.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/order-history");
            resp.setActionLabel("Mở Lịch Sử Đơn Hàng");
            return resp;
        }
        if (user == null) {
            resp.setReply("Đơn hàng **#" + orderId + "** đã tồn tại trên hệ thống. Vui lòng **đăng nhập** bằng tài khoản đặt hàng để xem chi tiết bảo mật.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/login");
            resp.setActionLabel("Đăng Nhập Tài Khoản");
            return resp;
        }
        if (user.getMaNguoiDung() != dh.getMaNguoiDung() && !"Admin".equalsIgnoreCase(user.getVaiTro())) {
            resp.setReply("⚠️ Đơn hàng **#" + orderId + "** thuộc về tài khoản khác. Để bảo vệ thông tin riêng tư, bạn chỉ có thể xem đơn hàng của chính mình.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/order-history");
            resp.setActionLabel("Xem Đơn Hàng Của Tôi");
            return resp;
        }

        context.setLastSelectedOrderId(orderId);
        boolean wantsInvoice = hasAny(qNorm, "hoa don", "vat", "word", "pdf") || qNorm.matches(".*\\bin\\b.*");
        boolean wantsCancel = qNorm.contains("huy");
        String statusText = safeText(dh.getTrangThaiDonHang(), "Đang cập nhật");

        StringBuilder reply = new StringBuilder();
        reply.append("🔍 **Thông Tin Đơn Hàng #").append(orderId).append("**:\n\n")
             .append("• **Trạng thái xử lý:** ").append(statusText).append("\n")
             .append("• **Thanh toán:** ").append(safeText(dh.getTrangThaiThanhToan(), "Chưa thanh toán"))
             .append(" (").append(safeText(dh.getPhuongThucThanhToan(), "COD")).append(")\n")
             .append("• **Tổng thanh toán:** ").append(formatMoney(dh.getTongTien())).append("\n")
             .append("• **Địa chỉ nhận hàng:** ").append(safeText(dh.getDiaChiGiaoHang(), "Chưa cập nhật"));

        try {
            List<ChiTietDonHang> items = orderDAO.getOrderDetails(orderId);
            if (items != null && !items.isEmpty()) {
                reply.append("\n• **Sản phẩm trong đơn:**\n");
                int itemLimit = Math.min(items.size(), 5);
                for (int i = 0; i < itemLimit; i++) {
                    ChiTietDonHang item = items.get(i);
                    reply.append("  - ").append(item.getTenSanPhamSnapshot())
                         .append(" × ").append(item.getSoLuong())
                         .append(" (").append(formatMoney(item.getGiaBan())).append(")\n");
                }
            }
        } catch (Exception ignored) {
        }

        if (wantsCancel) {
            boolean canCustomerCancel = "Chờ xác nhận".equalsIgnoreCase(statusText) || "Pending".equalsIgnoreCase(statusText);
            reply.append("\n📌 **Khả năng hủy đơn:** ")
                 .append(canCustomerCancel
                         ? "Đơn đang ở trạng thái **Chờ xác nhận** nên bạn có thể tự hủy trực tiếp tại `/order/detail?id=" + orderId + "`."
                         : "Đơn đã qua bước *Chờ xác nhận* (`" + statusText + "`) nên không thể tự hủy online — vui lòng liên hệ CSKH tại `/contact` (" + SHOWROOM_HOTLINE + ").");
        }
        if (wantsInvoice) {
            reply.append("\n🧾 **Xuất hóa đơn điện tử đơn #").append(orderId).append(":** ")
                 .append("Xem/In PDF A4 tại `/order/invoice?id=").append(orderId)
                 .append("` hoặc tải file Word tại `/order/invoice/docx?id=").append(orderId).append("`.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/order/invoice?id=" + orderId);
            resp.setActionLabel("Mở Hóa Đơn Đơn #" + orderId);
        } else {
            resp.setActionType(ActionRegistry.ACTION_OPEN_ORDER);
            resp.setActionUrl(contextPath + "/order/detail?id=" + orderId);
            resp.setActionLabel("Xem Chi Tiết Đơn #" + orderId);
        }
        resp.setReply(reply.toString());
        resp.setSuggestions(Arrays.asList("Hủy đơn #" + orderId + " được không?", "Xuất hóa đơn đơn #" + orderId, "Lịch sử đơn hàng của tôi"));
        return resp;
    }

    private AICopilotResponse handleAccountAndWarrantyLookups(String rawQuery, String q, String qNorm, NguoiDung user, String contextPath) {
        String serialToken = extractWarrantyToken(rawQuery, qNorm);
        if (serialToken != null) {
            return lookupWarrantyByToken(serialToken, user, contextPath);
        }

        if (isDebtQuery(q, qNorm)) {
            return buildDebtLookupResponse(user, contextPath);
        }

        if (hasAny(qNorm, "lich su don", "don hang cua toi", "kiem tra don", "don gan day", "don cua toi")) {
            return buildUserOrdersResponse(user, contextPath);
        }

        if (hasAny(qNorm, "phieu cang", "lich cang", "tien do cang", "cang cuoc cua toi") && !qNorm.contains("dat lich")) {
            return buildUserStringingTicketsResponse(user, contextPath);
        }

        return null;
    }

    private AICopilotResponse lookupWarrantyByToken(String token, NguoiDung user, String contextPath) {
        AICopilotResponse resp = new AICopilotResponse();
        BaoHanhSanPham bh = null;
        try {
            bh = warrantyDAO.findWarrantyBySerialOrOrder(token, user != null ? user.getMaNguoiDung() : null);
        } catch (Exception ignored) {
        }

        if (bh == null) {
            resp.setReply("🛡️ Không tìm thấy hồ sơ bảo hành khớp với mã **`" + token + "`** trong hệ thống Laser FRS.\n\n" +
                    "Bạn có thể nhập trực tiếp **Số Serial khắc laser**, **Mã phiếu bảo hành (`BH...`)** hoặc **Mã đơn hàng (`DH...`)** tại `/warranty/lookup`.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/warranty/lookup");
            resp.setActionLabel("Mở Cổng Tra Cứu Bảo Hành");
            resp.setSuggestions(Arrays.asList("Chính sách bảo hành", "Yêu cầu bảo hành làm sao?"));
            return resp;
        }

        SimpleDateFormat df = new SimpleDateFormat("dd/MM/yyyy");
        String expiryText = bh.getNgayHetHan() != null ? df.format(bh.getNgayHetHan()) : "Đang cập nhật";
        resp.setReply("🛡️ **Hồ Sơ Bảo Hành Laser FRS (`" + token + "`)**:\n\n" +
                "• **Mã phiếu:** " + safeText(bh.getMaPhieuBaoHanh(), "#" + bh.getMaBaoHanh()) + "\n" +
                "• **Sản phẩm:** " + safeText(bh.getTenSanPham(), "Vợt cầu lông chính hãng") + "\n" +
                "• **Serial Laser:** `" + safeText(bh.getSerialVot(), "Đang cập nhật") + "`\n" +
                "• **Hạn bảo hành:** " + expiryText + "\n" +
                "• **Trạng thái:** " + safeText(bh.getTrangThai(), "Còn bảo hành"));
        resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
        resp.setActionUrl(contextPath + "/warranty/lookup");
        resp.setActionLabel("Xem Chi Tiết Tại Cổng Bảo Hành");
        resp.setSuggestions(Arrays.asList("Chính sách bảo hành", "Yêu cầu bảo hành làm sao?"));
        return resp;
    }

    private AICopilotResponse buildDebtLookupResponse(NguoiDung user, String contextPath) {
        AICopilotResponse resp = new AICopilotResponse();
        if (user == null) {
            resp.setReply("💳 Vui lòng **đăng nhập** để kiểm tra số dư công nợ và thanh toán VietQR các đơn hàng chưa tất toán của bạn.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/login");
            resp.setActionLabel("Đăng Nhập Ngay");
            return resp;
        }

        List<DonHang> unpaidOrders = new ArrayList<>();
        try {
            List<DonHang> fetched = orderDAO.getUnpaidOrdersByUserId(user.getMaNguoiDung());
            if (fetched != null) {
                unpaidOrders = fetched;
            }
        } catch (Exception ignored) {
        }

        if (unpaidOrders.isEmpty()) {
            resp.setReply("💳 Chào **" + user.getHoTen() + "**, bạn hiện **không có đơn hàng nào đang nợ thanh toán** (Tổng dư nợ: **0 đồng**).");
        } else {
            BigDecimal totalDebt = BigDecimal.ZERO;
            StringBuilder sb = new StringBuilder();
            sb.append("💳 **Công Nợ Hiện Tại Của ").append(user.getHoTen()).append("**:\n\n");
            int limit = Math.min(unpaidOrders.size(), 4);
            for (int i = 0; i < unpaidOrders.size(); i++) {
                DonHang dh = unpaidOrders.get(i);
                if (dh.getTongTien() != null) {
                    totalDebt = totalDebt.add(dh.getTongTien());
                }
                if (i < limit) {
                    sb.append("• **Đơn #").append(dh.getMaDonHang()).append("**: ")
                      .append(formatMoney(dh.getTongTien()))
                      .append(" — ").append(safeText(dh.getTrangThaiDonHang(), "Đang xử lý")).append("\n");
                }
            }
            sb.append("\n• **Tổng số đơn chưa thanh toán:** ").append(unpaidOrders.size())
              .append("\n• **Tổng dư nợ:** **").append(formatMoney(totalDebt)).append("**");
            resp.setReply(sb.toString());
        }
        resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
        resp.setActionUrl(contextPath + "/customer/debt");
        resp.setActionLabel("Mở Cổng Quản Lý Công Nợ");
        resp.setSuggestions(Arrays.asList("Lịch sử thanh toán", "Lịch sử đơn hàng của tôi"));
        return resp;
    }

    private AICopilotResponse buildUserOrdersResponse(NguoiDung user, String contextPath) {
        AICopilotResponse resp = new AICopilotResponse();
        if (user == null) {
            resp.setReply("Vui lòng **đăng nhập** tài khoản để tra cứu danh sách đơn hàng cá nhân của bạn.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/login");
            resp.setActionLabel("Đăng Nhập Ngay");
            return resp;
        }

        List<DonHang> orders = new ArrayList<>();
        try {
            List<DonHang> fetched = orderDAO.getOrdersByUserId(user.getMaNguoiDung());
            if (fetched != null) {
                orders = fetched;
            }
        } catch (Exception ignored) {
        }

        if (orders.isEmpty()) {
            resp.setReply("📦 Chào **" + user.getHoTen() + "**, hiện tại tài khoản của bạn chưa có đơn hàng nào. Bạn có thể xem lại hoặc quản lý tại `/order-history`.");
        } else {
            StringBuilder sb = new StringBuilder();
            sb.append("📦 **Đơn Hàng Gần Đây Của ").append(user.getHoTen()).append("** (Tổng **").append(orders.size()).append("** đơn):\n\n");
            int limit = Math.min(orders.size(), 4);
            for (int i = 0; i < limit; i++) {
                DonHang dh = orders.get(i);
                sb.append("• **Đơn #").append(dh.getMaDonHang()).append("**: ")
                  .append(formatMoney(dh.getTongTien()))
                  .append(" — *").append(safeText(dh.getTrangThaiDonHang(), "Đang xử lý")).append("*\n");
            }
            sb.append("\n👉 Nhắn **\"Kiểm tra đơn #mã\"** để xem chi tiết sản phẩm & thanh toán hoặc mở `/order-history`.");
            resp.setReply(sb.toString());
        }
        resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
        resp.setActionUrl(contextPath + "/order-history");
        resp.setActionLabel("Mở Lịch Sử Đơn Hàng");
        resp.setSuggestions(Arrays.asList("Kiểm tra công nợ", "Tra cứu hóa đơn & MST", "Chính sách bảo hành"));
        return resp;
    }

    private AICopilotResponse buildUserStringingTicketsResponse(NguoiDung user, String contextPath) {
        AICopilotResponse resp = new AICopilotResponse();
        if (user == null) {
            resp.setReply("⚡ Vui lòng **đăng nhập** để kiểm tra các phiếu đặt lịch căng cước của bạn hoặc đặt lịch ngay tại `/stringing/booking`.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/stringing/booking");
            resp.setActionLabel("Mở Trang Đặt Lịch Căng Cước");
            return resp;
        }

        List<DichVuDanCuoc> tickets = new ArrayList<>();
        try {
            List<DichVuDanCuoc> fetched = stringingDAO.getTicketsByUserIdOrPhone(user.getMaNguoiDung(), user.getSoDienThoai());
            if (fetched != null) {
                tickets = fetched;
            }
        } catch (Exception ignored) {
        }

        if (tickets.isEmpty()) {
            resp.setReply("⚡ Chào **" + user.getHoTen() + "**, hiện tại bạn chưa có phiếu căng cước nào. Bạn có thể đặt lịch căng cước BWF tại `/stringing/booking`.");
            resp.setActionUrl(contextPath + "/stringing/booking");
            resp.setActionLabel("Đặt Lịch Căng Cước Ngay");
        } else {
            StringBuilder sb = new StringBuilder();
            sb.append("⚡ **Phiếu Căng Cước Của ").append(user.getHoTen()).append("** (**").append(tickets.size()).append("** phiếu):\n\n");
            int limit = Math.min(tickets.size(), 4);
            for (int i = 0; i < limit; i++) {
                DichVuDanCuoc t = tickets.get(i);
                sb.append("• **Phiếu ").append(safeText(t.getMaPhieuHienThi(), "#" + t.getMaPhieuDan())).append("**: ")
                  .append(safeText(t.getTenVot(), "Vợt cầu lông"))
                  .append(" (").append(safeText(t.getLoaiCuoc(), "BG65"))
                  .append(" — ").append(t.getSoKyCangKg() != null ? t.getSoKyCangKg() + "kg" : "10.5kg").append(") — *")
                  .append(safeText(t.getTrangThai(), "Chờ xử lý")).append("*\n");
            }
            resp.setReply(sb.toString());
            resp.setActionUrl(contextPath + "/customer/dashboard");
            resp.setActionLabel("Xem Chi Tiết Tại Hub Khách Hàng");
        }
        resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
        return resp;
    }

    private AICopilotResponse handleAdminAndTechnicianNavigation(String qNorm, NguoiDung user, String contextPath) {
        boolean wantsTechnician = hasAny(qNorm, "ky thuat vien", "technician", "ban lam viec");
        boolean wantsAdmin = hasAny(qNorm,
                "admin", "quan tri", "customer 360", "customer360",
                "p&l", "pnl", "audit log", "nhat ky he thong", "xuat csv");

        if (!wantsTechnician && !wantsAdmin) {
            return null;
        }

        boolean isAdmin = user != null && "Admin".equalsIgnoreCase(user.getVaiTro());
        boolean isTech = user != null && ("Admin".equalsIgnoreCase(user.getVaiTro()) || "Technician".equalsIgnoreCase(user.getVaiTro()));

        if (wantsTechnician && !wantsAdmin) {
            if (!isTech) {
                AICopilotResponse denied = new AICopilotResponse(
                        "⚠️ Khu vực **Bàn Làm Việc Kỹ Thuật Viên** chỉ dành cho tài khoản **Technician** hoặc **Admin**. " +
                        "Khách hàng có thể đặt lịch căng cước tại `/stringing/booking` hoặc tra cứu bảo hành tại `/warranty/lookup`.");
                if (user == null) {
                    denied.setActionType(ActionRegistry.ACTION_NAVIGATE);
                    denied.setActionUrl(contextPath + "/login");
                    denied.setActionLabel("Đăng Nhập Tài Khoản");
                }
                return denied;
            }
            AICopilotResponse resp = new AICopilotResponse(helpRegistry.getGuide("TECHNICIAN"));
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/technician");
            resp.setActionLabel("Mở Bàn Làm Việc Kỹ Thuật");
            return resp;
        }

        if (!isAdmin) {
            AICopilotResponse denied = new AICopilotResponse(
                    "⚠️ Các đường dẫn quản trị hệ thống chỉ dành riêng cho tài khoản **Quản trị viên (Admin)** đã đăng nhập.");
            if (user == null) {
                denied.setActionType(ActionRegistry.ACTION_NAVIGATE);
                denied.setActionUrl(contextPath + "/login");
                denied.setActionLabel("Đăng Nhập Tài Khoản Admin");
            }
            return denied;
        }

        String targetRoute = "/admin/dashboard";
        String targetLabel = "Vào Apex Admin Dashboard";
        String summary;

        if (hasAny(qNorm, "nha cung cap", "supplier", "ncc")) {
            targetRoute = "/admin/suppliers";
            targetLabel = "Mở Quản Lý Nhà Cung Cấp";
            summary = "🚚 **Quản Lý Nhà Cung Cấp (`/admin/suppliers`):** Thêm, sửa, đổi trạng thái và quản lý danh bạ đối tác phân phối (`NHA_CUNG_CAP`).";
        } else if (hasAny(qNorm, "pos", "ca lam", "shift")) {
            targetRoute = "/admin/shifts";
            targetLabel = "Mở Quản Lý Ca Làm Việc POS";
            summary = "🕒 **Quản Lý Ca Làm Việc POS (`/admin/shifts`):** Mở ca, ghi nhận doanh thu tiền mặt/chuyển khoản và chốt sổ két tiền (`CA_LAM_VIEC`).";
        } else if (hasAny(qNorm, "cau hinh he thong", "system-config", "kill-switch", "bao tri")) {
            targetRoute = "/admin/system-config";
            targetLabel = "Mở Cấu Hình Hệ Thống";
            summary = "⚙️ **Cấu Hình Hệ Thống (`/admin/system-config`):** Bật/tắt Maintenance Mode, Payment Kill-Switch và tham số động (`SYSTEM_CONFIG`).";
        } else if (hasAny(qNorm, "command-center")) {
            targetRoute = "/admin/dashboard";
            targetLabel = "Mở Admin Dashboard";
            summary = "ℹ️ Đường dẫn cũ `/admin/command-center` đã tinh gọn và tự động chuyển hướng về `/admin/dashboard`.";
        } else if (hasAny(qNorm, "phieu nhap", "goods-receipt", "nhap kho")) {
            targetRoute = "/admin/inventory";
            targetLabel = "Mở Quản Lý Tồn Kho Admin";
            summary = "ℹ️ Đường dẫn `/admin/goods-receipts` đã tinh gọn chuyển hướng về `/admin/inventory` để cập nhật tồn kho trực tiếp.";
        } else if (hasAny(qNorm, "360", "khach hang")) {
            targetRoute = "/admin/customer360";
            targetLabel = "Mở Khách Hàng 360°";
            summary = "🔎 **Khách Hàng 360° (`/admin/customer360`):** Tra cứu hồ sơ khách hàng theo **MST**, **ID** hoặc **từ khóa** kèm lịch sử mua hàng từ hóa đơn.";
        } else if (hasAny(qNorm, "p&l", "pnl", "tai chinh", "loi nhuan")) {
            targetRoute = "/admin/financial-pnl";
            targetLabel = "Mở Báo Cáo Tài Chính P&L";
            summary = "📊 **Báo Cáo Tài Chính P&L (`/admin/financial-pnl`):** Tổng hợp doanh thu bán vợt, doanh thu dịch vụ căng cước và phân tích P&L.";
        } else if (hasAny(qNorm, "xuat csv", "export")) {
            targetRoute = "/admin/export?type=orders";
            targetLabel = "Xuất CSV Đơn Hàng";
            summary = "📥 **Xuất Dữ Liệu CSV (`/admin/export`):** Hỗ trợ tham số `?type=orders`, `?type=users`, `?type=revenue` và xuất audit logs tại `/admin/logs?action=export`.";
        } else if (hasAny(qNorm, "log", "nhat ky", "audit")) {
            targetRoute = "/admin/logs";
            targetLabel = "Mở Nhật Ký Hệ Thống";
            summary = "📝 **Nhật Ký Hệ Thống (`/admin/logs`):** Lọc lịch sử thao tác theo bảng/ngày/từ khóa và hỗ trợ xuất CSV (`?action=export`).";
        } else if (hasAny(qNorm, "don hang", "duyet don")) {
            targetRoute = "/admin/orders";
            targetLabel = "Mở Quản Lý Đơn Hàng";
            summary = "📦 **Quản Lý Đơn Hàng (`/admin/orders`):** Lọc trạng thái, xem chi tiết và chuyển trạng thái (*Chờ xác nhận → Đang xử lý → Đang giao hàng → Hoàn thành* hoặc *Đã hủy*).";
        } else if (qNorm.contains("thanh toan")) {
            targetRoute = "/admin/payments";
            targetLabel = "Mở Quản Lý Thanh Toán";
            summary = "💳 **Quản Lý Thanh Toán (`/admin/payments`):** Đối soát giao dịch COD/VietQR và duyệt thanh toán đơn hàng.";
        } else if (qNorm.contains("hoa don")) {
            targetRoute = "/admin/invoices";
            targetLabel = "Mở Quản Lý Hóa Đơn";
            summary = "🧾 **Quản Lý Hóa Đơn (`/admin/invoices`):** Tra cứu, lọc trạng thái và xem chi tiết hóa đơn điện tử VAT.";
        } else if (qNorm.contains("ton kho")) {
            targetRoute = "/admin/inventory";
            targetLabel = "Mở Quản Lý Tồn Kho";
            summary = "🏭 **Quản Lý Tồn Kho (`/admin/inventory`):** Cảnh báo sản phẩm dưới ngưỡng và cập nhật nhanh số lượng tồn từng mẫu vợt.";
        } else if (qNorm.contains("san pham")) {
            targetRoute = "/admin/products";
            targetLabel = "Mở Quản Lý Sản Phẩm";
            summary = "🏸 **Quản Lý Sản Phẩm (`/admin/products`):** Thêm mới, chỉnh sửa thông số vợt, upload ảnh đại diện và xuất danh sách.";
        } else if (hasAny(qNorm, "danh muc", "thuong hieu")) {
            targetRoute = "/admin/categories";
            targetLabel = "Mở Quản Lý Danh Mục";
            summary = "🗂️ **Quản Lý Danh Mục (`/admin/categories`):** Quản lý 5 danh mục thương hiệu chính hãng.";
        } else if (hasAny(qNorm, "khuyen mai", "voucher", "giam gia", "flash sale")) {
            targetRoute = "/admin/discounts";
            targetLabel = "Mở Quản Lý Mã Giảm Giá";
            summary = "🎁 **Quản Lý Mã Giảm Giá (`/admin/discounts`):** Tạo mới, chỉnh sửa và thiết lập lịch Flash Sale.";
        } else if (hasAny(qNorm, "diem thuong", "reward", "vip")) {
            targetRoute = "/admin/rewards";
            targetLabel = "Mở Quản Lý Điểm Thưởng";
            summary = "⭐ **Quản Lý Điểm Thưởng (`/admin/rewards`):** Đồng bộ và cập nhật điểm thưởng thành viên VIP.";
        } else if (hasAny(qNorm, "cang", "cuoc", "dan")) {
            targetRoute = "/admin/stringing";
            targetLabel = "Mở Quản Lý Căng Cước";
            summary = "⚡ **Quản Lý Phiếu Căng Cước (`/admin/stringing`):** Tiếp nhận, báo giá, phân công kỹ thuật viên và cập nhật tiến độ.";
        } else if (qNorm.contains("bao hanh")) {
            targetRoute = "/admin/warranty";
            targetLabel = "Mở Quản Lý Bảo Hành";
            summary = "🛡️ **Quản Lý Bảo Hành (`/admin/warranty`):** Cấp bảo hành theo đơn, tra cứu Serial và thẩm định yêu cầu bảo hành.";
        } else if (hasAny(qNorm, "nguoi dung", "tai khoan")) {
            targetRoute = "/admin/users";
            targetLabel = "Mở Quản Lý Người Dùng";
            summary = "👥 **Quản Lý Người Dùng (`/admin/users`):** Tìm kiếm, phân quyền (`Admin` / `Customer` / `Technician`) và khóa/mở khóa tài khoản.";
        } else if (qNorm.contains("banner")) {
            targetRoute = "/admin/banners";
            targetLabel = "Mở Quản Lý Banner";
            summary = "🖼️ **Quản Lý Banner (`/admin/banners`):** Thêm, sửa, xóa banner trang chủ.";
        } else if (qNorm.contains("tin tuc")) {
            targetRoute = "/admin/news";
            targetLabel = "Mở Quản Lý Tin Tức";
            summary = "📰 **Quản Lý Tin Tức (`/admin/news`):** Tạo và quản lý bài viết kiến thức cầu lông.";
        } else if (hasAny(qNorm, "danh gia", "review")) {
            targetRoute = "/admin/reviews";
            targetLabel = "Mở Quản Lý Đánh Giá";
            summary = "💬 **Quản Lý Đánh Giá (`/admin/reviews`):** Kiểm duyệt bình luận và đánh giá sao của khách hàng.";
        } else if (qNorm.contains("lien he")) {
            targetRoute = "/admin/contacts";
            targetLabel = "Mở Quản Lý Liên Hệ";
            summary = "✉️ **Quản Lý Liên Hệ (`/admin/contacts`):** Xem và xử lý tin nhắn gửi từ trang `/contact`.";
        } else if (hasAny(qNorm, "yeu thich", "wishlist")) {
            targetRoute = "/admin/wishlists";
            targetLabel = "Mở Thống Kê Yêu Thích";
            summary = "❤️ **Thống Kê Yêu Thích (`/admin/wishlists`):** Theo dõi sản phẩm được khách hàng lưu yêu thích nhiều nhất.";
        } else {
            summary = helpRegistry.getGuide("ADMIN_OVERVIEW");
        }

        AICopilotResponse resp = new AICopilotResponse(summary);
        resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
        resp.setActionUrl(contextPath + targetRoute);
        resp.setActionLabel(targetLabel);
        return resp;
    }

    private AICopilotResponse handleWorkflowAndAccountGuides(String qNorm, NguoiDung user, String contextPath) {
        if (hasAny(qNorm, "cach dat hang", "huong dan dat hang", "lam sao de mua", "chi toi cach mua", "chi toi cach dat", "huong dan mua")) {
            AICopilotResponse resp = new AICopilotResponse(helpRegistry.getGuide("ORDER"));
            resp.setActionType(ActionRegistry.ACTION_GUIDE_WORKFLOW);
            resp.setActionUrl(contextPath + "/products");
            resp.setActionLabel("Đến Trang Chọn Sản Phẩm");
            resp.setSuggestions(Arrays.asList("Mở giỏ hàng", "Tư vấn vợt thiên công", "Tư vấn vợt thiên thủ"));
            return resp;
        }

        if (hasAny(qNorm, "huy don", "mua lai", "reorder", "danh gia san pham", "review san pham")) {
            AICopilotResponse resp = new AICopilotResponse(helpRegistry.getGuide("ORDER_LIFECYCLE"));
            resp.setActionType(ActionRegistry.ACTION_GUIDE_WORKFLOW);
            resp.setActionUrl(contextPath + (user != null ? "/order-history" : "/login"));
            resp.setActionLabel(user != null ? "Mở Lịch Sử Đơn Hàng" : "Đăng Nhập Để Quản Lý Đơn");
            resp.setSuggestions(Arrays.asList("Lịch sử đơn hàng của tôi", "Tra cứu hóa đơn & MST"));
            return resp;
        }

        if (hasAny(qNorm, "huong dan hoa don", "cach lay hoa don", "xuat word", "xuat pdf")) {
            AICopilotResponse resp = new AICopilotResponse(helpRegistry.getGuide("INVOICE"));
            resp.setActionType(ActionRegistry.ACTION_GUIDE_WORKFLOW);
            resp.setActionUrl(contextPath + "/invoice/lookup");
            resp.setActionLabel("Đến Cổng Tra Cứu Hóa Đơn & MST");
            resp.setSuggestions(Arrays.asList("Chỉ tôi cách đặt hàng", "Lịch sử đơn hàng của tôi"));
            return resp;
        }

        if (hasAny(qNorm, "doi mat khau", "thay mat khau")) {
            AICopilotResponse resp = new AICopilotResponse(helpRegistry.getGuide("PROFILE"));
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + (user != null ? "/change-password" : "/login"));
            resp.setActionLabel(user != null ? "Đến Trang Đổi Mật Khẩu" : "Đăng Nhập Để Đổi Mật Khẩu");
            return resp;
        }

        if (hasAny(qNorm, "ho so", "thong tin ca nhan", "doi avatar", "anh dai dien", "cccd")) {
            AICopilotResponse resp = new AICopilotResponse(helpRegistry.getGuide("PROFILE"));
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + (user != null ? "/profile" : "/login"));
            resp.setActionLabel(user != null ? "Mở Hồ Sơ Cá Nhân" : "Đăng Nhập Tài Khoản");
            return resp;
        }

        if (hasAny(qNorm, "dang nhap", "login", "vao tai khoan", "chi cho toi dang nhap", "chi toi dang nhap", "cach dang nhap")) {
            AICopilotResponse resp = new AICopilotResponse();
            if (user != null) {
                resp.setReply("👋 Bạn hiện đã đăng nhập tài khoản **" + user.getHoTen() + "** (`" + user.getTenDangNhap() + "`) với vai trò **" + user.getVaiTro() + "**.\n\n" +
                        "Bạn có thể cập nhật thông tin cá nhân tại `/profile`, đổi mật khẩu tại `/change-password` hoặc xem đơn hàng tại `/order-history`.");
                resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
                resp.setActionUrl(contextPath + "/profile");
                resp.setActionLabel("Xem Thông Tin Cá Nhân");
                resp.setSuggestions(Arrays.asList("Lịch sử đơn hàng của tôi", "Hạng VIP và điểm thưởng", "Mở giỏ hàng"));
            } else {
                resp.setReply(helpRegistry.getGuide("LOGIN"));
                resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
                resp.setActionUrl(contextPath + "/login");
                resp.setActionLabel("Đến Trang Đăng Nhập");
                resp.setSuggestions(Arrays.asList("Chỉ tôi cách đăng ký", "Quên mật khẩu thì làm sao?", "Chỉ tôi cách đặt hàng"));
            }
            return resp;
        }

        if (hasAny(qNorm, "dang ky", "register", "tao tai khoan", "lap tai khoan")) {
            AICopilotResponse resp = new AICopilotResponse(helpRegistry.getGuide("REGISTER"));
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/register");
            resp.setActionLabel("Đến Trang Đăng Ký");
            resp.setSuggestions(Arrays.asList("Chỉ tôi cách đăng nhập", "Chỉ tôi cách đặt hàng"));
            return resp;
        }

        if (hasAny(qNorm, "quen mat khau", "khoi phuc mat khau", "reset password", "lay lai mat khau")) {
            AICopilotResponse resp = new AICopilotResponse(
                    "🔑 **Khôi Phục Mật Khẩu Đăng Nhập**:\n\n" +
                    "1. Truy cập cổng **Quên mật khẩu** (`/forgot-password`).\n" +
                    "2. Nhập chính xác địa chỉ Email đã đăng ký tài khoản.\n" +
                    "3. Hệ thống gửi mã xác thực qua email để bạn đặt lại mật khẩu mới tại `/reset-password`.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/forgot-password");
            resp.setActionLabel("Đến Trang Quên Mật Khẩu");
            resp.setSuggestions(Arrays.asList("Chỉ tôi cách đăng nhập", "Chỉ tôi cách đăng ký"));
            return resp;
        }

        if (hasAny(qNorm, "hang vip", "thanh vien vip", "diem thuong", "tich diem", "hub khach", "dashboard khach")) {
            return buildVipAndHubResponse(user, contextPath);
        }

        return null;
    }

    private AICopilotResponse buildVipAndHubResponse(NguoiDung user, String contextPath) {
        StringBuilder sb = new StringBuilder(helpRegistry.getGuide("VIP"));
        if (user != null) {
            BigDecimal spent = BigDecimal.ZERO;
            try {
                spent = orderDAO.getTotalCompletedSpending(user.getMaNguoiDung());
            } catch (Exception ignored) {
            }
            int pts = user.getDiemThuong();
            String currentTier = "Thành Viên Tiêu Chuẩn";
            if (spent.compareTo(new BigDecimal("20000000")) >= 0 || pts >= 500) {
                currentTier = "VIP Kim Cương (Diamond - Ưu đãi 10%)";
            } else if (spent.compareTo(new BigDecimal("10000000")) >= 0 || pts >= 200) {
                currentTier = "VIP Vàng (Gold - Ưu đãi 7%)";
            } else if (spent.compareTo(new BigDecimal("3000000")) >= 0 || pts >= 50) {
                currentTier = "VIP Bạc (Silver - Ưu đãi 5%)";
            }
            sb.append("\n\n📌 **Hồ sơ của ").append(user.getHoTen()).append(":** ")
              .append("**").append(currentTier).append("** | Điểm thưởng: **").append(pts)
              .append(" điểm** | Chi tiêu hoàn thành: **").append(formatMoney(spent)).append("**.");
        }
        AICopilotResponse resp = new AICopilotResponse(sb.toString());
        resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
        resp.setActionUrl(contextPath + (user != null ? "/customer/dashboard" : "/login"));
        resp.setActionLabel(user != null ? "Mở Hub Khách Hàng" : "Đăng Nhập Xem Hạng VIP");
        resp.setSuggestions(Arrays.asList("Lịch sử đơn hàng của tôi", "Kiểm tra công nợ", "Xem mã giảm giá"));
        return resp;
    }

    private AICopilotResponse handleNavigationAndStoreInfo(String qNorm, NguoiDung user, String contextPath) {
        if (hasAny(qNorm, "mo gio hang", "xem gio hang", "vao gio") || qNorm.equals("gio hang")) {
            AICopilotResponse resp = new AICopilotResponse("🛒 Đang chuẩn bị mở **Giỏ Hàng** (`/cart`) để bạn kiểm tra sản phẩm, áp mã giảm giá và tiến hành thanh toán.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/cart");
            resp.setActionLabel("Vào Giỏ Hàng Ngay");
            return resp;
        }

        if (hasAny(qNorm, "mo wishlist", "san pham yeu thich", "xem yeu thich") || qNorm.equals("yeu thich")) {
            AICopilotResponse resp = new AICopilotResponse("❤️ Đang mở danh sách **Sản Phẩm Yêu Thích** (`/wishlist`) của bạn.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/wishlist");
            resp.setActionLabel("Mở Danh Sách Yêu Thích");
            return resp;
        }

        if (hasAny(qNorm, "lich su thanh toan", "giao dich thanh toan")) {
            AICopilotResponse resp = new AICopilotResponse("💰 Mở **Lịch Sử Thanh Toán** (`/payment-history`) để theo dõi giao dịch COD và chuyển khoản VietQR.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + (user != null ? "/payment-history" : "/login"));
            resp.setActionLabel(user != null ? "Xem Lịch Sử Thanh Toán" : "Đăng Nhập Để Xem");
            return resp;
        }

        if (hasAny(qNorm, "phuong thuc thanh toan", "cach thanh toan", "hinh thuc thanh toan", "momo", "zalopay", "vnpay", "tra gop")
                || (qNorm.contains("cod") && qNorm.contains("thanh toan"))
                || (qNorm.contains("vietqr") && !qNorm.contains("cong no"))) {
            AICopilotResponse resp = new AICopilotResponse(helpRegistry.getGuide("PAYMENT"));
            resp.setActionType(ActionRegistry.ACTION_GUIDE_WORKFLOW);
            resp.setActionUrl(contextPath + "/checkout");
            resp.setActionLabel("Đến Trang Thanh Toán");
            resp.setSuggestions(Arrays.asList("Kiểm tra công nợ của tôi", "Chỉ tôi cách đặt hàng", "Lịch sử thanh toán"));
            return resp;
        }

        if (hasAny(qNorm, "den thanh toan", "mo thanh toan", "trang thanh toan", "tien hanh thanh toan", "checkout")
                || qNorm.equals("thanh toan")) {
            AICopilotResponse resp = new AICopilotResponse("💳 Mở trang **Thanh Toán Đơn Hàng** (`/checkout`). Bạn vui lòng chọn địa chỉ 3 cấp Tỉnh/Huyện/Xã và phương thức **COD** hoặc **Chuyển khoản VietQR**.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/checkout");
            resp.setActionLabel("Đi Đến Thanh Toán");
            return resp;
        }

        if (hasAny(qNorm, "phi ship", "phi van chuyen", "freeship", "van chuyen", "giao hang", "kiem hang", "dong kiem")) {
            AICopilotResponse resp = new AICopilotResponse(helpRegistry.getGuide("SHIPPING"));
            resp.setActionType(ActionRegistry.ACTION_GUIDE_WORKFLOW);
            resp.setActionUrl(contextPath + "/checkout");
            resp.setActionLabel("Đến Trang Thanh Toán");
            resp.setSuggestions(Arrays.asList("Phương thức thanh toán", "Chính sách bảo hành", "Chỉ tôi cách đặt hàng"));
            return resp;
        }

        if (hasAny(qNorm, "trang chu", "ve trang chu") || qNorm.equals("home")) {
            AICopilotResponse resp = new AICopilotResponse("🏠 Mở **Trang Chủ SMASH Badminton** (`/home`) để xem ưu đãi mới nhất, sản phẩm nổi bật và điều hướng nhanh.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/home");
            resp.setActionLabel("Về Trang Chủ");
            return resp;
        }

        if (hasAny(qNorm, "mo san pham", "trang san pham", "danh sach san pham", "xem tat ca vot")) {
            AICopilotResponse resp = new AICopilotResponse("🏸 Mở **Danh Mục Vợt Cầu Lông Chính Hãng** (`/products`) với bộ lọc theo thương hiệu (`Yonex`, `Victor`, `Li-Ning`, `Mizuno`, `Apacs`), lối đánh và mức giá.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/products");
            resp.setActionLabel("Xem Tất Cả Sản Phẩm");
            return resp;
        }

        if (hasAny(qNorm, "dang xuat", "thoat tai khoan") || qNorm.equals("logout")) {
            AICopilotResponse resp = new AICopilotResponse("🚪 Để đăng xuất an toàn, bấm vào biểu tượng **Tài khoản → Đăng xuất** trên thanh điều hướng hoặc truy cập `/logout`.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/logout");
            resp.setActionLabel("Đăng Xuất Ngay");
            return resp;
        }

        if (hasAny(qNorm, "trung tam ho tro", "cau hoi thuong gap") || qNorm.equals("ho tro") || qNorm.equals("mo trung tam ho tro") || qNorm.equals("faq")) {
            AICopilotResponse resp = new AICopilotResponse("🛟 Mở **Trung Tâm Hỗ Trợ** (`/support`) để xem hướng dẫn đặt hàng, thanh toán, đổi trả và giải đáp thắc mắc thường gặp.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/support");
            resp.setActionLabel("Mở Trung Tâm Hỗ Trợ");
            return resp;
        }

        if (hasAny(qNorm, "toan bo he thong", "full he thong", "ban do website", "tat ca chuc nang", "website co chuc nang", "web co gi")) {
            AICopilotResponse resp = new AICopilotResponse(helpRegistry.getGuide("SYSTEM_MAP"));
            resp.setActionType(ActionRegistry.ACTION_GUIDE_WORKFLOW);
            resp.setActionUrl(contextPath + "/home");
            resp.setActionLabel("Khám Phá Trang Chủ");
            resp.setSuggestions(Arrays.asList("Chỉ tôi cách đặt hàng", "Bảng giá căng cước", "Chính sách bảo hành", "Xem mã giảm giá"));
            return resp;
        }

        if (hasAny(qNorm, "so sanh", "compare")) {
            AICopilotResponse resp = new AICopilotResponse("⚖️ Mở công cụ **So Sánh Vợt Cầu Lông** (`/compare`) để đối chiếu trực quan tối đa **4 mẫu vợt** theo trọng lượng, độ cứng, lối đánh và giá bán.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/compare");
            resp.setActionLabel("Mở Công Cụ So Sánh");
            return resp;
        }

        if (hasAny(qNorm, "lien he", "dia chi cua hang", "dia chi shop", "showroom", "ban do", "hotline", "gio mo cua", "mst cong ty", "mst shop")
                || (qNorm.contains("cong ty") && !qNorm.contains("hoa don"))) {
            AICopilotResponse resp = new AICopilotResponse(
                    "📍 **Trụ Sở & Showroom Chính Thức SMASH Badminton**:\n\n" +
                    "• **Đơn vị:** " + COMPANY_NAME + "\n" +
                    "• **Mã số thuế:** " + COMPANY_TAX_CODE + "\n" +
                    "• **Địa chỉ:** " + SHOWROOM_ADDRESS + "\n" +
                    "• **Hotline:** " + SHOWROOM_HOTLINE + " (Mở cửa **8:00 - 22:00** từ Thứ 2 - Chủ Nhật)\n" +
                    "• **Email:** " + SHOWROOM_EMAIL);
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/contact");
            resp.setActionLabel("Xem Bản Đồ & Liên Hệ");
            resp.setSuggestions(Arrays.asList("Chính sách bảo hành", "Bảng giá căng cước", "Chỉ tôi cách đặt hàng"));
            return resp;
        }

        if (hasAny(qNorm, "hoa don", "mst", "ma so thue", "thue", "vat")) {
            AICopilotResponse resp = new AICopilotResponse(
                    "🧾 **Hệ Thống Tra Cứu Hóa Đơn & Mã Số Thuế (MST)**:\n\n" +
                    "• Tra cứu trực tiếp theo **Mã Đơn Hàng** hoặc **Mã Số Thuế** tại `/invoice/lookup`.\n" +
                    "• Hỗ trợ xuất bản in **PDF A4** (`/order/invoice`) và tải file **Microsoft Word (.doc)** (`/order/invoice/docx`).\n" +
                    "• Đơn vị phát hành: " + COMPANY_NAME + " (MST: " + COMPANY_TAX_CODE + ").");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/invoice/lookup");
            resp.setActionLabel("Đến Cổng Tra Cứu Hóa Đơn & MST");
            resp.setSuggestions(Arrays.asList("Chỉ tôi cách đặt hàng", "Lịch sử đơn hàng của tôi"));
            return resp;
        }

        if (hasAny(qNorm, "yeu cau bao hanh", "gui bao hanh", "tao phieu bao hanh", "doi tra vot loi")) {
            AICopilotResponse resp = new AICopilotResponse(helpRegistry.getGuide("WARRANTY_CLAIM"));
            resp.setActionType(ActionRegistry.ACTION_GUIDE_WORKFLOW);
            resp.setActionUrl(contextPath + "/warranty/claim");
            resp.setActionLabel("Gửi Yêu Cầu Bảo Hành");
            resp.setSuggestions(Arrays.asList("Tra cứu bảo hành", "Chính sách bảo hành"));
            return resp;
        }

        if (hasAny(qNorm, "tra cuu bao hanh", "kiem tra bao hanh", "laser")) {
            AICopilotResponse resp = new AICopilotResponse(
                    "🛡️ **Cổng Tra Cứu Bảo Hành Laser FRS** (`/warranty/lookup`):\n\n" +
                    "• Nhập **Số Serial Laser**, **Mã Phiếu Bảo Hành (`BH...`)** hoặc **Mã Đơn Hàng (`DH...`)** để kiểm tra hiệu lực.\n" +
                    "• Thời hạn chính hãng: **Yonex, Li-Ning, Mizuno = 90 ngày (3 tháng)** | **Victor, Apacs = 60 ngày (2 tháng)** | **Căng cước = 3 ngày (72 giờ)**.\n" +
                    "• Nếu vợt gặp sự cố, bạn có thể gửi yêu cầu tại `/warranty/claim`.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/warranty/lookup");
            resp.setActionLabel("Mở Cổng Tra Cứu Bảo Hành");
            resp.setSuggestions(Arrays.asList("Yêu cầu bảo hành làm sao?", "Chính sách bảo hành"));
            return resp;
        }

        if (hasAny(qNorm, "doi giao dien", "chuyen giao dien", "giao dien v1", "giao dien v2", "dark mode")) {
            boolean wantV2 = hasAny(qNorm, "v2", "dark", "cyber", "nen toi", "giao dien toi", "che do toi");
            boolean wantV1 = !wantV2 && hasAny(qNorm, "v1", "light", "giao dien sang", "nen sang", "nen trang", "che do sang");
            String targetVer = wantV1 ? "1" : "2";
            AICopilotResponse resp = new AICopilotResponse(
                    "🎨 **Chuyển Đổi Giao Diện Hệ Thống (V1 Light ↔ V2 Cyber Dark)**:\n\n" +
                    "• **V1 (Light Luxury):** Nền trắng thanh lịch (`/switch-version?v=1`).\n" +
                    "• **V2 (Cyber Emerald 2026):** Nền tối hiện đại (`/switch-version?v=2`).\n" +
                    "Bấm nút bên dưới để chuyển ngay sang giao diện **V" + targetVer + "**.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/switch-version?v=" + targetVer);
            resp.setActionLabel("Chuyển Sang Giao Diện V" + targetVer);
            return resp;
        }

        if (hasAny(qNorm, "tin tuc", "bai viet", "kien thuc cau long")) {
            return buildNewsResponse(contextPath);
        }

        if (qNorm.contains("thong bao")) {
            AICopilotResponse resp = new AICopilotResponse("🔔 Mở mục **Thông Báo Hệ Thống** (`/notifications`) để xem cập nhật đơn hàng, bảo hành và ưu đãi mới.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + (user != null ? "/notifications" : "/login"));
            resp.setActionLabel(user != null ? "Xem Thông Báo" : "Đăng Nhập Để Xem");
            return resp;
        }

        if (hasAny(qNorm, "chinh sach bao mat", "bao mat thong tin") || qNorm.equals("bao mat")) {
            AICopilotResponse resp = new AICopilotResponse("🔒 **Chính Sách Bảo Mật Thông Tin** (`/privacy`): SMASH Badminton bảo mật tuyệt đối thông tin cá nhân, địa chỉ và đơn hàng của khách hàng.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/privacy");
            resp.setActionLabel("Xem Chính Sách Bảo Mật");
            return resp;
        }

        if (qNorm.contains("dieu khoan")) {
            AICopilotResponse resp = new AICopilotResponse("📄 **Điều Khoản Sử Dụng Dịch Vụ** (`/terms`): Xem quy định mua hàng, thanh toán và bảo hành chính thức của hệ thống.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/terms");
            resp.setActionLabel("Xem Điều Khoản Sử Dụng");
            return resp;
        }

        if (hasAny(qNorm, "gioi thieu", "ve chung toi")) {
            AICopilotResponse resp = new AICopilotResponse("🏢 **" + COMPANY_NAME + "** (MST: " + COMPANY_TAX_CODE + ") — Hệ thống phân phối vợt cầu lông chính hãng Yonex, Victor, Li-Ning, Mizuno, Apacs và dịch vụ căng cước BWF tại `/about`.");
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/about");
            resp.setActionLabel("Xem Trang Giới Thiệu");
            return resp;
        }

        if (hasAny(qNorm, "bao hanh", "doi tra", "chinh sach")) {
            AICopilotResponse resp = new AICopilotResponse(helpRegistry.getGuide("WARRANTY"));
            resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
            resp.setActionUrl(contextPath + "/warranty");
            resp.setActionLabel("Xem Chi Tiết Chính Sách Bảo Hành");
            resp.setSuggestions(Arrays.asList("Tra cứu bảo hành", "Yêu cầu bảo hành làm sao?", "Bảng giá căng cước"));
            return resp;
        }

        return null;
    }

    private AICopilotResponse buildNewsResponse(String contextPath) {
        List<TinTuc> articles = new ArrayList<>();
        try {
            List<TinTuc> fetched = newsDAO.getAllTinTuc();
            if (fetched != null) {
                for (TinTuc t : fetched) {
                    if (t != null && t.isTrangThai()) {
                        articles.add(t);
                    }
                }
            }
        } catch (Exception ignored) {
        }

        StringBuilder sb = new StringBuilder();
        sb.append("📰 **Tin Tức & Kiến Thức Cầu Lông (`/news`)**:\n\n");
        if (articles.isEmpty()) {
            sb.append("Mở chuyên mục Tin tức tại `/news` để đọc các bài viết kỹ thuật chọn vợt, căng cước và giải đấu mới nhất.");
        } else {
            int limit = Math.min(articles.size(), 3);
            sb.append("Các bài viết mới nhất trên hệ thống:\n\n");
            for (int i = 0; i < limit; i++) {
                TinTuc t = articles.get(i);
                sb.append(i + 1).append(". **").append(safeText(t.getTieuDe(), "Bài viết cầu lông")).append("**")
                  .append(" (").append(t.getLuotXem()).append(" lượt xem)\n");
            }
            sb.append("\n👉 Truy cập `/news` để đọc toàn bộ bài viết chi tiết.");
        }
        AICopilotResponse resp = new AICopilotResponse(sb.toString());
        resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
        resp.setActionUrl(contextPath + "/news");
        resp.setActionLabel("Xem Tin Tức & Kiến Thức");
        return resp;
    }

    private AICopilotResponse buildPromotionsResponse(String rawQuery, String contextPath) {
        List<MaGiamGia> discounts = new ArrayList<>();
        MaGiamGia flashSale = null;
        try {
            List<MaGiamGia> fetched = discountDAO.getAllDiscounts();
            if (fetched != null) {
                discounts = fetched;
            }
            flashSale = discountDAO.getActiveFlashSale();
        } catch (Exception ignored) {
        }

        StringBuilder sb = new StringBuilder();
        Matcher codeMatcher = PROMO_CODE_PATTERN.matcher(rawQuery);
        if (codeMatcher.find()) {
            String candidate = codeMatcher.group(1).trim().toUpperCase();
            if (!Arrays.asList("GIẢM", "GIAM", "MÃ", "MA", "CHO", "NÀO", "NAO").contains(candidate)) {
                try {
                    CouponService.ValidationResult vr = couponService.validateCoupon(candidate);
                    if (vr.isValid() && vr.getDiscount() != null) {
                        MaGiamGia matched = vr.getDiscount();
                        String valueLabel = matched.getLoaiGiamGia() == 1
                                ? matched.getGiaTriGiam().stripTrailingZeros().toPlainString() + "%"
                                : formatMoney(matched.getGiaTriGiam());
                        sb.append("✅ **Kiểm tra mã `").append(candidate).append("`:** Hợp lệ trong SQL (`MA_GIAM_GIA`) — Giảm **")
                          .append(valueLabel).append("**, còn **").append(matched.getSoLuongDung()).append("** lượt dùng");
                        if (matched.getDonToiThieu() != null && matched.getDonToiThieu().doubleValue() > 0) {
                            sb.append(" (Đơn tối thiểu ").append(formatMoney(matched.getDonToiThieu())).append(")");
                        }
                        sb.append(".\n\n");
                    } else {
                        sb.append("⚠️ **Kiểm tra mã `").append(candidate).append("`:** ")
                          .append(vr.getMessage()).append(" (Chỉ kích hoạt mã tồn tại trong bảng SQL `MA_GIAM_GIA`).\n\n");
                    }
                } catch (Exception ignored) {
                }
            }
        }

        sb.append("🎁 **Ưu Đãi & Mã Giảm Giá Có Thật Trong Hệ Thống (SQL `MA_GIAM_GIA`)**:\n\n");
        String flashCodeUpper = null;
        if (flashSale != null && flashSale.getMaCode() != null && flashSale.isActive()) {
            flashCodeUpper = flashSale.getMaCode().trim().toUpperCase();
            String flashValue = flashSale.getLoaiGiamGia() == 1
                    ? flashSale.getGiaTriGiam().stripTrailingZeros().toPlainString() + "%"
                    : formatMoney(flashSale.getGiaTriGiam());
            sb.append("⚡ **Flash Sale đang diễn ra:** Mã `").append(flashSale.getMaCode()).append("` — Giảm **")
              .append(flashValue).append("**");
            if (flashSale.getSoLuongDung() > 0) {
                sb.append(" (Còn ").append(flashSale.getSoLuongDung()).append(" lượt)");
            }
            sb.append("\n\n");
        }

        int dbCount = 0;
        for (MaGiamGia mg : discounts) {
            if (mg != null && mg.isActive() && mg.getMaCode() != null) {
                if (flashCodeUpper != null && flashCodeUpper.equalsIgnoreCase(mg.getMaCode().trim())) {
                    continue;
                }
                String discountText = mg.getLoaiGiamGia() == 1
                        ? mg.getGiaTriGiam().stripTrailingZeros().toPlainString() + "%"
                        : formatMoney(mg.getGiaTriGiam());
                sb.append("• **`").append(mg.getMaCode()).append("`**: Giảm **").append(discountText).append("**");
                if (mg.getDonToiThieu() != null && mg.getDonToiThieu().doubleValue() > 0) {
                    sb.append(" (Đơn từ ").append(formatMoney(mg.getDonToiThieu())).append(")");
                }
                sb.append(" — Còn ").append(mg.getSoLuongDung()).append(" lượt\n");
                dbCount++;
                if (dbCount >= 10) {
                    break;
                }
            }
        }

        boolean hasActiveSqlVoucher = flashCodeUpper != null || dbCount > 0;
        if (hasActiveSqlVoucher) {
            sb.append("\n👉 Nhập mã có thật ở trên tại ô **Voucher** trong trang **Giỏ Hàng (`/cart`)** hoặc **Thanh Toán (`/checkout`)**.");
        } else {
            sb.append("Hiện tại chưa có mã giảm giá nào đang hoạt động trong cơ sở dữ liệu (`MA_GIAM_GIA`).\n\n")
              .append("ℹ️ Hệ thống chỉ kích hoạt voucher có thật trong file `.sql` / bảng `MA_GIAM_GIA` (hoặc do Admin tạo tại `/admin/discounts`), tuyệt đối không dùng mã mặc định cứng.");
        }

        AICopilotResponse resp = new AICopilotResponse(sb.toString());
        resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
        resp.setActionUrl(contextPath + "/cart");
        resp.setActionLabel("Mở Giỏ Hàng Để Nhập Mã");
        resp.setSuggestions(Arrays.asList("Tìm vợt bán chạy", "Chỉ tôi cách đặt hàng"));
        return resp;
    }

    private AICopilotResponse buildCatalogOverviewResponse(String contextPath) {
        int total = 0;
        Map<String, Integer> brandCounts = new LinkedHashMap<>();
        Map<String, Integer> styleCounts = new LinkedHashMap<>();
        try {
            total = productDAO.countProductsWithFilter(0, null, 0, 0, null);
            for (String brand : STORE_BRANDS) {
                brandCounts.put(brand, productDAO.countProductsWithFilter(0, brand, 0, 0, null));
            }
            for (String style : Arrays.asList("Thiên công", "Thiên thủ", "Cân bằng")) {
                styleCounts.put(style, productDAO.countProductsWithFilter(0, null, 0, 0, style));
            }
        } catch (Exception ignored) {
        }

        StringBuilder sb = new StringBuilder();
        sb.append("🏸 **Danh Mục Vợt Cầu Lông Chính Hãng SMASH Badminton**:\n\n");
        if (total > 0) {
            sb.append("• **Tổng số mẫu vợt đang kinh doanh:** **").append(total).append(" mẫu**\n");
            sb.append("• **5 Thương hiệu chính hãng:** ");
            List<String> brandParts = new ArrayList<>();
            for (Map.Entry<String, Integer> e : brandCounts.entrySet()) {
                brandParts.add(e.getKey() + " (" + e.getValue() + ")");
            }
            sb.append(String.join(", ", brandParts)).append("\n");
            sb.append("• **Phân loại lối đánh:** Thiên công (").append(styleCounts.getOrDefault("Thiên công", 0))
              .append("), Thiên thủ (").append(styleCounts.getOrDefault("Thiên thủ", 0))
              .append("), Cân bằng (").append(styleCounts.getOrDefault("Cân bằng", 0)).append(")\n");
        } else {
            sb.append("• **5 Thương hiệu chính hãng:** Yonex, Victor, Li-Ning, Mizuno, Apacs.\n");
            sb.append("• **3 Lối đánh:** Thiên công, Thiên thủ, Cân bằng.\n");
        }
        sb.append("\n👉 Hãy nhắn tên hãng, lối đánh hoặc tầm giá (VD: *\"Tìm vợt Yonex dưới 3 triệu\"*) để tôi lọc mẫu phù hợp nhất!");

        AICopilotResponse resp = new AICopilotResponse(sb.toString());
        resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
        resp.setActionUrl(contextPath + "/products");
        resp.setActionLabel("Xem Toàn Bộ Danh Mục Vợt");
        resp.setSuggestions(Arrays.asList("Tìm vợt thiên công", "Tìm vợt thiên thủ", "Tìm vợt cân bằng"));
        return resp;
    }

    private AICopilotResponse handleStringingConsultation(String qNorm, String contextPath) {
        boolean isPricingOrTypes = hasAny(qNorm,
                "bang gia cang", "gia cang", "cong cang", "loai cuoc", "day cuoc",
                "bg65", "bg80", "nanogy", "aerosonic", "exbolt", "lbs");
        boolean isTensionOrBooking = hasAny(qNorm, "cang", "kg", "dan vot", "cuoc");
        if (!isPricingOrTypes && !isTensionOrBooking) {
            return null;
        }

        AICopilotResponse resp = new AICopilotResponse();
        if (hasAny(qNorm, "dat lich cang", "cach cang", "quy trinh cang", "thay gen")) {
            resp.setReply(helpRegistry.getGuide("STRINGING"));
        } else if (isPricingOrTypes && !qNorm.contains("nen cang")) {
            resp.setReply("⚡ **Bảng Giá & Tùy Chọn Căng Cước Chuẩn BWF Tại SMASH Badminton**:\n\n" +
                    "• **Dải mức căng hỗ trợ:** **8.0kg - 14.0kg** (Mặc định chuẩn phong trào 10.5kg)\n" +
                    "• **Công căng thợ:** **30.000 đồng/vợt** *(Thay gen lỗ nứt/méo miễn phí trước khi lên máy)*\n" +
                    "• **Giá dây cước tham khảo:**\n" +
                    "  - Yonex BG65: **120.000 đồng** | BG65 Titanium: **130.000 đồng**\n" +
                    "  - Victor VBS 66 / Victor: **140.000 đồng** | Li-Ning No.1: **150.000 đồng**\n" +
                    "  - Yonex Nanogy 95: **160.000 đồng** | BG80 / BG66: **170.000 đồng**\n" +
                    "  - Yonex BG80 Power: **180.000 đồng** | Exbolt: **190.000 đồng** | Aerosonic: **200.000 đồng**\n" +
                    "• **Bảo hành lực căng:** **3 ngày (72 giờ)** — đan lại miễn phí nếu lỗi nút/tụt cân bất thường.\n\n" +
                    "*(Ví dụ gói phổ biến Yonex BG65 + công thợ = **150.000 đồng/lần**)*");
        } else {
            resp.setReply(helpRegistry.getGuide("TENSION"));
        }
        resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
        resp.setActionUrl(contextPath + "/stringing/booking");
        resp.setActionLabel("Đặt Lịch Căng Cước Ngay");
        resp.setSuggestions(Arrays.asList("Bảng giá dây cước", "Tư vấn vợt thiên công", "Chính sách bảo hành"));
        return resp;
    }

    private AICopilotResponse handleProductConsultationAndSearch(String qNorm, String contextPath, ConversationContext context) {
        String specificModelTerm = extractSpecificModelKeyword(qNorm);
        if (specificModelTerm != null) {
            AICopilotResponse exactModelResp = runKeywordSearch(specificModelTerm, contextPath, context);
            if (exactModelResp != null) {
                return exactModelResp;
            }
        }

        String brand = detectBrand(qNorm);
        String loaiVot = detectPlayStyle(qNorm);
        Double maxPrice = extractMaxPrice(qNorm);
        Double minPrice = extractMinPrice(qNorm);
        String sort = detectSortOption(qNorm);

        if (brand == null && loaiVot == null && maxPrice == null && minPrice == null && sort == null) {
            String cleanSearchTerm = extractSearchKeyword(qNorm);
            if (cleanSearchTerm != null && !cleanSearchTerm.isEmpty()) {
                return runKeywordSearch(cleanSearchTerm, contextPath, context);
            }
            return null;
        }

        double minVal = minPrice != null ? minPrice : 0;
        double maxVal = maxPrice != null ? maxPrice : 0;
        List<SanPham> matches = new ArrayList<>();
        int totalFound = 0;
        try {
            matches = productDAO.getProductsWithFilter(0, brand, minVal, maxVal, loaiVot, sort != null ? sort : "", 1, 5);
            totalFound = productDAO.countProductsWithFilter(0, brand, minVal, maxVal, loaiVot);
        } catch (Exception ignored) {
        }

        if (matches != null && !matches.isEmpty()) {
            context.setLastSearchResults(matches);
        }

        StringBuilder reply = new StringBuilder();
        if ("Thiên công".equals(loaiVot)) {
            reply.append("🔥 **Tư Vấn Vợt Thiên Công (Power Smash)**");
        } else if ("Thiên thủ".equals(loaiVot)) {
            reply.append("⚡ **Tư Vấn Vợt Thiên Thủ & Phản Tạt**");
        } else if ("Cân bằng".equals(loaiVot)) {
            reply.append("🎯 **Tư Vấn Vợt Cân Bằng (Công Thủ Toàn Diện)**");
        } else {
            reply.append("🏸 **Gợi Ý Vợt Chính Hãng Từ Kho SMASH Badminton**");
        }

        if (brand != null) reply.append(" — Hãng **").append(brand).append("**");
        if (maxPrice != null) reply.append(" (Dưới ").append(formatMoney(BigDecimal.valueOf(maxPrice))).append(")");
        reply.append(":\n\n");

        if (matches != null && !matches.isEmpty()) {
            reply.append("Tìm thấy **").append(totalFound > 0 ? totalFound : matches.size()).append("** mẫu vợt thật trong kho:\n\n");
            int limit = Math.min(matches.size(), 4);
            for (int i = 0; i < limit; i++) {
                SanPham sp = matches.get(i);
                reply.append(i + 1).append(". **").append(sp.getTenSanPham()).append("**\n")
                     .append("   • ").append(formatCompactProductLine(sp)).append("\n");
            }
            reply.append("\n👉 Nhắn **\"Cho tôi xem cây thứ 1\"** (hoặc 2, 3...) để mở chi tiết vợt ngay!");
        } else {
            reply.append("Hiện chưa có mẫu vợt nào khớp bộ lọc chính xác trong kho (hoặc database chưa kết nối). ")
                 .append("Bạn có thể mở `/products` để điều chỉnh khoảng giá và thương hiệu.");
        }

        AICopilotResponse resp = new AICopilotResponse(reply.toString());
        resp.setActionType(ActionRegistry.ACTION_NAVIGATE);
        resp.setActionUrl(buildProductFilterUrl(contextPath, brand, loaiVot, minVal, maxVal, sort));
        resp.setActionLabel("Xem Danh Sách Vợt Phù Hợp");
        resp.setSuggestions(matches != null && !matches.isEmpty()
                ? Arrays.asList("Cho tôi xem cây thứ 1", "Cho tôi xem cây thứ 2", "Bảng giá căng cước")
                : Arrays.asList("Tìm vợt Yonex", "Tìm vợt Victor", "Tìm vợt Li-Ning"));
        return resp;
    }

    private AICopilotResponse runKeywordSearch(String cleanSearchTerm, String contextPath, ConversationContext context) {
        List<SanPham> found = new ArrayList<>();
        try {
            List<SanPham> res = productDAO.searchProducts(cleanSearchTerm);
            if (res != null) {
                found = res;
            }
        } catch (Exception ignored) {
        }
        if (found.isEmpty()) {
            return null;
        }
        context.setLastSearchResults(found);
        StringBuilder sb = new StringBuilder();
        sb.append("🏸 Tôi tìm thấy **").append(found.size()).append("** mẫu vợt khớp từ khóa **\"")
          .append(cleanSearchTerm).append("\"**:\n\n");
        int limit = Math.min(found.size(), 4);
        for (int i = 0; i < limit; i++) {
            SanPham sp = found.get(i);
            sb.append(i + 1).append(". **").append(sp.getTenSanPham()).append("**\n")
              .append("   • ").append(formatCompactProductLine(sp)).append("\n");
        }
        sb.append("\n👉 Nhắn **\"Cho tôi xem cây thứ 1\"** hoặc bấm nút bên dưới để xem tất cả kết quả!");

        AICopilotResponse resp = new AICopilotResponse(sb.toString());
        resp.setActionType(ActionRegistry.ACTION_SEARCH_PRODUCTS);
        resp.setActionUrl(contextPath + "/search?q=" + URLEncoder.encode(cleanSearchTerm, StandardCharsets.UTF_8));
        resp.setActionLabel("Xem Kết Quả Tìm Kiếm Trên Web");
        resp.setSuggestions(Arrays.asList("Cho tôi xem cây thứ 1", "Cho tôi xem cây thứ 2", "Chỉ tôi cách đặt hàng"));
        return resp;
    }

    private String resolveOmniscientAIAnswer(String rawQuery, String qNorm) {
        String geminiReply = callGeminiAPI(rawQuery);
        if (geminiReply != null && !geminiReply.trim().isEmpty()) {
            return geminiReply;
        }
        return generateExpertKnowledgeAnswer(rawQuery, qNorm);
    }

    private String callGeminiAPI(String prompt) {
        String apiKey = System.getenv("GEMINI_API_KEY");
        if (apiKey == null || apiKey.trim().isEmpty()) {
            apiKey = System.getProperty("GEMINI_API_KEY");
        }
        if (apiKey == null || apiKey.trim().isEmpty()) {
            return null;
        }

        int totalProducts = 0;
        StringBuilder activeVoucherSummary = new StringBuilder();
        try {
            totalProducts = productDAO.countProductsWithFilter(0, null, 0, 0, null);
        } catch (Exception ignored) {
        }
        try {
            List<MaGiamGia> liveDiscounts = discountDAO.getAllDiscounts();
            if (liveDiscounts != null) {
                for (MaGiamGia mg : liveDiscounts) {
                    if (mg != null && mg.isActive() && mg.getMaCode() != null) {
                        if (activeVoucherSummary.length() > 0) {
                            activeVoucherSummary.append(", ");
                        }
                        String val = mg.getLoaiGiamGia() == 1
                                ? mg.getGiaTriGiam().stripTrailingZeros().toPlainString() + "%"
                                : formatMoney(mg.getGiaTriGiam());
                        activeVoucherSummary.append(mg.getMaCode()).append(" (").append(val).append(")");
                    }
                }
            }
        } catch (Exception ignored) {
        }
        String voucherPromptText = activeVoucherSummary.length() > 0
                ? "Voucher CÓ THẬT đang hoạt động từ bảng SQL MA_GIAM_GIA: " + activeVoucherSummary
                  + ". CHỈ được nhắc ĐÚNG các mã này, TUYỆT ĐỐI KHÔNG thêm bất kỳ mã nào khác."
                : "KHÔNG có mã voucher nào trong bảng SQL MA_GIAM_GIA — TUYỆT ĐỐI KHÔNG tự bịa, không gợi ý, không nhắc bất kỳ mã giảm giá nào. Hãy thông báo rõ 'Hiện chưa có mã ưu đãi đang hoạt động'.";

        try {
            String endpoint = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key=" + apiKey.trim();
            String systemInstruction =
                    "Bạn là Smash AI Copilot của website SMASH Badminton. PHẢI TUÂN THỦ 100% SỰ THẬT HỆ THỐNG SAU, TUYỆT ĐỐI KHÔNG BỊA THÊM:\n" +
                    "- Sản phẩm bán: CHỈ bán vợt cầu lông chính hãng" + (totalProducts > 0 ? " (" + totalProducts + " mẫu)" : "") + " thuộc 5 hãng (Yonex, Victor, Li-Ning, Mizuno, Apacs), 3 lối đánh (Thiên công, Thiên thủ, Cân bằng) tại /products và /search. KHÔNG bán giày, áo, balo, tất, quấn cán, ống cầu hay đặt sân.\n" +
                    "- Đặt hàng & Vận chuyển: Giỏ hàng /cart (" + voucherPromptText + "; mua lại /cart/reorder) -> Thanh toán /checkout (Miễn phí ship, 34 Tỉnh/TP & 3.321 Xã/Phường/Đặc khu chuẩn 01/07/2025, chỉ hỗ trợ COD đồng kiểm & Chuyển khoản VietQR qua /customer/debt, MST VAT; KHÔNG hỗ trợ MoMo/ZaloPay/trả góp).\n" +
                    "- Hủy đơn: Chỉ hủy online ở trạng thái 'Chờ xác nhận' trên /order/detail; hóa đơn PDF /order/invoice, Word /order/invoice/docx, tra cứu /invoice/lookup.\n" +
                    "- Dịch vụ: Căng cước 8.0kg - 14.0kg tại /stringing/booking (công thợ 30.000 đồng, thay gen miễn phí, dây 120.000 đồng BG65 đến 200.000 đồng Aerosonic, bảo hành lực căng 3 ngày).\n" +
                    "- Bảo hành: Yonex/Li-Ning/Mizuno 90 ngày, Victor/Apacs 60 ngày, đổi mới 7 ngày lỗi NSX; tra cứu /warranty/lookup, gửi yêu cầu /warranty/claim.\n" +
                    "- VIP Hub /customer/dashboard (Bạc >=3M hoặc >=50 đồng: 5%; Vàng >=10M hoặc >=200 đồng: 7%; Kim Cương >=20M hoặc >=500 đồng: 10%).\n" +
                    "- Showroom: " + SHOWROOM_ADDRESS + " | Hotline: " + SHOWROOM_HOTLINE + " | 8:00-22:00 T2-CN | So sánh tối đa 4 vợt tại /compare.\n" +
                    "Nếu người dùng hỏi tính năng/sản phẩm không có trong danh sách trên, nói rõ Website hiện tại chưa cung cấp.";

            String jsonPayload = "{\"contents\":[{\"parts\":[{\"text\":\""
                    + escapeJsonString(systemInstruction + "\n\nKhách hàng hỏi: " + prompt) + "\"}]}]}";

            java.net.http.HttpClient client = java.net.http.HttpClient.newBuilder()
                    .connectTimeout(java.time.Duration.ofSeconds(3))
                    .build();

            java.net.http.HttpRequest request = java.net.http.HttpRequest.newBuilder()
                    .uri(java.net.URI.create(endpoint))
                    .timeout(java.time.Duration.ofSeconds(6))
                    .header("Content-Type", "application/json; charset=UTF-8")
                    .POST(java.net.http.HttpRequest.BodyPublishers.ofString(jsonPayload, StandardCharsets.UTF_8))
                    .build();

            java.net.http.HttpResponse<String> response = client.send(request, java.net.http.HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            if (response.statusCode() == 200) {
                return extractTextFromGeminiBody(response.body());
            }
        } catch (Exception ignored) {
        }
        return null;
    }

    private String extractTextFromGeminiBody(String body) {
        if (body == null) return null;
        int textIdx = body.indexOf("\"text\":");
        if (textIdx == -1) return null;
        int startQuote = body.indexOf("\"", textIdx + 7);
        if (startQuote == -1) return null;

        StringBuilder result = new StringBuilder();
        boolean escaped = false;
        for (int i = startQuote + 1; i < body.length(); i++) {
            char c = body.charAt(i);
            if (escaped) {
                if (c == 'n') result.append('\n');
                else if (c == 't') result.append('\t');
                else if (c == '\"') result.append('\"');
                else if (c == '\\') result.append('\\');
                else result.append(c);
                escaped = false;
            } else if (c == '\\') {
                escaped = true;
            } else if (c == '\"') {
                break;
            } else {
                result.append(c);
            }
        }
        return result.length() > 0 ? result.toString() : null;
    }

    private String escapeJsonString(String input) {
        if (input == null) return "";
        return input.replace("\\", "\\\\")
                .replace("\"", "\\\"")
                .replace("\n", "\\n")
                .replace("\r", "\\r")
                .replace("\t", "\\t");
    }

    private String generateExpertKnowledgeAnswer(String rawQuery, String qNorm) {
        if (hasAny(qNorm, "dap cau", "smash", "nhay dap", "dap manh")) {
            return "🏸 **Kỹ Thuật Đập Cầu (Smash) Uy Lực & Chuẩn Xác:**\n\n" +
                   "1. **Tư thế chuẩn bị:** Đứng chân thuận phía sau, xoay vai 45 độ, dồn trọng tâm về chân sau.\n" +
                   "2. **Điểm tiếp xúc cầu:** Tiếp xúc ở vị trí cao nhất và chếch về phía trước thân người.\n" +
                   "3. **Chuỗi phát lực:** Lực truyền từ **chân -> hông -> vai -> cùi chỏ -> xoay cẳng tay & gập cổ tay (Pronation)**.\n\n" +
                   "👉 *Nhắn **\"Tư vấn vợt thiên công\"** để xem ngay các mẫu vợt nặng đầu đang có trong kho tại `/products`!*";
        }

        if (hasAny(qNorm, "bo nho", "chem cau", "gai luoi", "drop")) {
            return "🎯 **Kỹ Thuật Bỏ Nhỏ & Gài Lưới Chính Xác:**\n\n" +
                   "• **Động tác giả:** Chuẩn bị tư thế giống hệt phông/đập cầu để đánh lừa bước di chuyển đối phương.\n" +
                   "• **Tiết chế lực:** Khi vợt chạm cầu, hãm lực cổ tay và miết nhẹ mặt vợt (Slice) để cầu rơi sát mép lưới.\n\n" +
                   "👉 *Bạn có thể nhắn **\"Tìm vợt cân bằng\"** để xem các mẫu vợt kiểm soát cầu tốt tại `/products`.*";
        }

        if (hasAny(qNorm, "luat", "bwf", "giao cau", "tinh diem", "pham quy")) {
            return "📜 **Tóm Tắt Luật Thi Đấu Cầu Lông BWF:**\n\n" +
                   "• **Hệ thống tính điểm:** Đánh 3 hiệp thắng 2, mỗi hiệp 21 điểm (Rally point). Bên thắng pha cầu được quyền giao cầu.\n" +
                   "• **Hòa 20-20:** Thắng khi hơn cách biệt 2 điểm; chạm **29-29** thì bên đạt điểm 30 trước thắng.\n" +
                   "• **Chiều cao giao cầu:** Toàn bộ quả cầu tại điểm chạm vợt phải ở dưới **1.15 mét** tính từ mặt sân.\n" +
                   "• **Lỗi chạm lưới:** Vợt hoặc cơ thể chạm lưới khi cầu đang trong cuộc đều bị mất điểm.";
        }

        if (hasAny(qNorm, "lin dan", "lee chong wei", "axelsen", "momota", "tien minh", "thuy linh")) {
            return "⭐ **Gương Mặt Vận Động Viên Cầu Lông Tiêu Biểu:**\n\n" +
                   "• **Lin Dan:** 2 HCV Olympic đơn nam (2008, 2012) và 5 lần vô địch Thế giới.\n" +
                   "• **Lee Chong Wei:** Huyền thoại Malaysia với bộ pháp di chuyển tốc độ và cổ tay biến hóa.\n" +
                   "• **Viktor Axelsen:** Nhà vô địch Olympic 2020 & 2024 nổi bật với sải tay dài và góc smash dốc.\n" +
                   "• **Nguyễn Tiến Minh & Nguyễn Thùy Linh:** Những tay vợt hàng đầu của cầu lông Việt Nam trên BWF World Tour.";
        }

        if (hasAny(qNorm, "chan thuong", "lat so mi", "dau co tay", "khoi dong", "dinh duong")) {
            return "🛡️ **Phòng Ngừa Chấn Thương Khi Chơi Cầu Lông:**\n\n" +
                   "• **Khởi động 10-15 phút:** Làm nóng kỹ khớp cổ tay, khuỷu tay, vai, đầu gối và cổ chân trước khi vào sân.\n" +
                   "• **Chọn sức căng hợp lý:** Nếu mới chơi hoặc đau cổ tay, giữ mức căng nhẹ nhàng **9.0kg - 10.0kg** để giảm chấn (đặt lịch tại `/stringing/booking`).\n" +
                   "• **Bù nước & giãn cơ:** Bổ sung điện giải đều đặn và giãn cơ nhẹ sau buổi tập.";
        }

        if (hasAny(qNorm, "xin chao", "hello", "chao ban", "ban la ai") || qNorm.equals("hi")) {
            return "👋 **Xin chào bạn!** Tôi là **Smash AI Copilot** của hệ thống **SMASH Badminton**.\n\n" +
                   "Tôi có thể tìm kiếm & lọc vợt trực tiếp từ kho (**Yonex, Victor, Li-Ning, Mizuno, Apacs**), báo giá căng cước (**8.0kg - 14.0kg**), tra cứu bảo hành Laser (`/warranty/lookup`), hóa đơn VAT (`/invoice/lookup`) và đơn hàng của bạn!";
        }

        return "✨ **Smash AI Copilot xin hỗ trợ bạn:**\n\n" +
               "Với câu hỏi **\"" + rawQuery + "\"**, bạn có thể tra cứu nhanh mọi nghiệp vụ chuẩn của **SMASH Badminton**:\n" +
               "• Tìm & lọc vợt chính hãng tại `/products` hoặc `/search` (**Yonex, Victor, Li-Ning, Mizuno, Apacs**).\n" +
               "• Đặt lịch căng cước `/stringing/booking`, tra cứu bảo hành `/warranty/lookup`, hóa đơn VAT `/invoice/lookup`, công nợ `/customer/debt`.\n" +
               "👉 *Nhắn **\"Hướng dẫn toàn bộ hệ thống\"** để xem danh sách đầy đủ toàn bộ trang và chức năng!*";
    }

    private String detectBrand(String qNorm) {
        if (qNorm.contains("yonex")) return "Yonex";
        if (qNorm.contains("victor")) return "Victor";
        if (qNorm.contains("li-ning") || qNorm.contains("lining")) return "Li-Ning";
        if (qNorm.contains("mizuno")) return "Mizuno";
        if (qNorm.contains("apacs")) return "Apacs";
        return null;
    }

    private String detectPlayStyle(String qNorm) {
        if (hasAny(qNorm, "vot cong", "thien cong", "tan cong", "nang dau", "cau sau")
                || (hasAny(qNorm, "vot", "tu van", "chon", "tim") && qNorm.contains("smash"))) {
            return "Thiên công";
        }
        if (hasAny(qNorm, "vot thu", "thien thu", "phan tat", "nhe dau", "cau truoc", "chup luoi")) {
            return "Thiên thủ";
        }
        if (hasAny(qNorm, "toan dien", "can bang", "cong thu", "nguoi moi")) {
            return "Cân bằng";
        }
        return null;
    }

    private String detectSortOption(String qNorm) {
        if (hasAny(qNorm, "ban chay", "hot nhat", "pho bien", "noi bat")) {
            return "banchay";
        }
        if (hasAny(qNorm, "re nhat", "gia thap", "gia re")) {
            return "price_asc";
        }
        if (hasAny(qNorm, "cao cap", "dat nhat", "xin nhat")) {
            return "price_desc";
        }
        return null;
    }

    private Double extractMaxPrice(String qNorm) {
        Matcher m = PRICE_MAX_PATTERN.matcher(qNorm);
        return m.find() ? parsePriceUnit(m.group(1), m.group(2)) : null;
    }

    private Double extractMinPrice(String qNorm) {
        Matcher m = PRICE_MIN_PATTERN.matcher(qNorm);
        return m.find() ? parsePriceUnit(m.group(1), m.group(2)) : null;
    }

    private Double parsePriceUnit(String rawNum, String unit) {
        try {
            double val = Double.parseDouble(rawNum.replace(",", "."));
            String u = unit != null ? unit.toLowerCase() : "";
            if (u.equals("k") || u.equals("nghin")) {
                return val * 1_000d;
            }
            if (u.equals("trieu") || u.equals("tr") || u.equals("m") || val < 100) {
                return val * 1_000_000d;
            }
            return val;
        } catch (NumberFormatException e) {
            return null;
        }
    }

    private String extractWarrantyToken(String rawQuery, String qNorm) {
        Matcher standalone = STANDALONE_SERIAL_PATTERN.matcher(rawQuery);
        if (standalone.find()) {
            return standalone.group(1).trim();
        }
        if (hasAny(qNorm, "bao hanh", "serial", "phieu bao hanh")) {
            Matcher m = WARRANTY_TOKEN_PATTERN.matcher(qNorm);
            if (m.find()) {
                return m.group(1).trim().toUpperCase();
            }
        }
        return null;
    }

    private boolean isDebtQuery(String q, String qNorm) {
        return DEBT_EXACT_WORD_PATTERN.matcher(q).find()
                || hasAny(qNorm, "cong no", "du no", "thanh toan no", "chua thanh toan", "kiem tra no", "con no", "tra no");
    }

    private String buildProductFilterUrl(String contextPath, String brand, String loaiVot, double minVal, double maxVal, String sort) {
        List<String> params = new ArrayList<>();
        if (brand != null) params.add("brand=" + URLEncoder.encode(brand, StandardCharsets.UTF_8));
        if (loaiVot != null) params.add("loaiVot=" + URLEncoder.encode(loaiVot, StandardCharsets.UTF_8));
        if (minVal > 0 && maxVal > 0) {
            params.add("price=" + (long) minVal + "-" + (long) maxVal);
        } else if (minVal > 0) {
            params.add("price=" + (long) minVal + "%2B");
        } else if (maxVal > 0) {
            params.add("maxPrice=" + (long) maxVal);
        }
        if (sort != null && !sort.isEmpty()) params.add("sort=" + URLEncoder.encode(sort, StandardCharsets.UTF_8));
        return contextPath + "/products" + (params.isEmpty() ? "" : "?" + String.join("&", params));
    }

    private int parseOrdinal(String token) {
        if (token == null) return -1;
        switch (token.trim().toLowerCase()) {
            case "1": case "nhat": return 1;
            case "2": case "hai": return 2;
            case "3": case "ba": return 3;
            case "4": case "bon": return 4;
            case "5": case "nam": return 5;
            default:
                try {
                    return Integer.parseInt(token.trim());
                } catch (NumberFormatException e) {
                    return -1;
                }
        }
    }

    private Integer extractCurrentProductId(ConversationContext context) {
        if (context.getCurrentEntityId() != null && "PRODUCT".equalsIgnoreCase(context.getCurrentEntityType())) {
            return context.getCurrentEntityId();
        }
        if (context.getLastSelectedProduct() != null) {
            return context.getLastSelectedProduct().getMaSanPham();
        }
        String curr = context.getCurrentPage();
        if (curr != null && curr.contains("id=")) {
            Matcher m = Pattern.compile("id=([0-9]+)").matcher(curr);
            if (m.find()) {
                try {
                    return Integer.parseInt(m.group(1));
                } catch (NumberFormatException ignored) {
                }
            }
        }
        return null;
    }

    private String extractSpecificModelKeyword(String qNorm) {
        if (qNorm == null) return null;
        String[] models = {"astrox", "nanoflare", "arcsaber", "duora", "voltric", "ryuga", "auraspeed",
                "thruster", "drivex", "halbertec", "axforce", "windstorm", "aeronaut", "caliber", "fortius", "z ziggler"};
        for (String model : models) {
            if (qNorm.contains(model)) {
                String cleaned = qNorm.replaceFirst("^(?:tu van|tim kiem|tim|mua|xem|vot|cay)\\s+", "").trim();
                return cleaned.isEmpty() ? model : cleaned;
            }
        }
        return null;
    }

    private String extractSearchKeyword(String qNorm) {
        if (qNorm == null) return null;
        if (qNorm.startsWith("tim vot ") || qNorm.startsWith("tim kiem vot ")) {
            return qNorm.replaceFirst("^(?:tim vot|tim kiem vot)\\s+", "").trim();
        }
        if (qNorm.startsWith("tim ") || qNorm.startsWith("tim kiem ")) {
            return qNorm.replaceFirst("^(?:tim|tim kiem)\\s+", "").trim();
        }
        return extractSpecificModelKeyword(qNorm);
    }

    private AICopilotResponse finalizeResponse(AICopilotResponse resp, String qNorm, String contextPath) {
        if (resp == null) return null;
        if (resp.getReply() != null && (resp.getReply().contains("Website hiện tại chưa cung cấp")
                || resp.getReply().contains("chỉ dành cho tài khoản")
                || resp.getReply().contains("chỉ dành riêng cho tài khoản"))) {
            return resp;
        }
        if (resp.getActionUrl() != null && (resp.getActionUrl().contains("/admin/") || resp.getActionUrl().contains("/technician"))) {
            if (resp.getActionCards().isEmpty()) {
                String label = resp.getActionLabel() != null ? resp.getActionLabel() : "Mở trang quản lý";
                resp.addActionCard(new AICopilotActionCard(
                        label,
                        "Truy cập đúng phân hệ quản trị / kỹ thuật viên trên hệ thống",
                        resp.getActionUrl(),
                        "Mở ngay ➔",
                        "Phân quyền nội bộ",
                        "bi-shield-lock-fill"
                ));
            }
            return resp;
        }

        if (hasAny(qNorm, "cach dat hang", "huong dan dat hang", "lam sao de mua", "chi toi cach mua")) {
            if (resp.getSteps().isEmpty()) {
                resp.setSteps(Arrays.asList(
                        "Chọn mẫu vợt & thêm vào giỏ hàng tại trang Sản phẩm (/products).",
                        "Mở Giỏ hàng (/cart), nhập mã voucher (nếu có) và bấm Tiến hành thanh toán.",
                        "Chọn địa chỉ 3 cấp Tỉnh/Huyện/Xã, chọn COD hoặc VietQR và xác nhận đặt hàng."
                ));
            }
            if (resp.getActionCards().isEmpty()) {
                resp.addActionCard(new AICopilotActionCard(
                        "Danh Mục Vợt Chính Hãng",
                        "Vợt Yonex, Victor, Li-Ning, Mizuno, Apacs chuẩn chính hãng",
                        contextPath + "/products",
                        "Đi đến trang này ngay ➔",
                        "Gợi ý hàng đầu",
                        "bi-bag-check-fill"
                ));
            }
        } else if (hasAny(qNorm, "bao hanh", "doi tra", "laser", "serial")) {
            if (resp.getSteps().isEmpty()) {
                resp.setSteps(Arrays.asList(
                        "Tra cứu Số Serial Laser hoặc Mã Đơn tại cổng Bảo hành FRS (/warranty/lookup).",
                        "Kiểm tra hạn bảo hành (90 ngày Yonex/Li-Ning/Mizuno; 60 ngày Victor/Apacs).",
                        "Gửi yêu cầu bảo hành điện tử (/warranty/claim) khi phát sinh lỗi kỹ thuật."
                ));
            }
            if (resp.getActionCards().isEmpty()) {
                String warrantyUrl = resp.getActionUrl() != null ? resp.getActionUrl() : contextPath + "/warranty/lookup";
                resp.addActionCard(new AICopilotActionCard(
                        "Trung Tâm Bảo Hành Laser FRS",
                        "Tra cứu serial, kiểm tra thời hạn và gửi yêu cầu bảo hành điện tử",
                        warrantyUrl,
                        "Tra cứu bảo hành ➔",
                        "Hệ thống FRS",
                        "bi-shield-check"
                ));
            }
        } else if (hasAny(qNorm, "cang", "dan vot", "kg", "lbs", "cuoc") && resp.getActionUrl() != null && resp.getActionUrl().contains("/stringing")) {
            if (resp.getSteps().isEmpty()) {
                resp.setSteps(Arrays.asList(
                        "Chọn loại dây cước (từ 120.000 đồng BG65 đến 200.000 đồng Aerosonic, công thợ 30.000 đồng).",
                        "Chọn mức căng an toàn từ 8.0kg - 14.0kg phù hợp trình độ cổ tay.",
                        "Xác nhận đặt lịch căng cước BWF (/stringing/booking) — bảo hành lực căng 3 ngày."
                ));
            }
            if (resp.getActionCards().isEmpty()) {
                resp.addActionCard(new AICopilotActionCard(
                        "Đặt Lịch Căng Cước Chuẩn BWF",
                        "Căng cước điện tử 8.0kg - 14.0kg, công thợ 30.000 đồng",
                        contextPath + "/stringing/booking",
                        "Đặt lịch ngay ➔",
                        "Dịch vụ VIP",
                        "bi-lightning-charge-fill"
                ));
            }
        } else if (hasAny(qNorm, "cong no", "du no", "thanh toan no", "kiem tra no", "con no", "tra no")) {
            if (resp.getSteps().isEmpty()) {
                resp.setSteps(Arrays.asList(
                        "Kiểm tra danh sách các đơn hàng chưa thanh toán và tổng dư nợ.",
                        "Mở đơn cần tất toán trong cổng Công nợ (/customer/debt).",
                        "Quét mã VietQR để hoàn tất thanh toán."
                ));
            }
            if (resp.getActionCards().isEmpty()) {
                resp.addActionCard(new AICopilotActionCard(
                        "Cổng Quản Lý Công Nợ",
                        "Theo dõi đơn chưa thanh toán, tổng dư nợ và thanh toán VietQR",
                        resp.getActionUrl() != null ? resp.getActionUrl() : contextPath + "/customer/debt",
                        "Mở Cổng Công Nợ ➔",
                        "Tài chính",
                        "bi-wallet2"
                ));
            }
        } else if (hasAny(qNorm, "hoa don", "mst", "ma so thue", "thue", "vat")
                && !hasAny(qNorm, "mst cong ty", "mst shop")
                && resp.getActionUrl() != null && resp.getActionUrl().contains("/invoice")) {
            if (resp.getSteps().isEmpty()) {
                resp.setSteps(Arrays.asList(
                        "Nhập Mã Đơn Hàng hoặc Mã Số Thuế tại /invoice/lookup.",
                        "Kiểm tra chi tiết hóa đơn điện tử và thông tin người mua.",
                        "In/Xuất PDF khổ A4 hoặc tải file Microsoft Word (.doc)."
                ));
            }
            if (resp.getActionCards().isEmpty()) {
                resp.addActionCard(new AICopilotActionCard(
                        "Cổng Tra Cứu Hóa Đơn & MST",
                        "Tra cứu hóa đơn điện tử, in PDF A4 hoặc tải file Word",
                        contextPath + "/invoice/lookup",
                        "Tra cứu ngay ➔",
                        "Hóa đơn điện tử",
                        "bi-receipt"
                ));
            }
        } else if (hasAny(qNorm, "so sanh", "compare")) {
            if (resp.getSteps().isEmpty()) {
                resp.setSteps(Arrays.asList(
                        "Thêm tối đa 4 mẫu vợt vào danh sách so sánh.",
                        "Đối chiếu thông số kỹ thuật: trọng lượng, độ cứng, lối đánh và giá bán.",
                        "Thêm mẫu vợt tối ưu nhất trực tiếp vào giỏ hàng."
                ));
            }
            if (resp.getActionCards().isEmpty()) {
                resp.addActionCard(new AICopilotActionCard(
                        "So Sánh Vợt Cầu Lông",
                        "Đối chiếu thông số kỹ thuật tối đa 4 mẫu vợt cùng lúc",
                        contextPath + "/compare",
                        "Mở công cụ so sánh ➔",
                        "So sánh chuyên sâu",
                        "bi-sliders"
                ));
            }
        }

        if (resp.getActionUrl() != null && resp.getActionCards().isEmpty()) {
            String label = resp.getActionLabel() != null ? resp.getActionLabel() : "Khám phá ngay";
            resp.addActionCard(new AICopilotActionCard(
                    label,
                    "Chuyển hướng trực tiếp đến chức năng trên hệ thống SMASH Badminton",
                    resp.getActionUrl(),
                    "Đi đến trang này ngay ➔",
                    "Đề xuất thông minh",
                    "bi-arrow-right-circle-fill"
            ));
        }

        return resp;
    }

    private static String normalizeNoAccent(String input) {
        if (input == null) return "";
        String nfd = Normalizer.normalize(input.trim(), Normalizer.Form.NFD);
        return nfd.replaceAll("\\p{M}+", "")
                .replace('đ', 'd')
                .replace('Đ', 'D')
                .toLowerCase();
    }

    private static boolean hasAny(String normText, String... keywords) {
        if (normText == null || normText.isEmpty()) return false;
        for (String k : keywords) {
            if (normText.contains(k)) return true;
        }
        return false;
    }

    private String formatMoney(BigDecimal amount) {
        if (amount == null) return "0 đồng";
        return String.format("%,.0f đồng", amount.doubleValue());
    }

    private String formatProductSpecsLine(SanPham sp) {
        StringBuilder sb = new StringBuilder();
        sb.append("• **Thương hiệu:** ").append(safeText(sp.getThuongHieu(), "Chính hãng"))
          .append(" | **Lối đánh:** ").append(safeText(sp.getLoaiVot(), "Cân bằng"));
        if (sp.getTrongLuong() != null && !sp.getTrongLuong().trim().isEmpty()) {
            sb.append(" | **Trọng lượng:** ").append(sp.getTrongLuong().trim());
        }
        if (sp.getDoCung() != null && !sp.getDoCung().trim().isEmpty()) {
            sb.append(" | **Độ cứng:** ").append(sp.getDoCung().trim());
        }
        if (sp.getChatLieu() != null && !sp.getChatLieu().trim().isEmpty()) {
            sb.append("\n• **Chất liệu:** ").append(sp.getChatLieu().trim());
        }
        return sb.toString();
    }

    private String formatCompactProductLine(SanPham sp) {
        StringBuilder sb = new StringBuilder();
        sb.append("Hãng: ").append(safeText(sp.getThuongHieu(), "Chính hãng"))
          .append(" | Lối đánh: ").append(safeText(sp.getLoaiVot(), "Cân bằng"));
        if (sp.getTrongLuong() != null && !sp.getTrongLuong().trim().isEmpty()) {
            sb.append(" | ").append(sp.getTrongLuong().trim());
        }
        if (sp.getDoCung() != null && !sp.getDoCung().trim().isEmpty()) {
            sb.append(" | ").append(sp.getDoCung().trim());
        }
        sb.append(" | Giá: **").append(formatMoney(sp.getGia())).append("** | Tồn: ").append(sp.getSoLuongTon()).append(" cây");
        return sb.toString();
    }

    private String safeText(String val, String fallback) {
        return (val != null && !val.trim().isEmpty()) ? val.trim() : fallback;
    }
}
