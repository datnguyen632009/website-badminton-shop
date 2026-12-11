package com.javaweb.test;

import com.javaweb.dao.UserDAO;
import com.javaweb.service.UserService;
import com.javaweb.servlet.LoginServlet;
import jakarta.servlet.RequestDispatcher;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.lang.reflect.Proxy;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashMap;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Security regression tests ensuring /login never exposes demo credentials,
 * plaintext passwords, or reversible password sync hooks in HTML or request attributes.
 */
@DisplayName("Login Security Hardening Tests (No Demo Password Exposure)")
class LoginQuickDemoSyncTest {

    @Test
    @DisplayName("Should never expose demo credentials or quick-fill passwords on /login V1 and V2")
    void shouldNotExposeQuickDemoPasswordsInLoginServletsOrJsps() throws Exception {
        // Arrange
        String servlet = Files.readString(Path.of("src/main/java/com/javaweb/servlet/LoginServlet.java"));
        String loginV1 = Files.readString(Path.of("src/main/webapp/views/client/login_v1.jsp"));
        String loginV2 = Files.readString(Path.of("src/main/webapp/views/client/login_v2.jsp"));

        // Assert Servlet
        assertFalse(servlet.contains("AdminPasswordSyncService"), "LoginServlet must not depend on AdminPasswordSyncService");
        assertFalse(servlet.contains("populateQuickDemoAccounts"), "LoginServlet must not inject quick demo accounts");
        assertFalse(servlet.contains("adminDemoPassword"), "LoginServlet must not set adminDemoPassword");
        assertFalse(servlet.contains("vipDemoPassword"), "LoginServlet must not set vipDemoPassword");

        // Assert V1 & V2 JSPs
        for (String jsp : new String[] { loginV1, loginV2 }) {
            assertFalse(jsp.contains("data-demo-pwd"), "Login JSP must not expose data-demo-pwd attributes");
            assertFalse(jsp.contains("vipDemoPassword"), "Login JSP must not render vipDemoPassword");
            assertFalse(jsp.contains("adminDemoPassword"), "Login JSP must not render adminDemoPassword");
            assertFalse(jsp.contains("Datnguyen2009@"), "Login JSP must not hardcode Datnguyen2009@");
            assertFalse(jsp.contains("admin123"), "Login JSP must not hardcode admin123");
            assertFalse(jsp.contains("fillDemo("), "Login JSP must not define clickable fillDemo credential shortcut");
        }
    }

    @Test
    @DisplayName("Should render login view via two-arg LoginServlet constructor cleanly with no-store headers")
    void shouldConstructLoginServletCleanlyWithoutSyncService() throws Exception {
        // Arrange
        LoginServlet servlet = new LoginServlet(new UserService(), new UserDAO());
        Map<String, String> headers = new HashMap<>();
        HttpServletRequest request = (HttpServletRequest) Proxy.newProxyInstance(
                LoginQuickDemoSyncTest.class.getClassLoader(),
                new Class<?>[] { HttpServletRequest.class },
                (proxy, method, args) -> {
                    if ("getSession".equals(method.getName())) return null;
                    if ("getRequestDispatcher".equals(method.getName())) {
                        return (RequestDispatcher) Proxy.newProxyInstance(
                                LoginQuickDemoSyncTest.class.getClassLoader(),
                                new Class<?>[] { RequestDispatcher.class },
                                (p, m, a) -> null);
                    }
                    return null;
                });
        HttpServletResponse response = (HttpServletResponse) Proxy.newProxyInstance(
                LoginQuickDemoSyncTest.class.getClassLoader(),
                new Class<?>[] { HttpServletResponse.class },
                (proxy, method, args) -> {
                    if ("setHeader".equals(method.getName()) && args != null && args.length == 2) {
                        headers.put((String) args[0], (String) args[1]);
                    }
                    return null;
                });

        // Act
        var forwardMethod = LoginServlet.class.getDeclaredMethod("doGet", HttpServletRequest.class, HttpServletResponse.class);
        forwardMethod.setAccessible(true);
        forwardMethod.invoke(servlet, request, response);

        // Assert
        assertTrue(headers.getOrDefault("Cache-Control", "").contains("no-store"));
        assertNotNull(servlet);
    }
}
