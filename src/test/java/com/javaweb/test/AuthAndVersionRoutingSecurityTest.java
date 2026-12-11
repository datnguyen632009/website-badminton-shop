package com.javaweb.test;

import com.javaweb.filter.AuthFilter;
import com.javaweb.filter.CSRFFilter;
import com.javaweb.model.NguoiDung;
import com.javaweb.servlet.AdminCategoryServlet;
import com.javaweb.servlet.AdminInvoiceServlet;
import com.javaweb.servlet.AdminOrderServlet;
import com.javaweb.servlet.AdminProductServlet;
import com.javaweb.servlet.AdminStringingServlet;
import com.javaweb.servlet.AdminWarrantyServlet;
import com.javaweb.servlet.ProfileServlet;
import jakarta.servlet.DispatcherType;
import jakarta.servlet.ServletContext;
import jakarta.servlet.annotation.WebFilter;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.io.ByteArrayInputStream;
import java.io.PrintWriter;
import java.io.StringWriter;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.lang.reflect.Proxy;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.atomic.AtomicBoolean;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Offline unit & security behavioral tests covering Filter DispatcherType bindings,
 * VersionRoutingFilter forward bypass prevention, RBAC across admin servlets,
 * and strict CSRF validation on admin & profile multipart endpoints.
 */
@DisplayName("Auth, Version Routing Forward & CSRF Hardening Suite")
public class AuthAndVersionRoutingSecurityTest {

    @Test
    @DisplayName("SEC-FWD-01: AuthFilter and CSRFFilter subscribe to both REQUEST and FORWARD dispatchers")
    void testFilterDispatcherTypesIncludeForward() {
        WebFilter authMeta = AuthFilter.class.getAnnotation(WebFilter.class);
        assertNotNull(authMeta, "AuthFilter must declare @WebFilter");
        List<DispatcherType> authDispatchers = Arrays.asList(authMeta.dispatcherTypes());
        assertTrue(authDispatchers.contains(DispatcherType.REQUEST), "AuthFilter must include DispatcherType.REQUEST");
        assertTrue(authDispatchers.contains(DispatcherType.FORWARD), "AuthFilter must include DispatcherType.FORWARD");

        WebFilter csrfMeta = CSRFFilter.class.getAnnotation(WebFilter.class);
        assertNotNull(csrfMeta, "CSRFFilter must declare @WebFilter");
        List<DispatcherType> csrfDispatchers = Arrays.asList(csrfMeta.dispatcherTypes());
        assertTrue(csrfDispatchers.contains(DispatcherType.REQUEST), "CSRFFilter must include DispatcherType.REQUEST");
        assertTrue(csrfDispatchers.contains(DispatcherType.FORWARD), "CSRFFilter must include DispatcherType.FORWARD");
    }

    @Test
    @DisplayName("SEC-FWD-02: AuthFilter blocks unauthenticated and Customer roles on forwarded /admin/* requests")
    void testAuthFilterBlocksForwardBypassForNonAdmin() throws Exception {
        AuthFilter filter = new AuthFilter();

        // Arrange: unauthenticated FORWARD request to /admin/users (simulating /v1/admin/users forward)
        HttpSession emptySession = createSessionProxy();
        ResponseCapture unauthRes = createResponseProxy();
        AtomicBoolean chainCalledUnauth = new AtomicBoolean(false);
        HttpServletRequest unauthReq = createRequestProxy(
                "GET", "", "/admin/users", DispatcherType.FORWARD, emptySession,
                Collections.emptyMap(), Collections.emptyMap(), null);

        // Act
        filter.doFilter(unauthReq, unauthRes.proxy, (req, res) -> chainCalledUnauth.set(true));

        // Assert
        assertFalse(chainCalledUnauth.get(), "Unauthenticated forward to /admin/* must never invoke FilterChain");
        assertNotNull(unauthRes.redirectLocation, "Unauthenticated user must receive login redirect");
        assertTrue(unauthRes.redirectLocation.startsWith("/login"),
                "Unauthenticated user must be redirected to /login (got: " + unauthRes.redirectLocation + ")");

        // Arrange: Customer FORWARD request to /admin/orders
        HttpSession custSession = createSessionProxy();
        custSession.setAttribute("user", createUser(2, "Customer"));
        ResponseCapture custRes = createResponseProxy();
        AtomicBoolean chainCalledCust = new AtomicBoolean(false);
        HttpServletRequest custReq = createRequestProxy(
                "GET", "", "/admin/orders", DispatcherType.FORWARD, custSession,
                Collections.emptyMap(), Collections.emptyMap(), null);

        // Act
        filter.doFilter(custReq, custRes.proxy, (req, res) -> chainCalledCust.set(true));

        // Assert
        assertFalse(chainCalledCust.get(), "Customer forward to /admin/* must be blocked");
        assertTrue("/home".equals(custRes.redirectLocation)
                        || custReq.getAttribute("_forwardedTo") != null
                        || custRes.status == HttpServletResponse.SC_FORBIDDEN
                        || custRes.errorStatus == HttpServletResponse.SC_FORBIDDEN,
                "Non-admin user must be redirected or forwarded away from /admin/*");

        // Arrange: Admin FORWARD request to /admin/orders
        HttpSession adminSession = createSessionProxy();
        adminSession.setAttribute("user", createUser(1, "Admin"));
        ResponseCapture adminRes = createResponseProxy();
        AtomicBoolean chainCalledAdmin = new AtomicBoolean(false);
        HttpServletRequest adminReq = createRequestProxy(
                "GET", "", "/admin/orders", DispatcherType.FORWARD, adminSession,
                Collections.emptyMap(), Collections.emptyMap(), null);

        // Act
        filter.doFilter(adminReq, adminRes.proxy, (req, res) -> chainCalledAdmin.set(true));

        // Assert
        assertTrue(chainCalledAdmin.get(), "Admin user must pass forwarded /admin/* filter");
    }

    @Test
    @DisplayName("SEC-CSRF-01: CSRFFilter exempts Copilot paths, blocks non-multipart updateAvatar bypass, and permits JSP forwards")
    void testCsrfFilterRules() throws Exception {
        Field field = CSRFFilter.class.getDeclaredField("PUBLIC_POST_PATHS");
        field.setAccessible(true);
        @SuppressWarnings("unchecked")
        Set<String> publicPaths = (Set<String>) field.get(null);
        assertTrue(publicPaths.contains("/api/ai-copilot"));
        assertTrue(publicPaths.contains("/api/copilot/chat"));
        assertFalse(publicPaths.contains("/register"));

        CSRFFilter filter = new CSRFFilter();

        // Non-multipart POST to /profile?action=updateAvatar without CSRF token MUST fail 403
        HttpSession session = createSessionProxy();
        session.setAttribute("csrfToken", "expected-token-123");
        ResponseCapture resBypassAttempt = createResponseProxy();
        AtomicBoolean chainPassed = new AtomicBoolean(false);
        HttpServletRequest nonMultipartAvatarReq = createRequestProxy(
                "POST", "", "/profile", DispatcherType.REQUEST, session,
                Map.of("action", "updateAvatar"), Collections.emptyMap(), "application/x-www-form-urlencoded");
        filter.doFilter(nonMultipartAvatarReq, resBypassAttempt.proxy, (req, res) -> chainPassed.set(true));
        assertFalse(chainPassed.get(), "Non-multipart updateAvatar POST without CSRF must be blocked");
        assertEquals(HttpServletResponse.SC_FORBIDDEN, resBypassAttempt.errorStatus);

        // Internal JSP view FORWARD after servlet validation must NOT be double-blocked
        ResponseCapture resJspFwd = createResponseProxy();
        AtomicBoolean jspFwdPassed = new AtomicBoolean(false);
        HttpServletRequest jspFwdReq = createRequestProxy(
                "POST", "", "/views/client/login_v1.jsp", DispatcherType.FORWARD, session,
                Collections.emptyMap(), Collections.emptyMap(), null);
        filter.doFilter(jspFwdReq, resJspFwd.proxy, (req, res) -> jspFwdPassed.set(true));
        assertTrue(jspFwdPassed.get(), "Internal /views/* JSP forward during POST must pass cleanly");
    }

    @Test
    @DisplayName("SEC-RBAC-01: Admin servlets reject Customer role and invalid CSRF tokens on doGet/doPost")
    void testAdminServletsRbacAndCsrf() throws Exception {
        HttpServlet[] servlets = {
                new AdminOrderServlet(),
                new AdminProductServlet(),
                new AdminCategoryServlet(),
                new AdminWarrantyServlet(),
                new AdminStringingServlet(),
                new AdminInvoiceServlet()
        };

        for (HttpServlet servlet : servlets) {
            // 1. Customer POST must be rejected (403) even with valid CSRF token
            HttpSession custSession = createSessionProxy();
            custSession.setAttribute("user", createUser(2, "Customer"));
            custSession.setAttribute("csrfToken", "valid-tok");
            ResponseCapture custRes = createResponseProxy();
            HttpServletRequest custPost = createRequestProxy(
                    "POST", "", "/admin/test", DispatcherType.REQUEST, custSession,
                    Map.of("csrfToken", "valid-tok"), Map.of("X-Requested-With", "XMLHttpRequest"), null);
            invokeServletMethod(servlet, "doPost", custPost, custRes.proxy);
            assertTrue(custRes.status == HttpServletResponse.SC_FORBIDDEN
                            || custRes.errorStatus == HttpServletResponse.SC_FORBIDDEN
                            || "/login".equals(custRes.redirectLocation),
                    servlet.getClass().getSimpleName() + " must block Customer POST");

            // 2. Admin POST with missing/invalid CSRF token must be rejected 403
            HttpSession adminSession = createSessionProxy();
            adminSession.setAttribute("user", createUser(1, "Admin"));
            adminSession.setAttribute("csrfToken", "admin-secret-token");
            ResponseCapture adminBadCsrfRes = createResponseProxy();
            HttpServletRequest badCsrfPost = createRequestProxy(
                    "POST", "", "/admin/test", DispatcherType.REQUEST, adminSession,
                    Map.of("csrfToken", "wrong-token"), Map.of("X-Requested-With", "XMLHttpRequest"), null);
            invokeServletMethod(servlet, "doPost", badCsrfPost, adminBadCsrfRes.proxy);
            assertTrue(adminBadCsrfRes.status == HttpServletResponse.SC_FORBIDDEN
                            || adminBadCsrfRes.errorStatus == HttpServletResponse.SC_FORBIDDEN,
                    servlet.getClass().getSimpleName() + " must return 403 for invalid CSRF token");
        }
    }

    @Test
    @DisplayName("SEC-CSRF-02: ProfileServlet strictly rejects missing CSRF even when multipart avatar is uploaded")
    void testProfileServletRejectsMultipartWithoutCsrf() throws Exception {
        ProfileServlet servlet = new ProfileServlet();
        HttpSession session = createSessionProxy();
        session.setAttribute("user", createUser(2, "Customer"));
        session.setAttribute("csrfToken", "profile-real-csrf");

        ResponseCapture res = createResponseProxy();
        HttpServletRequest req = createRequestProxy(
                "POST", "", "/profile", DispatcherType.REQUEST, session,
                Map.of("action", "updateAvatar"), Collections.emptyMap(), "multipart/form-data; boundary=123");

        invokeServletMethod(servlet, "doPost", req, res.proxy);
        assertEquals(HttpServletResponse.SC_FORBIDDEN, res.errorStatus,
                "ProfileServlet must reject missing CSRF token even on avatar upload");
    }

    private static void invokeServletMethod(HttpServlet servlet, String methodName,
                                            HttpServletRequest req, HttpServletResponse res) throws Exception {
        Method m = HttpServlet.class.getDeclaredMethod(methodName, HttpServletRequest.class, HttpServletResponse.class);
        m.setAccessible(true);
        m.invoke(servlet, req, res);
    }

    private static NguoiDung createUser(int id, String role) {
        NguoiDung u = new NguoiDung();
        u.setMaNguoiDung(id);
        u.setVaiTro(role);
        u.setEmail(role.toLowerCase() + id + "@badminton.com");
        u.setHoTen("User " + id);
        return u;
    }

    private static HttpSession createSessionProxy() {
        Map<String, Object> attrs = new HashMap<>();
        return (HttpSession) Proxy.newProxyInstance(
                HttpSession.class.getClassLoader(),
                new Class<?>[]{HttpSession.class},
                (proxy, method, args) -> {
                    return switch (method.getName()) {
                        case "getAttribute" -> attrs.get(args[0]);
                        case "setAttribute" -> {
                            attrs.put((String) args[0], args[1]);
                            yield null;
                        }
                        case "removeAttribute" -> {
                            attrs.remove(args[0]);
                            yield null;
                        }
                        case "getId" -> "test-session-id";
                        default -> null;
                    };
                });
    }

    private static HttpServletRequest createRequestProxy(
            String httpMethod, String contextPath, String servletPath, DispatcherType dispatcherType,
            HttpSession session, Map<String, String> params, Map<String, String> headers, String contentType) {
        Map<String, Object> attributes = new HashMap<>();
        return (HttpServletRequest) Proxy.newProxyInstance(
                HttpServletRequest.class.getClassLoader(),
                new Class<?>[]{HttpServletRequest.class},
                (proxy, method, args) -> {
                    return switch (method.getName()) {
                        case "getMethod" -> httpMethod;
                        case "getContextPath" -> contextPath;
                        case "getServletPath" -> servletPath;
                        case "getRequestURI" -> contextPath + servletPath;
                        case "getDispatcherType" -> dispatcherType;
                        case "getContentType" -> contentType;
                        case "getQueryString" -> "updateAvatar".equals(params.get("action")) ? "action=updateAvatar" : null;
                        case "getParameter" -> params.get(args[0]);
                        case "getHeader" -> headers.entrySet().stream()
                                .filter(e -> e.getKey().equalsIgnoreCase((String) args[0]))
                                .map(Map.Entry::getValue)
                                .findFirst().orElse(null);
                        case "getSession" -> {
                            if (args != null && args.length == 1 && Boolean.FALSE.equals(args[0])) {
                                yield session;
                            }
                            yield session != null ? session : createSessionProxy();
                        }
                        case "getAttribute" -> attributes.get(args[0]);
                        case "setAttribute" -> {
                            attributes.put((String) args[0], args[1]);
                            yield null;
                        }
                        case "getRequestDispatcher" -> {
                            attributes.put("_forwardedTo", args[0]);
                            yield (jakarta.servlet.RequestDispatcher) Proxy.newProxyInstance(
                                    jakarta.servlet.RequestDispatcher.class.getClassLoader(),
                                    new Class<?>[]{jakarta.servlet.RequestDispatcher.class},
                                    (p, m, a) -> null);
                        }
                        case "getPart" -> {
                            if ("avatar".equals(args[0]) && contentType != null && contentType.startsWith("multipart/")) {
                                yield createDummyPart();
                            }
                            yield null;
                        }
                        case "getServletContext" -> Proxy.newProxyInstance(
                                ServletContext.class.getClassLoader(),
                                new Class<?>[]{ServletContext.class},
                                (p, m, a) -> "");
                        default -> null;
                    };
                });
    }

    private static jakarta.servlet.http.Part createDummyPart() {
        byte[] data = "fake-png".getBytes(StandardCharsets.UTF_8);
        return (jakarta.servlet.http.Part) Proxy.newProxyInstance(
                jakarta.servlet.http.Part.class.getClassLoader(),
                new Class<?>[]{jakarta.servlet.http.Part.class},
                (proxy, method, args) -> {
                    return switch (method.getName()) {
                        case "getSize" -> (long) data.length;
                        case "getSubmittedFileName" -> "avatar.png";
                        case "getContentType" -> "image/png";
                        case "getInputStream" -> new ByteArrayInputStream(data);
                        default -> null;
                    };
                });
    }

    private static final class ResponseCapture {
        HttpServletResponse proxy;
        int status = 200;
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
                (proxy, method, args) -> {
                    return switch (method.getName()) {
                        case "setStatus" -> {
                            capture.status = (Integer) args[0];
                            yield null;
                        }
                        case "sendError" -> {
                            capture.errorStatus = (Integer) args[0];
                            yield null;
                        }
                        case "sendRedirect" -> {
                            capture.redirectLocation = (String) args[0];
                            yield null;
                        }
                        case "getWriter" -> writer;
                        case "isCommitted" -> false;
                        default -> null;
                    };
                });
        return capture;
    }
}
