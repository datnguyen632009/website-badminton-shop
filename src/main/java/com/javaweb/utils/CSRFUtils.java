package com.javaweb.utils;

import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpSession;
import java.security.SecureRandom;
import java.util.Base64;

public class CSRFUtils {

    public static final String CSRF_TOKEN_SESSION_ATTR = "csrfToken";
    public static final String CSRF_TOKEN_REQ_PARAM = "csrfToken";

    public static String generateRawToken() {
        SecureRandom random = new SecureRandom();
        byte[] bytes = new byte[32];
        random.nextBytes(bytes);
        return Base64.getUrlEncoder().withoutPadding().encodeToString(bytes);
    }

    public static String generateToken(HttpSession session) {
        if (session == null) {
            return generateRawToken();
        }
        String token = (String) session.getAttribute(CSRF_TOKEN_SESSION_ATTR);
        if (token == null) {
            token = generateRawToken();
            session.setAttribute(CSRF_TOKEN_SESSION_ATTR, token);
        }
        return token;
    }

    public static String getToken(HttpSession session) {
        return generateToken(session);
    }

    public static String getToken(HttpServletRequest request) {
        if (request == null) return generateRawToken();
        return generateToken(request.getSession(true));
    }

    public static String rotateToken(HttpSession session) {
        String token = generateRawToken();
        if (session != null) {
            session.setAttribute(CSRF_TOKEN_SESSION_ATTR, token);
        }
        return token;
    }

    /**
     * Trích xuất CSRF token từ body/parameter, header X-CSRF-TOKEN hoặc multipart Part (bỏ qua query string).
     */
    public static String extractToken(HttpServletRequest request) {
        if (request == null) {
            return null;
        }
        String headerToken = request.getHeader("X-CSRF-TOKEN");
        if (headerToken != null && !headerToken.trim().isEmpty()) {
            return headerToken.trim();
        }
        String queryString = request.getQueryString();
        boolean tokenInQuery = queryString != null && queryString.contains(CSRF_TOKEN_REQ_PARAM + "=");
        if (!tokenInQuery) {
            String paramToken = request.getParameter(CSRF_TOKEN_REQ_PARAM);
            if (paramToken != null && !paramToken.trim().isEmpty()) {
                return paramToken.trim();
            }
        }
        String contentType = request.getContentType();
        if (contentType != null && contentType.toLowerCase().startsWith("multipart/")) {
            try {
                jakarta.servlet.http.Part part = request.getPart(CSRF_TOKEN_REQ_PARAM);
                if (part != null) {
                    String partVal = new String(part.getInputStream().readAllBytes(), java.nio.charset.StandardCharsets.UTF_8).trim();
                    if (!partVal.isEmpty()) {
                        return partVal;
                    }
                }
            } catch (Exception ignored) {
            }
        }
        return null;
    }

    public static boolean validateToken(String sessionToken, String requestToken) {
        if (sessionToken == null || requestToken == null) {
            return false;
        }
        return java.security.MessageDigest.isEqual(
                sessionToken.getBytes(java.nio.charset.StandardCharsets.UTF_8),
                requestToken.getBytes(java.nio.charset.StandardCharsets.UTF_8)
        );
    }

    public static boolean validateToken(HttpServletRequest request) {
        if (request == null) {
            return false;
        }
        HttpSession session = request.getSession(false);
        if (session == null) {
            return false;
        }
        String sessionToken = (String) session.getAttribute(CSRF_TOKEN_SESSION_ATTR);
        String requestToken = extractToken(request);
        return validateToken(sessionToken, requestToken);
    }
}
