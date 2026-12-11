package com.javaweb.test;

import com.javaweb.dao.DiscountDAO;
import com.javaweb.model.MaGiamGia;
import com.javaweb.model.NguoiDung;
import com.javaweb.service.CouponService;
import com.javaweb.servlet.CheckoutServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.io.PrintWriter;
import java.io.StringWriter;
import java.lang.reflect.Method;
import java.lang.reflect.Proxy;
import java.math.BigDecimal;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.sql.Timestamp;
import java.util.HashMap;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Offline unit & behavioral verification for CouponService unification,
 * promo calculation consistency between /cart, GET /checkout, and POST /checkout,
 * and CheckoutServlet idempotency checkoutToken enforcement.
 */
@DisplayName("Checkout & Cart Coupon Unification Behavioral Suite")
public class CheckoutAndCartIntegrityBehavioralTest {

    private static DiscountDAO emptyDbDiscountStub() {
        return new DiscountDAO() {
            @Override
            public MaGiamGia getDiscountByCode(String code) {
                return null;
            }
        };
    }

    @Test
    @DisplayName("CPN-01: Only real SQL MA_GIAM_GIA vouchers validate; hardcoded/non-SQL campaign codes stay rejected")
    void testOnlyRealSqlVouchersValidate() {
        CouponService emptyDbService = new CouponService(emptyDbDiscountStub());
        BigDecimal subtotal = new BigDecimal("2000000");

        String[] nonSqlCodes = {
                "sale2026", "SALEHOT2026", "freeship", "vip", "BADMINTON",
                "cyber", "ADMIN", "summer", "FLASH50", "SALE30"
        };
        for (String code : nonSqlCodes) {
            CouponService.ValidationResult res = emptyDbService.validateCoupon("  " + code + "  ", subtotal);
            assertFalse(res.isValid(), "Code absent from SQL (" + code + ") must NOT activate");
            assertTrue(res.toValidationJson().contains("\"success\":false"),
                    "Validation JSON for non-SQL code " + code + " must report success:false");
        }

        MaGiamGia sqlVoucher = new MaGiamGia();
        sqlVoucher.setMaGiamGia(101);
        sqlVoucher.setMaCode("TET2026");
        sqlVoucher.setLoaiGiamGia(1);
        sqlVoucher.setGiaTriGiam(new BigDecimal("25.00"));
        sqlVoucher.setSoLuongDung(10);
        sqlVoucher.setFlashSale(false);
        sqlVoucher.setDonToiThieu(BigDecimal.ZERO);
        sqlVoucher.setNgayHetHan(new Timestamp(System.currentTimeMillis() + 86_400_000L));

        CouponService sqlService = new CouponService(new DiscountDAO() {
            @Override
            public MaGiamGia getDiscountByCode(String code) {
                return "TET2026".equals(code) ? sqlVoucher : null;
            }
        });

        CouponService.ValidationResult sqlRes = sqlService.validateCoupon("  tet2026  ", subtotal);
        assertTrue(sqlRes.isValid(), "Real SQL MA_GIAM_GIA coupon must validate");
        assertEquals(0, new BigDecimal("1500000.00").compareTo(sqlRes.getFinalTotal()),
                "Total after real SQL 25% coupon mismatch");
        assertTrue(sqlRes.toValidationJson().contains("\"success\":true"));
    }

    @Test
    @DisplayName("CPN-02: Expired, exhausted, not-yet-started flash sale, and below-min-order coupons are rejected")
    void testCouponEdgeCasesRejected() {
        long now = System.currentTimeMillis();

        // 1. Expired non-flash-sale coupon
        MaGiamGia expired = new MaGiamGia();
        expired.setMaCode("EXPIRED1");
        expired.setLoaiGiamGia(1);
        expired.setGiaTriGiam(20.0);
        expired.setSoLuongDung(10);
        expired.setFlashSale(false);
        expired.setNgayHetHan(new Timestamp(now - 60_000));

        // 2. Exhausted coupon
        MaGiamGia emptyUses = new MaGiamGia();
        emptyUses.setMaCode("ZERO1");
        emptyUses.setLoaiGiamGia(1);
        emptyUses.setGiaTriGiam(20.0);
        emptyUses.setSoLuongDung(0);

        // 3. Future flash sale
        MaGiamGia futureFlash = new MaGiamGia();
        futureFlash.setMaCode("FLASHFUTURE");
        futureFlash.setLoaiGiamGia(1);
        futureFlash.setGiaTriGiam(30.0);
        futureFlash.setSoLuongDung(10);
        futureFlash.setFlashSale(true);
        futureFlash.setNgayBatDau(new Timestamp(now + 3600_000));
        futureFlash.setNgayHetHan(new Timestamp(now + 7200_000));

        // 4. High min-order fixed coupon (capping test included)
        MaGiamGia minOrderFixed = new MaGiamGia();
        minOrderFixed.setMaCode("BIG500K");
        minOrderFixed.setLoaiGiamGia(0);
        minOrderFixed.setGiaTriGiam(new BigDecimal("500000"));
        minOrderFixed.setDonToiThieu(new BigDecimal("1000000"));
        minOrderFixed.setSoLuongDung(5);

        CouponService service = new CouponService(new DiscountDAO() {
            @Override
            public MaGiamGia getDiscountByCode(String code) {
                return switch (code) {
                    case "EXPIRED1" -> expired;
                    case "ZERO1" -> emptyUses;
                    case "FLASHFUTURE" -> futureFlash;
                    case "BIG500K" -> minOrderFixed;
                    default -> null;
                };
            }
        });

        assertFalse(service.validateCoupon("EXPIRED1", new BigDecimal("500000")).isValid());
        assertFalse(service.validateCoupon("ZERO1", new BigDecimal("500000")).isValid());
        assertFalse(service.validateCoupon("FLASHFUTURE", new BigDecimal("500000")).isValid());
        assertFalse(service.validateCoupon("UNKNOWN", new BigDecimal("500000")).isValid());
        assertFalse(service.validateCoupon("", new BigDecimal("500000")).isValid());
        assertFalse(service.validateCoupon("BIG500K", new BigDecimal("999999")).isValid());

        CouponService.ValidationResult okMin = service.validateCoupon("BIG500K", new BigDecimal("1200000"));
        assertTrue(okMin.isValid());
        assertEquals(0, new BigDecimal("700000.00").compareTo(okMin.getFinalTotal()));
    }

    @Test
    @DisplayName("CPN-03: CartServlet, CheckoutServlet, DiscountDAO, and Cart/Checkout UI enforce 100% SQL-only coupons")
    void testServletsDelegateToCouponService() throws Exception {
        String cartSrc = Files.readString(Paths.get("src/main/java/com/javaweb/servlet/CartServlet.java"), StandardCharsets.UTF_8);
        String checkoutSrc = Files.readString(Paths.get("src/main/java/com/javaweb/servlet/CheckoutServlet.java"), StandardCharsets.UTF_8);
        String discountDaoSrc = Files.readString(Paths.get("src/main/java/com/javaweb/dao/DiscountDAO.java"), StandardCharsets.UTF_8);
        String couponServiceSrc = Files.readString(Paths.get("src/main/java/com/javaweb/service/CouponService.java"), StandardCharsets.UTF_8);

        assertTrue(cartSrc.contains("CouponService"), "CartServlet must use CouponService");
        assertTrue(checkoutSrc.contains("CouponService"), "CheckoutServlet must use CouponService");
        assertFalse(checkoutSrc.contains("ensureWarrantiesForOrder"),
                "CheckoutServlet must not duplicate warranty creation already performed inside OrderDAO.placeOrder");
        String ensureSchemaBlock = discountDaoSrc.substring(
                discountDaoSrc.indexOf("ensureSchema()"),
                discountDaoSrc.indexOf("mapResultSet(")
        );
        assertFalse(ensureSchemaBlock.contains("INSERT INTO MA_GIAM_GIA"),
                "DiscountDAO.ensureSchema must not auto-seed unconfigured vouchers");
        assertFalse(discountDaoSrc.contains("SALE2026"),
                "DiscountDAO must not hardcode SALE2026 seed data");
        assertFalse(discountDaoSrc.contains("SALEHOT2026"),
                "DiscountDAO must not hardcode SALEHOT2026 seed data");
        assertFalse(couponServiceSrc.contains("BUILTIN_PERCENT_CAMPAIGNS"),
                "CouponService must not activate hardcoded campaign codes");

        for (String jspPath : new String[]{
                "src/main/webapp/views/client/cart_v1.jsp",
                "src/main/webapp/views/client/cart_v2.jsp",
                "src/main/webapp/views/client/checkout_v1.jsp",
                "src/main/webapp/views/client/checkout_v2.jsp"
        }) {
            String jsp = Files.readString(Paths.get(jspPath), StandardCharsets.UTF_8);
            assertFalse(jsp.contains("\"SALEHOT2026\""), jspPath + " must not hardcode SALEHOT2026");
            assertFalse(jsp.contains("matchDigits"), jspPath + " must not fabricate % vouchers by regex");
            assertFalse(jsp.contains("localStorage.getItem('flash_sale_active')"),
                    jspPath + " must not bypass SQL validation using browser localStorage");
        }
    }

    @Test
    @DisplayName("CHK-01: CheckoutServlet doPost blocks missing or mismatched checkoutToken when session holds a token")
    void testCheckoutTokenNullBypassClosed() throws Exception {
        CheckoutServlet servlet = new CheckoutServlet();

        // Missing form checkoutToken when sessionCheckoutToken is present
        Map<String, Object> sessionMap = new HashMap<>();
        NguoiDung customer = new NguoiDung();
        customer.setMaNguoiDung(2);
        customer.setVaiTro("Customer");
        sessionMap.put("user", customer);
        sessionMap.put("csrfToken", "csrf-ok-123");
        sessionMap.put("checkoutToken", "expected-checkout-token-xyz");

        HttpSession session = (HttpSession) Proxy.newProxyInstance(
                HttpSession.class.getClassLoader(),
                new Class<?>[]{HttpSession.class},
                (proxy, method, args) -> switch (method.getName()) {
                    case "getAttribute" -> sessionMap.get(args[0]);
                    case "setAttribute" -> { sessionMap.put((String) args[0], args[1]); yield null; }
                    case "removeAttribute" -> { sessionMap.remove(args[0]); yield null; }
                    default -> null;
                });

        StringBuilder redirectCapture = new StringBuilder();
        HttpServletRequest req = (HttpServletRequest) Proxy.newProxyInstance(
                HttpServletRequest.class.getClassLoader(),
                new Class<?>[]{HttpServletRequest.class},
                (proxy, method, args) -> switch (method.getName()) {
                    case "getSession" -> session;
                    case "getContextPath" -> "";
                    case "getParameter" -> "csrfToken".equals(args[0]) ? "csrf-ok-123" : null; // missing checkoutToken
                    default -> null;
                });
        HttpServletResponse res = (HttpServletResponse) Proxy.newProxyInstance(
                HttpServletResponse.class.getClassLoader(),
                new Class<?>[]{HttpServletResponse.class},
                (proxy, method, args) -> {
                    if ("sendRedirect".equals(method.getName())) {
                        redirectCapture.append((String) args[0]);
                    } else if ("getWriter".equals(method.getName())) {
                        return new PrintWriter(new StringWriter());
                    }
                    return null;
                });

        Method doPost = HttpServlet.class.getDeclaredMethod("doPost", HttpServletRequest.class, HttpServletResponse.class);
        doPost.setAccessible(true);
        doPost.invoke(servlet, req, res);

        assertEquals("/cart?error=invalid_checkout_token", redirectCapture.toString(),
                "CheckoutServlet must reject null form checkoutToken when session has checkoutToken");
    }
}
