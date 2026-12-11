package com.javaweb.test;

import com.javaweb.ai.registry.ActionRegistry;
import com.javaweb.ai.registry.HelpRegistry;
import com.javaweb.ai.registry.PageInfo;
import com.javaweb.ai.registry.PageRegistry;
import com.javaweb.dao.DiscountDAO;
import com.javaweb.model.AICopilotResponse;
import com.javaweb.model.ConversationContext;
import com.javaweb.model.MaGiamGia;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.SanPham;
import com.javaweb.service.AICopilotService;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.math.BigDecimal;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.sql.Timestamp;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Test Suite kiểm thử toàn diện Website-Aware AI Copilot & Website Action Agent
 */
public class AICopilotActionAgentTest {

    @Test
    @DisplayName("Kiểm tra PageRegistry - Lập chỉ mục đầy đủ các trang cốt lõi")
    public void testPageRegistryCompleteness() {
        PageRegistry registry = PageRegistry.getInstance();
        assertNotNull(registry);

        assertTrue(registry.pageExists("/home"));
        assertTrue(registry.pageExists("/products"));
        assertTrue(registry.pageExists("/product/detail"));
        assertTrue(registry.pageExists("/cart"));
        assertTrue(registry.pageExists("/checkout"));
        assertTrue(registry.pageExists("/order-history"));
        assertTrue(registry.pageExists("/order/detail"));
        assertTrue(registry.pageExists("/order/invoice"));
        assertTrue(registry.pageExists("/invoice/lookup"));
        assertTrue(registry.pageExists("/wishlist"));
        assertTrue(registry.pageExists("/compare"));
        assertTrue(registry.pageExists("/info?page=contact"));
        assertTrue(registry.pageExists("/admin/dashboard"));

        PageInfo checkoutPage = registry.getPage("/checkout");
        assertNotNull(checkoutPage);
        assertEquals("Thanh Toán Đơn Hàng", checkoutPage.getName());
        assertTrue(checkoutPage.getFeatures().contains("Chọn Tỉnh/Thành phố"));
    }

    @Test
    @DisplayName("Kiểm tra ActionRegistry - Danh sách trắng và phòng vệ an ninh")
    public void testActionRegistrySecurity() {
        ActionRegistry registry = ActionRegistry.getInstance();

        // Whitelisted actions
        assertTrue(registry.isWhitelisted(ActionRegistry.ACTION_NAVIGATE));
        assertTrue(registry.isWhitelisted(ActionRegistry.ACTION_SEARCH_PRODUCTS));
        assertTrue(registry.isWhitelisted(ActionRegistry.ACTION_OPEN_PRODUCT));
        assertTrue(registry.isWhitelisted(ActionRegistry.ACTION_GUIDE_WORKFLOW));

        // Non-whitelisted
        assertFalse(registry.isWhitelisted("DROP_TABLE"));
        assertFalse(registry.isWhitelisted("EXEC_SCRIPT"));

        NguoiDung normalUser = new NguoiDung();
        normalUser.setVaiTro("Customer");

        // Chặn URL độc hại
        assertFalse(registry.canExecute(ActionRegistry.ACTION_NAVIGATE, normalUser, "javascript:alert(1)"));
        assertFalse(registry.canExecute(ActionRegistry.ACTION_NAVIGATE, normalUser, "//evil.com"));

        // Chặn người dùng thường vào trang admin qua AI
        assertFalse(registry.canExecute(ActionRegistry.ACTION_NAVIGATE, normalUser, "/shop/admin/dashboard"));

        // Admin được phép
        NguoiDung admin = new NguoiDung();
        admin.setVaiTro("Admin");
        assertTrue(registry.canExecute(ActionRegistry.ACTION_NAVIGATE, admin, "/shop/admin/dashboard"));
    }

    @Test
    @DisplayName("Kiểm tra AI hiểu ngữ cảnh trang hiện tại ('Trang này làm gì?')")
    public void testExplainCurrentPageContext() {
        AICopilotService copilot = AICopilotService.getInstance();
        ConversationContext ctx = new ConversationContext();
        ctx.setCurrentPage("/checkout");
        ctx.setPageTitle("Thanh Toán - SMASH Badminton");

        AICopilotResponse resp = copilot.processQuery("Trang này làm gì vậy?", null, "/shop", ctx);
        assertNotNull(resp);
        assertTrue(resp.getReply().contains("Thanh Toán Đơn Hàng"));
        assertTrue(resp.getReply().contains("Tỉnh/Thành phố"));
        assertEquals(ActionRegistry.ACTION_EXPLAIN_PAGE, resp.getActionType());
    }

    @Test
    @DisplayName("Kiểm tra Interactive Guide Mode - Hướng dẫn quy trình đặt hàng 8 bước thật")
    public void testInteractiveOrderGuide() {
        AICopilotService copilot = AICopilotService.getInstance();
        AICopilotResponse resp = copilot.processQuery("Chỉ tôi cách đặt hàng với", null, "/shop");
        assertNotNull(resp);
        assertTrue(resp.getReply().contains("Quy Trình Đặt Hàng"));
        assertTrue(resp.getReply().contains("Thêm vào giỏ hàng"));
        assertTrue(resp.getReply().contains("Tỉnh/Thành phố"));
        assertTrue(resp.getReply().contains("Xác nhận đặt hàng"));
        assertEquals(ActionRegistry.ACTION_GUIDE_WORKFLOW, resp.getActionType());
        assertNotNull(resp.getActionUrl());
    }

    @Test
    @DisplayName("Kiểm tra phân giải đại từ và thứ tự tìm kiếm ('Cái thứ 2')")
    public void testDeicticOrdinalResolution() {
        AICopilotService copilot = AICopilotService.getInstance();
        ConversationContext ctx = new ConversationContext();

        List<SanPham> fakeList = new ArrayList<>();
        SanPham sp1 = new SanPham();
        sp1.setMaSanPham(101);
        sp1.setTenSanPham("Yonex Astrox 88D Pro");
        sp1.setGia(BigDecimal.valueOf(4200000));
        sp1.setSoLuongTon(15);
        fakeList.add(sp1);

        SanPham sp2 = new SanPham();
        sp2.setMaSanPham(102);
        sp2.setTenSanPham("Victor Thruster Ryuga II");
        sp2.setGia(BigDecimal.valueOf(3900000));
        sp2.setSoLuongTon(8);
        fakeList.add(sp2);

        ctx.setLastSearchResults(fakeList);

        // Hỏi "Cho tôi xem cái thứ 2"
        AICopilotResponse resp = copilot.processQuery("Cho tôi xem cái thứ 2", null, "/shop", ctx);
        assertNotNull(resp);
        assertTrue(resp.getReply().contains("Victor Thruster Ryuga II"));
        assertEquals(ActionRegistry.ACTION_OPEN_PRODUCT, resp.getActionType());
        assertEquals("/shop/product/detail?id=102", resp.getActionUrl());
        assertEquals(sp2, ctx.getLastSelectedProduct());
    }

    @Test
    @DisplayName("Kiểm tra AI Self-Verification - Tuyệt đối không đoán mò tính năng không có thật")
    public void testAISelfVerification() {
        AICopilotService copilot = AICopilotService.getInstance();
        AICopilotResponse resp = copilot.processQuery("Tôi muốn đặt vé máy bay đi Hà Nội", null, "/shop");
        assertNotNull(resp);
        assertTrue(resp.getReply().contains("Website hiện tại chưa cung cấp"));
        assertNull(resp.getActionUrl());
    }

    @Test
    @DisplayName("Kiểm tra Action Agent điều hướng mở giỏ hàng")
    public void testActionAgentNavigation() {
        AICopilotService copilot = AICopilotService.getInstance();
        AICopilotResponse resp = copilot.processQuery("Mở giỏ hàng giúp tôi", null, "/shop");
        assertNotNull(resp);
        assertEquals(ActionRegistry.ACTION_NAVIGATE, resp.getActionType());
        assertEquals("/shop/cart", resp.getActionUrl());
    }

    @Test
    @DisplayName("Kiểm tra hướng dẫn đăng nhập, đăng ký và lấy lại mật khẩu")
    public void testLoginAndAccountGuidance() {
        AICopilotService copilot = AICopilotService.getInstance();

        // 1. Guest user asking for login guide
        AICopilotResponse respGuest = copilot.processQuery("chỉ cho tôi đăng nhập", null, "/shop");
        assertNotNull(respGuest);
        assertEquals(ActionRegistry.ACTION_NAVIGATE, respGuest.getActionType());
        assertEquals("/shop/login", respGuest.getActionUrl());
        assertTrue(respGuest.getReply().contains("Đăng Nhập Tài Khoản"));

        // 2. Logged in user asking for login
        NguoiDung user = new NguoiDung();
        user.setHoTen("Nguyễn Văn A");
        user.setEmail("nguyenvana@gmail.com");
        user.setVaiTro("KhachHang");
        AICopilotResponse respUser = copilot.processQuery("đăng nhập", user, "/shop");
        assertNotNull(respUser);
        assertEquals(ActionRegistry.ACTION_NAVIGATE, respUser.getActionType());
        assertEquals("/shop/profile", respUser.getActionUrl());
        assertTrue(respUser.getReply().contains("Nguyễn Văn A"));

        // 3. User asking for register
        AICopilotResponse respRegister = copilot.processQuery("chỉ tôi cách đăng ký", null, "/shop");
        assertNotNull(respRegister);
        assertEquals(ActionRegistry.ACTION_NAVIGATE, respRegister.getActionType());
        assertEquals("/shop/register", respRegister.getActionUrl());

        // 4. User asking for forgot password
        AICopilotResponse respForgot = copilot.processQuery("quên mật khẩu", null, "/shop");
        assertNotNull(respForgot);
        assertEquals(ActionRegistry.ACTION_NAVIGATE, respForgot.getActionType());
        assertEquals("/shop/forgot-password", respForgot.getActionUrl());
    }

    @Test
    @DisplayName("Kiểm tra UI Action Card trong V1 & V2 không bị nén chữ dọc và sửa khoảng cách header")
    public void testActionCardUiLayoutFixedInBothVersions() throws Exception {
        String[] jspPaths = {
                "src/main/webapp/views/layout/ai_copilot_v1.jsp",
                "src/main/webapp/views/layout/ai_copilot_v2.jsp"
        };
        for (String path : jspPaths) {
            String content = Files.readString(Paths.get(path), StandardCharsets.UTF_8);
            assertTrue(content.contains("flex-direction: column;"), path + " phải xếp dọc thẻ action card");
            assertTrue(content.contains(".ai-action-card-content"), path + " phải có .ai-action-card-content");
            assertTrue(content.contains("word-break: normal;"), path + " phải chặn bẻ chữ từng ký tự");
            assertFalse(content.contains("gap-1.5"), path + " không được dùng class không hợp lệ gap-1.5");
            assertFalse(content.contains("gap-2.5"), path + " không được dùng class không hợp lệ gap-2.5");
        }
    }

    @Test
    @DisplayName("Kiểm tra PageRegistry & HelpRegistry đồng bộ 100% route và chính sách thật của hệ thống")
    public void testRegistryRoutesAndPoliciesMatchRealSystem() {
        PageRegistry registry = PageRegistry.getInstance();
        assertTrue(registry.pageExists("/warranty/lookup"));
        assertTrue(registry.pageExists("/warranty/claim"));
        assertTrue(registry.pageExists("/stringing/booking"));
        assertTrue(registry.pageExists("/customer/dashboard"));
        assertTrue(registry.pageExists("/customer/debt"));
        assertTrue(registry.pageExists("/contact"));
        assertTrue(registry.pageExists("/privacy"));
        assertTrue(registry.pageExists("/terms"));
        assertTrue(registry.pageExists("/search"));
        assertNotNull(registry.getPage("/v2/checkout"));
        assertNotNull(registry.getPage("/v1/cart"));

        HelpRegistry help = HelpRegistry.getInstance();
        String warrantyGuide = help.getGuide("WARRANTY");
        assertTrue(warrantyGuide.contains("90 ngày"));
        assertTrue(warrantyGuide.contains("60 ngày"));
        assertTrue(warrantyGuide.contains("3 ngày"));

        String tensionGuide = help.getGuide("TENSION");
        assertTrue(tensionGuide.contains("8.0kg - 14.0kg"));
        assertTrue(tensionGuide.contains("30.000 đồng"));
    }

    @Test
    @DisplayName("Kiểm tra AI Copilot trả lời chuẩn xác theo dữ liệu hệ thống và không hallucinate route/sản phẩm")
    public void testSystemAccurateRoutesAndFacts() {
        AICopilotService copilot = AICopilotService.getInstance();

        // 1. Vợt thiên công lọc đúng loaiVot, không ép nhầm category=1
        AICopilotResponse smashResp = copilot.processQuery("Tìm vợt thiên công", null, "/shop");
        assertNotNull(smashResp.getActionUrl());
        assertTrue(smashResp.getActionUrl().contains("/shop/products"));
        assertTrue(smashResp.getActionUrl().contains("loaiVot="));
        assertFalse(smashResp.getActionUrl().contains("category=1"));

        // 2. Từ chối mặt hàng website không kinh doanh (giày, đặt sân)
        AICopilotResponse shoesResp = copilot.processQuery("Website có bán giày cầu lông không?", null, "/shop");
        assertTrue(shoesResp.getReply().contains("Website hiện tại chưa cung cấp"));
        assertNull(shoesResp.getActionUrl());

        AICopilotResponse courtResp = copilot.processQuery("Cho tôi đặt sân cầu lông tối nay", null, "/shop");
        assertTrue(courtResp.getReply().contains("Website hiện tại chưa cung cấp"));
        assertNull(courtResp.getActionUrl());

        // 3. Địa chỉ showroom và hotline chuẩn theo footer_v1.jsp
        AICopilotResponse contactResp = copilot.processQuery("Địa chỉ showroom và hotline cửa hàng?", null, "/shop");
        assertTrue(contactResp.getReply().contains("498/6 Nguyễn Tri Phương"));
        assertTrue(contactResp.getReply().contains("0914 340 309"));
        assertEquals("/shop/contact", contactResp.getActionUrl());

        // 4. Bảng giá căng cước chính xác theo CustomerStringingServlet
        AICopilotResponse stringingResp = copilot.processQuery("Bảng giá căng cước", null, "/shop");
        assertTrue(stringingResp.getReply().contains("30.000 đồng"));
        assertTrue(stringingResp.getReply().contains("8.0kg - 14.0kg"));
        assertEquals("/shop/stringing/booking", stringingResp.getActionUrl());

        // 5. Chính sách bảo hành và card điều hướng chuẩn xác (/warranty hoặc /warranty/lookup)
        AICopilotResponse warrantyResp = copilot.processQuery("Chính sách bảo hành vợt", null, "/shop");
        assertTrue(warrantyResp.getReply().contains("90 ngày"));
        assertTrue(warrantyResp.getReply().contains("60 ngày"));
        assertEquals("/shop/warranty", warrantyResp.getActionUrl());
        assertFalse(warrantyResp.getActionCards().isEmpty());
        assertNotEquals("/shop/order-history", warrantyResp.getActionCards().get(0).getUrl());

        // 6. So sánh vợt đúng giới hạn tối đa 4 sản phẩm theo CompareServlet
        AICopilotResponse compareResp = copilot.processQuery("So sánh vợt giúp tôi", null, "/shop");
        assertTrue(compareResp.getReply().contains("4 mẫu vợt"));
        assertEquals("/shop/compare", compareResp.getActionUrl());

        // 7. Công nợ cá nhân bảo vệ RBAC cho khách vãng lai & khách đã đăng nhập
        AICopilotResponse guestDebt = copilot.processQuery("Kiểm tra công nợ của tôi", null, "/shop");
        assertEquals("/shop/login", guestDebt.getActionUrl());

        NguoiDung customer = new NguoiDung();
        customer.setMaNguoiDung(2);
        customer.setHoTen("Khách Hàng Test");
        customer.setVaiTro("Customer");
        AICopilotResponse userDebt = copilot.processQuery("Kiểm tra công nợ của tôi", customer, "/shop");
        assertEquals("/shop/customer/debt", userDebt.getActionUrl());

        // 8. Mã giảm giá chỉ lấy 100% từ SQL MA_GIAM_GIA, không còn mã chiến dịch hardcode
        AICopilotResponse listPromoLive = copilot.processQuery("Xem mã giảm giá", null, "/shop");
        assertFalse(listPromoLive.getReply().contains("Mã phần trăm chiến dịch"));
        assertFalse(listPromoLive.getReply().contains("BADMINTON"));
        assertEquals("/shop/cart", listPromoLive.getActionUrl());

        AICopilotService emptySqlCopilot = new AICopilotService(new DiscountDAO() {
            @Override
            public MaGiamGia getDiscountByCode(String code) {
                return null;
            }

            @Override
            public List<MaGiamGia> getAllDiscounts() {
                return Collections.emptyList();
            }

            @Override
            public MaGiamGia getActiveFlashSale() {
                return null;
            }
        });
        AICopilotResponse emptyListResp = emptySqlCopilot.processQuery("Xem mã giảm giá", null, "/shop");
        assertTrue(emptyListResp.getReply().contains("MA_GIAM_GIA"));
        assertFalse(emptyListResp.getReply().contains("SALEHOT2026"));
        assertFalse(emptyListResp.getReply().contains("FREESHIP"));

        AICopilotResponse rejectedCodeResp = emptySqlCopilot.processQuery("Kiểm tra mã SALE2026", null, "/shop");
        assertTrue(rejectedCodeResp.getReply().contains("SALE2026"));
        assertTrue(rejectedCodeResp.getReply().contains("không tồn tại"));
        assertFalse(rejectedCodeResp.getReply().contains("✅"));

        MaGiamGia realSqlVoucher = new MaGiamGia();
        realSqlVoucher.setMaGiamGia(1);
        realSqlVoucher.setMaCode("TETSQL20");
        realSqlVoucher.setLoaiGiamGia(1);
        realSqlVoucher.setGiaTriGiam(new BigDecimal("20.00"));
        realSqlVoucher.setSoLuongDung(15);
        realSqlVoucher.setNgayHetHan(new Timestamp(System.currentTimeMillis() + 86_400_000L));

        AICopilotService sqlBackedCopilot = new AICopilotService(new DiscountDAO() {
            @Override
            public MaGiamGia getDiscountByCode(String code) {
                return "TETSQL20".equals(code) ? realSqlVoucher : null;
            }

            @Override
            public List<MaGiamGia> getAllDiscounts() {
                return Collections.singletonList(realSqlVoucher);
            }

            @Override
            public MaGiamGia getActiveFlashSale() {
                return null;
            }
        });
        AICopilotResponse sqlListResp = sqlBackedCopilot.processQuery("Xem mã giảm giá", null, "/shop");
        assertTrue(sqlListResp.getReply().contains("TETSQL20"));
        assertTrue(sqlListResp.getReply().contains("20%"));
        assertFalse(sqlListResp.getReply().contains("Mã phần trăm chiến dịch"));

        AICopilotResponse sqlCheckResp = sqlBackedCopilot.processQuery("Kiểm tra mã TETSQL20", null, "/shop");
        assertTrue(sqlCheckResp.getReply().contains("✅"));
        assertTrue(sqlCheckResp.getReply().contains("TETSQL20"));
        assertEquals("/shop/cart", sqlCheckResp.getActionUrl());
    }

    @Test
    @DisplayName("Kiểm tra full hệ thống: contextPath bất kỳ, Technician/Admin RBAC, VIP, hủy đơn, yêu cầu bảo hành & UI route pills")
    public void testFullSystemGuidesRoutesAndRoleSecurity() throws Exception {
        PageRegistry registry = PageRegistry.getInstance();
        assertNotNull(registry.getPage("/Java_web_mvc/checkout", "/Java_web_mvc"));
        assertNotNull(registry.getPage("/BadmintonShop/admin/financial-pnl"));
        assertNotNull(registry.getPage("/website_badminton/technician"));
        assertTrue(registry.pageExists("/admin/customer360"));
        assertTrue(registry.pageExists("/admin/logs"));
        assertTrue(registry.pageExists("/admin/rewards"));
        assertTrue(registry.pageExists("/change-password"));
        assertFalse(registry.pageExists("/Java_web_mvc/nonexistent-path-xyz"));

        HelpRegistry help = HelpRegistry.getInstance();
        assertNotNull(help.getGuide("ORDER_LIFECYCLE"));
        assertNotNull(help.getGuide("WARRANTY_CLAIM"));
        assertTrue(help.getGuide("VIP").contains("VIP Kim Cương"));
        assertTrue(help.getGuide("TECHNICIAN").contains("/technician"));
        assertTrue(help.getGuide("ADMIN_OVERVIEW").contains("/admin/customer360"));

        AICopilotService copilot = AICopilotService.getInstance();

        // Giải thích trang với contextPath thực tế
        ConversationContext ctx = new ConversationContext();
        ctx.setCurrentPage("/Java_web_mvc/stringing/booking");
        AICopilotResponse explainResp = copilot.processQuery("Hướng dẫn trang này", null, "/Java_web_mvc", ctx);
        assertEquals(ActionRegistry.ACTION_EXPLAIN_PAGE, explainResp.getActionType());
        assertTrue(explainResp.getReply().contains("8.0kg - 14.0kg"));

        // Quy trình khách hàng mở rộng
        NguoiDung customer = new NguoiDung();
        customer.setMaNguoiDung(2);
        customer.setHoTen("Khách Hàng Test");
        customer.setVaiTro("Customer");
        customer.setDiemThuong(250);

        AICopilotResponse cancelGuide = copilot.processQuery("Tôi muốn hủy đơn hàng thì làm sao?", customer, "/shop");
        assertEquals("/shop/order-history", cancelGuide.getActionUrl());
        assertTrue(cancelGuide.getReply().contains("/cart/reorder"));

        AICopilotResponse claimGuide = copilot.processQuery("Yêu cầu bảo hành làm sao?", customer, "/shop");
        assertEquals("/shop/warranty/claim", claimGuide.getActionUrl());

        AICopilotResponse vipResp = copilot.processQuery("Xem hạng VIP và điểm thưởng của tôi", customer, "/shop");
        assertEquals("/shop/customer/dashboard", vipResp.getActionUrl());
        assertTrue(vipResp.getReply().contains("250 điểm"));

        AICopilotResponse pwdResp = copilot.processQuery("Hướng dẫn đổi mật khẩu", customer, "/shop");
        assertEquals("/shop/change-password", pwdResp.getActionUrl());

        AICopilotResponse themeResp = copilot.processQuery("Chuyển sang giao diện V2 dark mode", customer, "/shop");
        assertEquals("/shop/switch-version?v=2", themeResp.getActionUrl());

        AICopilotResponse themeV1Resp = copilot.processQuery("Chuyển sang giao diện V1 nền sáng giúp tôi", customer, "/shop");
        assertEquals("/shop/switch-version?v=1", themeV1Resp.getActionUrl());

        // RBAC Technician & Admin: Customer bị chặn, Staff được điều hướng chuẩn xác
        AICopilotResponse customerTech = copilot.processQuery("Mở bàn làm việc kỹ thuật viên", customer, "/shop");
        assertNull(customerTech.getActionUrl());

        NguoiDung tech = new NguoiDung();
        tech.setMaNguoiDung(3);
        tech.setHoTen("Kỹ Thuật Viên");
        tech.setVaiTro("Technician");
        AICopilotResponse techResp = copilot.processQuery("Mở bàn làm việc kỹ thuật viên", tech, "/shop");
        assertEquals("/shop/technician", techResp.getActionUrl());

        AICopilotResponse customerAdmin = copilot.processQuery("Admin quản lý điểm thưởng VIP", customer, "/shop");
        assertNull(customerAdmin.getActionUrl());
        assertTrue(customerAdmin.getActionCards().isEmpty());

        NguoiDung admin = new NguoiDung();
        admin.setMaNguoiDung(1);
        admin.setHoTen("Admin Hệ Thống");
        admin.setVaiTro("Admin");

        assertEquals("/shop/admin/rewards", copilot.processQuery("Admin quản lý điểm thưởng VIP", admin, "/shop").getActionUrl());
        assertEquals("/shop/admin/customer360", copilot.processQuery("Admin tra cứu Customer 360", admin, "/shop").getActionUrl());
        assertEquals("/shop/admin/financial-pnl", copilot.processQuery("Admin xem báo cáo tài chính P&L", admin, "/shop").getActionUrl());
        assertEquals("/shop/admin/warranty", copilot.processQuery("Admin quản lý bảo hành", admin, "/shop").getActionUrl());
        assertEquals("/shop/admin/dashboard", copilot.processQuery("Admin mở command-center", admin, "/shop").getActionUrl());
        assertEquals("/shop/admin/shifts", copilot.processQuery("Admin mở ca làm việc pos", admin, "/shop").getActionUrl());
        assertEquals("/shop/admin/suppliers", copilot.processQuery("Admin quản lý nhà cung cấp", admin, "/shop").getActionUrl());
        assertEquals("/shop/admin/system-config", copilot.processQuery("Admin mở cấu hình hệ thống", admin, "/shop").getActionUrl());

        // UI JSP có route pills clickable & contextPath
        for (String path : new String[]{"src/main/webapp/views/layout/ai_copilot_v1.jsp", "src/main/webapp/views/layout/ai_copilot_v2.jsp"}) {
            String content = Files.readString(Paths.get(path), StandardCharsets.UTF_8);
            assertTrue(content.contains(".ai-inline-route"));
            assertTrue(content.contains("CTX_PATH"));
            assertTrue(content.contains("&;.%+-"));
        }

        // Thanh toán COD & VietQR, không hứa hẹn sai MoMo/ZaloPay
        AICopilotResponse payResp = copilot.processQuery("Có những phương thức thanh toán nào?", null, "/shop");
        assertTrue(payResp.getReply().contains("COD"));
        assertTrue(payResp.getReply().contains("VietQR"));
        assertEquals("/shop/checkout", payResp.getActionUrl());

        AICopilotResponse momoResp = copilot.processQuery("Website có hỗ trợ thanh toán MoMo không?", null, "/shop");
        assertTrue(momoResp.getReply().contains("chưa tích hợp"));
        assertTrue(momoResp.getReply().contains("VietQR"));

        // Bản đồ full hệ thống & điều hướng cơ bản
        AICopilotResponse mapResp = copilot.processQuery("Hướng dẫn toàn bộ hệ thống website có chức năng gì", null, "/shop");
        assertTrue(mapResp.getReply().contains("/products"));
        assertTrue(mapResp.getReply().contains("/stringing/booking"));
        assertTrue(mapResp.getReply().contains("/warranty/lookup"));
        assertTrue(mapResp.getReply().contains("/customer/debt"));

        assertEquals("/shop/home", copilot.processQuery("Về trang chủ", null, "/shop").getActionUrl());
        assertEquals("/shop/products", copilot.processQuery("Mở danh sách sản phẩm", null, "/shop").getActionUrl());
        assertEquals("/shop/support", copilot.processQuery("Mở trung tâm hỗ trợ", null, "/shop").getActionUrl());
        assertEquals("/shop/logout", copilot.processQuery("Đăng xuất tài khoản", customer, "/shop").getActionUrl());

        // Hỗ trợ tiếng Việt không dấu (khong dau) 100% chính xác
        AICopilotResponse noAccentAttack = copilot.processQuery("tim vot thien cong duoi 3 trieu", null, "/shop");
        assertTrue(noAccentAttack.getActionUrl().contains("/shop/products"));
        assertTrue(noAccentAttack.getActionUrl().contains("loaiVot="));
        assertTrue(noAccentAttack.getActionUrl().contains("maxPrice=3000000"));

        AICopilotResponse noAccentStringing = copilot.processQuery("bang gia cang cuoc", null, "/shop");
        assertEquals("/shop/stringing/booking", noAccentStringing.getActionUrl());
        assertTrue(noAccentStringing.getReply().contains("30.000 đồng"));

        AICopilotResponse noAccentWarranty = copilot.processQuery("chinh sach bao hanh", null, "/shop");
        assertEquals("/shop/warranty", noAccentWarranty.getActionUrl());

        AICopilotResponse noAccentShoes = copilot.processQuery("shop co ban giay cau long khong?", null, "/shop");
        assertTrue(noAccentShoes.getReply().contains("Website hiện tại chưa cung cấp"));
        assertNull(noAccentShoes.getActionUrl());

        // Vận chuyển miễn phí ship, kiểm hàng COD, chọn 'cây thứ 2' & câu hỏi nối tiếp
        AICopilotResponse shipResp = copilot.processQuery("Phí ship giao hàng bao nhiêu và được kiểm hàng không?", null, "/shop");
        assertTrue(shipResp.getReply().contains("Miễn phí vận chuyển"));
        assertEquals("/shop/checkout", shipResp.getActionUrl());

        ConversationContext treeCtx = new ConversationContext();
        SanPham spA = new SanPham();
        spA.setMaSanPham(201);
        spA.setTenSanPham("Yonex Astrox 77 Pro");
        spA.setThuongHieu("Yonex");
        spA.setLoaiVot("Thiên công");
        spA.setTrongLuong("4U");
        spA.setDoCung("Trung bình");
        spA.setGia(BigDecimal.valueOf(3800000));
        spA.setSoLuongTon(5);
        SanPham spB = new SanPham();
        spB.setMaSanPham(202);
        spB.setTenSanPham("Victor Auraspeed 100X");
        spB.setThuongHieu("Victor");
        spB.setLoaiVot("Thiên thủ");
        spB.setTrongLuong("4U");
        spB.setGia(BigDecimal.valueOf(3600000));
        spB.setSoLuongTon(4);
        treeCtx.setLastSearchResults(Arrays.asList(spA, spB));

        AICopilotResponse treeResp = copilot.processQuery("Cho tôi xem cây thứ 2", null, "/shop", treeCtx);
        assertEquals("/shop/product/detail?id=202", treeResp.getActionUrl());
        assertTrue(treeResp.getReply().contains("Victor Auraspeed 100X"));

        AICopilotResponse clearCtxResp = copilot.processQuery("Tin tức mới nhất về cầu lông", null, "/shop");
        assertEquals("/shop/news", clearCtxResp.getActionUrl());

        // Admin trang chi tiết PageRegistry có đầy đủ features
        PageRegistry fullRegistry = PageRegistry.getInstance();
        assertFalse(fullRegistry.getPage("/admin/products").getFeatures().isEmpty());
        assertFalse(fullRegistry.getPage("/admin/warranty").getFeatures().isEmpty());
        assertFalse(fullRegistry.getPage("/login").getFeatures().isEmpty());
    }
}
