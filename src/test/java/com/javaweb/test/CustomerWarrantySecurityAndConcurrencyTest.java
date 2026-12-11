package com.javaweb.test;

import com.javaweb.dao.BaoHanhSanPhamDAO;
import com.javaweb.dao.OrderDAO;
import com.javaweb.dao.ThongBaoDAO;
import com.javaweb.model.BaoHanhSanPham;
import com.javaweb.model.DonHang;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.ThongBao;
import com.javaweb.servlet.CustomerWarrantyServlet;
import jakarta.servlet.RequestDispatcher;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.io.PrintWriter;
import java.io.StringWriter;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.lang.reflect.Modifier;
import java.lang.reflect.Proxy;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.util.HashMap;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.atomic.AtomicBoolean;
import java.util.concurrent.atomic.AtomicInteger;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Offline security and concurrency tests for CustomerWarrantyServlet & BaoHanhSanPhamDAO:
 * - Zero anonymous auto-login as user #2
 * - Zero hardcoded personal PII leaks in public lookup API
 * - Strict owner/Admin authorization on warranty claims (anti-IDOR)
 * - Shared JVM SERIAL_LOCK and SQL UPDLOCK/HOLDLOCK serial allocation
 */
@DisplayName("Customer Warranty Security, Anti-IDOR & Concurrency Suite")
public class CustomerWarrantySecurityAndConcurrencyTest {

    @Test
    @DisplayName("WRT-SEC-01: Anonymous GET does not auto-login user #2 and strips PII from lookup JSON")
    void testNoAnonymousAutoLoginOrPiiLeak() throws Exception {
        String servletSrc = Files.readString(
                Paths.get("src/main/java/com/javaweb/servlet/CustomerWarrantyServlet.java"),
                StandardCharsets.UTF_8);
        assertFalse(servletSrc.contains("getUserById(2)"), "Must NOT auto-login anonymous user as user #2");
        assertFalse(servletSrc.contains("datnguyen632009@gmail.com"), "Must NOT hardcode sample customer email");
        assertFalse(servletSrc.contains("048209002281"), "Must NOT hardcode sample CCCD/MST");
        assertFalse(servletSrc.contains("\"KH00002\""), "Must NOT hardcode sample customer ID KH00002");

        BaoHanhSanPham existing = new BaoHanhSanPham(10, "YNEX0001", 101, 10, 1, "Yonex Astrox 99 Pro", 12);
        existing.setMaPhieuBaoHanh("BH000001");
        existing.setHoTenKhachHang("Owner Secret Name");
        existing.setSoDienThoai("0988777666");

        BaoHanhSanPhamDAO stubWarrantyDao = new BaoHanhSanPhamDAO() {
            @Override
            public BaoHanhSanPham findWarrantyBySerialOrOrder(String query, Integer userId) {
                return "YNEX0001".equalsIgnoreCase(query) ? existing : null;
            }
        };
        CustomerWarrantyServlet servlet = new CustomerWarrantyServlet(stubWarrantyDao, new OrderDAO(), new ThongBaoDAO());

        // 1. Anonymous lookup request -> no user set in session, PII fields empty
        HttpSession anonSession = createSessionProxy();
        ResponseCapture anonRes = createResponseProxy();
        HttpServletRequest anonReq = createRequestProxy(
                "GET", "/warranty/lookup-api", anonSession,
                Map.of("action", "lookup", "query", "YNEX0001"));
        invokeServlet(servlet, "doGet", anonReq, anonRes.proxy);

        assertNull(anonSession.getAttribute("user"), "Anonymous lookup must NOT inject user into session");
        String anonJson = anonRes.body.toString();
        assertTrue(anonJson.contains("\"found\":true"));
        assertTrue(anonJson.contains("Yonex Astrox 99 Pro"));
        assertTrue(anonJson.contains("\"emailKhachHang\":\"\""), "Anonymous lookup must mask emailKhachHang");
        assertFalse(anonJson.contains("Owner Secret Name"), "Anonymous lookup must NOT leak owner name");
        assertFalse(anonJson.contains("0988777666"), "Anonymous lookup must NOT leak owner phone");

        // 2. Owner lookup request -> PII populated properly
        HttpSession ownerSession = createSessionProxy();
        NguoiDung owner = new NguoiDung();
        owner.setMaNguoiDung(10);
        owner.setVaiTro("Customer");
        owner.setEmail("owner@badminton.com");
        ownerSession.setAttribute("user", owner);

        ResponseCapture ownerRes = createResponseProxy();
        HttpServletRequest ownerReq = createRequestProxy(
                "GET", "/warranty/lookup-api", ownerSession,
                Map.of("action", "lookup", "query", "YNEX0001"));
        invokeServlet(servlet, "doGet", ownerReq, ownerRes.proxy);
        String ownerJson = ownerRes.body.toString();
        assertTrue(ownerJson.contains("Owner Secret Name"));
        assertTrue(ownerJson.contains("0988777666"));
    }

    @Test
    @DisplayName("WRT-SEC-02: doPost enforces login, CSRF, and prevents cross-user IDOR on existing serials & orders")
    void testWarrantyClaimPostAuthAndAntiIdor() throws Exception {
        AtomicBoolean updatedCalled = new AtomicBoolean(false);
        AtomicBoolean createdCalled = new AtomicBoolean(false);

        BaoHanhSanPham victimWarranty = new BaoHanhSanPham(77, "VICT0077", 500, 10, 2, "Victor Thruster", 12);
        BaoHanhSanPhamDAO stubWarrantyDao = new BaoHanhSanPhamDAO() {
            @Override
            public BaoHanhSanPham getWarrantyBySerial(String serial) {
                return "VICT0077".equalsIgnoreCase(serial) ? victimWarranty : null;
            }

            @Override
            public boolean updateWarrantyClaim(int id, String status, String lyDoBaoHanh, String assessment) {
                updatedCalled.set(true);
                return true;
            }

            @Override
            public boolean createWarranty(BaoHanhSanPham w) {
                createdCalled.set(true);
                return true;
            }
        };
        OrderDAO stubOrderDao = new OrderDAO() {
            @Override
            public DonHang getOrderById(int orderId) {
                if (orderId == 500) {
                    DonHang d = new DonHang();
                    d.setMaDonHang(500);
                    d.setMaNguoiDung(10); // Owned by victim user #10
                    return d;
                }
                return null;
            }
        };
        ThongBaoDAO stubNotifyDao = new ThongBaoDAO() {
            @Override
            public boolean insertNotification(ThongBao tb) {
                return true;
            }
        };

        CustomerWarrantyServlet servlet = new CustomerWarrantyServlet(stubWarrantyDao, stubOrderDao, stubNotifyDao);

        // 1. Unauthenticated POST redirects to /login
        HttpSession guestSession = createSessionProxy();
        ResponseCapture guestRes = createResponseProxy();
        HttpServletRequest guestPost = createRequestProxy(
                "POST", "/warranty/claim", guestSession,
                Map.of("serialVot", "VICT0077", "lyDoBaoHanh", "Nut khung", "csrfToken", "tok"));
        invokeServlet(servlet, "doPost", guestPost, guestRes.proxy);
        assertEquals("/login", guestRes.redirectLocation);
        assertFalse(updatedCalled.get());

        // 2. Attacker (user #99) claiming victim serial VICT0077 -> 403 Forbidden
        HttpSession attackerSession = createSessionProxy();
        NguoiDung attacker = new NguoiDung();
        attacker.setMaNguoiDung(99);
        attacker.setVaiTro("Customer");
        attackerSession.setAttribute("user", attacker);
        attackerSession.setAttribute("csrfToken", "csrf-attacker");

        ResponseCapture idorSerialRes = createResponseProxy();
        HttpServletRequest idorSerialPost = createRequestProxy(
                "POST", "/warranty/claim", attackerSession,
                Map.of("serialVot", "VICT0077", "lyDoBaoHanh", "Claim hijack", "csrfToken", "csrf-attacker"));
        invokeServlet(servlet, "doPost", idorSerialPost, idorSerialRes.proxy);
        assertEquals(HttpServletResponse.SC_FORBIDDEN, idorSerialRes.errorStatus,
                "Non-owner claiming another customer's serial must receive 403");
        assertFalse(updatedCalled.get(), "Victim warranty must NEVER be mutated on IDOR attempt");

        // 3. Attacker claiming new serial tied to victim order #500 -> 403 Forbidden
        ResponseCapture idorOrderRes = createResponseProxy();
        HttpServletRequest idorOrderPost = createRequestProxy(
                "POST", "/warranty/claim", attackerSession,
                Map.of("serialVot", "VICT9999", "maDonHang", "500", "lyDoBaoHanh", "Hijack order", "csrfToken", "csrf-attacker"));
        invokeServlet(servlet, "doPost", idorOrderPost, idorOrderRes.proxy);
        assertEquals(HttpServletResponse.SC_FORBIDDEN, idorOrderRes.errorStatus,
                "Non-owner claiming another customer's order must receive 403");
        assertFalse(createdCalled.get());

        // 4. Genuine owner (user #10) submitting claim succeeds cleanly
        HttpSession ownerSession = createSessionProxy();
        NguoiDung owner = new NguoiDung();
        owner.setMaNguoiDung(10);
        owner.setVaiTro("Customer");
        ownerSession.setAttribute("user", owner);
        ownerSession.setAttribute("csrfToken", "csrf-owner");

        ResponseCapture ownerRes = createResponseProxy();
        HttpServletRequest ownerPost = createRequestProxy(
                "POST", "/warranty/claim", ownerSession,
                Map.of("serialVot", "VICT0077", "lyDoBaoHanh", "Nut khung do loi NSX", "csrfToken", "csrf-owner"));
        invokeServlet(servlet, "doPost", ownerPost, ownerRes.proxy);
        assertTrue(updatedCalled.get(), "Legitimate warranty owner must be allowed to submit claim");
    }

    @Test
    @DisplayName("WRT-CONC-01: BaoHanhSanPhamDAO uses static SERIAL_LOCK + SQL UPDLOCK/HOLDLOCK and guards synthetic order lookup")
    void testDaoStaticLockAndConcurrentSerialGeneration() throws Exception {
        Field lockField = BaoHanhSanPhamDAO.class.getDeclaredField("SERIAL_LOCK");
        assertTrue(Modifier.isStatic(lockField.getModifiers()), "SERIAL_LOCK must be static across all DAO instances");
        assertTrue(Modifier.isFinal(lockField.getModifiers()), "SERIAL_LOCK must be final");

        String daoSrc = Files.readString(
                Paths.get("src/main/java/com/javaweb/dao/BaoHanhSanPhamDAO.java"),
                StandardCharsets.UTF_8);
        assertTrue(daoSrc.contains("WITH (UPDLOCK, HOLDLOCK)"),
                "Serial and warranty code generators must lock sequence rows in SQL Server");
        assertTrue(daoSrc.contains("orderExistsInDatabase(orderId)"),
                "findWarrantyBySerialOrOrder must verify DON_HANG exists before auto-creating warranties");

        // Concurrent test across separate DAO instances sharing a mock Connection counter
        AtomicInteger nextSerialSeq = new AtomicInteger(1);
        Set<String> observedSql = ConcurrentHashMap.newKeySet();
        Connection mockConn = (Connection) Proxy.newProxyInstance(
                Connection.class.getClassLoader(),
                new Class<?>[]{Connection.class},
                (p, m, a) -> {
                    if ("prepareStatement".equals(m.getName())) {
                        String sql = (String) a[0];
                        observedSql.add(sql);
                        return (PreparedStatement) Proxy.newProxyInstance(
                                PreparedStatement.class.getClassLoader(),
                                new Class<?>[]{PreparedStatement.class},
                                (psProxy, psMethod, psArgs) -> {
                                    if ("executeQuery".equals(psMethod.getName())) {
                                        int val = nextSerialSeq.getAndIncrement();
                                        return (ResultSet) Proxy.newProxyInstance(
                                                ResultSet.class.getClassLoader(),
                                                new Class<?>[]{ResultSet.class},
                                                (rsProxy, rsMethod, rsArgs) -> {
                                                    if ("next".equals(rsMethod.getName())) return true;
                                                    if ("getInt".equals(rsMethod.getName())) return val;
                                                    return null;
                                                });
                                    }
                                    return null;
                                });
                    }
                    return null;
                });

        int threads = 24;
        ExecutorService pool = Executors.newFixedThreadPool(8);
        CountDownLatch start = new CountDownLatch(1);
        CountDownLatch done = new CountDownLatch(threads);
        Set<String> generatedSerials = ConcurrentHashMap.newKeySet();

        for (int i = 0; i < threads; i++) {
            pool.submit(() -> {
                try {
                    start.await();
                    BaoHanhSanPhamDAO daoInstance = new BaoHanhSanPhamDAO();
                    String serial = daoInstance.generateNextLaserSerial(mockConn, "Yonex", "Astrox 99");
                    generatedSerials.add(serial);
                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();
                } finally {
                    done.countDown();
                }
            });
        }
        start.countDown();
        done.await();
        pool.shutdown();

        assertEquals(threads, generatedSerials.size(),
                "Concurrent calls across distinct DAO instances must produce 100% unique sequential serials");
        assertTrue(observedSql.stream().anyMatch(s -> s.contains("WITH (UPDLOCK, HOLDLOCK)")));
    }

    private static void invokeServlet(HttpServlet servlet, String methodName,
                                      HttpServletRequest req, HttpServletResponse res) throws Exception {
        Method m = HttpServlet.class.getDeclaredMethod(methodName, HttpServletRequest.class, HttpServletResponse.class);
        m.setAccessible(true);
        m.invoke(servlet, req, res);
    }

    private static HttpSession createSessionProxy() {
        Map<String, Object> attrs = new HashMap<>();
        return (HttpSession) Proxy.newProxyInstance(
                HttpSession.class.getClassLoader(),
                new Class<?>[]{HttpSession.class},
                (proxy, method, args) -> switch (method.getName()) {
                    case "getAttribute" -> attrs.get(args[0]);
                    case "setAttribute" -> { attrs.put((String) args[0], args[1]); yield null; }
                    case "removeAttribute" -> { attrs.remove(args[0]); yield null; }
                    default -> null;
                });
    }

    private static HttpServletRequest createRequestProxy(
            String httpMethod, String servletPath, HttpSession session, Map<String, String> params) {
        Map<String, Object> attrs = new HashMap<>();
        return (HttpServletRequest) Proxy.newProxyInstance(
                HttpServletRequest.class.getClassLoader(),
                new Class<?>[]{HttpServletRequest.class},
                (proxy, method, args) -> switch (method.getName()) {
                    case "getMethod" -> httpMethod;
                    case "getServletPath" -> servletPath;
                    case "getContextPath" -> "";
                    case "getParameter" -> params.get(args[0]);
                    case "getSession" -> {
                        if (args != null && args.length == 1 && Boolean.FALSE.equals(args[0])) {
                            yield session;
                        }
                        yield session != null ? session : createSessionProxy();
                    }
                    case "getAttribute" -> attrs.get(args[0]);
                    case "setAttribute" -> { attrs.put((String) args[0], args[1]); yield null; }
                    case "getRequestDispatcher" -> (RequestDispatcher) Proxy.newProxyInstance(
                            RequestDispatcher.class.getClassLoader(),
                            new Class<?>[]{RequestDispatcher.class},
                            (p, m, a) -> null);
                    default -> null;
                });
    }

    private static final class ResponseCapture {
        HttpServletResponse proxy;
        int errorStatus = 0;
        String redirectLocation;
        final StringWriter body = new StringWriter();
    }

    private static ResponseCapture createResponseProxy() {
        ResponseCapture capture = new ResponseCapture();
        PrintWriter writer = new PrintWriter(capture.body, true);
        capture.proxy = (HttpServletResponse) Proxy.newProxyInstance(
                HttpServletResponse.class.getClassLoader(),
                new Class<?>[]{HttpServletResponse.class},
                (proxy, method, args) -> switch (method.getName()) {
                    case "sendError" -> { capture.errorStatus = (Integer) args[0]; yield null; }
                    case "sendRedirect" -> { capture.redirectLocation = (String) args[0]; yield null; }
                    case "getWriter" -> writer;
                    default -> null;
                });
        return capture;
    }
}
