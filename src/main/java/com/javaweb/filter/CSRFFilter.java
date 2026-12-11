package com.javaweb.filter;

import com.javaweb.utils.CSRFUtils;
import jakarta.servlet.Filter;
import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.ServletRequest;
import jakarta.servlet.ServletResponse;
import jakarta.servlet.annotation.WebFilter;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;
import java.util.Arrays;
import java.util.HashSet;
import java.util.Set;

/**
 * CSRF protection filter.
 * Strategy:
 * 1. For GET requests: ensure a CSRF token is generated and stored in session.
 * 2. For POST/PUT/DELETE requests:
 *    - Public (unauthenticated) endpoints like /login, /register, etc. are
 *      exempt because they have no session yet (no csrfToken in session).
 *    - Authenticated actions MUST pass a valid csrfToken parameter matching
 *      the one stored in session.
 */
@WebFilter(
    filterName = "CSRFFilter",
    urlPatterns = {"/*"},
    dispatcherTypes = {jakarta.servlet.DispatcherType.REQUEST, jakarta.servlet.DispatcherType.FORWARD}
)
public class CSRFFilter implements Filter {

    /**
     * Public POST endpoints that do NOT require session-based CSRF validation.
     * These are either unauthenticated entry-points or safe AJAX endpoints
     * accessible without login.
     */
    private static final Set<String> PUBLIC_POST_PATHS = new HashSet<>(Arrays.asList(
        "/login",
        "/forgot-password",
        "/reset-password",
        "/contact",
        "/newsletter",
        "/invoice/lookup",
        "/api/ai-copilot",
        "/api/copilot/chat"
    ));

    @Override
    public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain)
            throws IOException, ServletException {

        if (!(request instanceof HttpServletRequest httpRequest) || !(response instanceof HttpServletResponse httpResponse)) {
            chain.doFilter(request, response);
            return;
        }

        String method = httpRequest.getMethod();

        // --- GET: ensure CSRF token is in session so forms and AJAX can embed it ---
        if ("GET".equalsIgnoreCase(method)) {
            HttpSession session = httpRequest.getSession(true);
            if (session != null) {
                CSRFUtils.generateToken(session);
            }
        }

        // --- POST / PUT / DELETE: validate CSRF ---
        if ("POST".equalsIgnoreCase(method)
                || "PUT".equalsIgnoreCase(method)
                || "DELETE".equalsIgnoreCase(method)) {

            // Derive canonical path relative to context root (strip query, matrix params, /v1|/v2 prefix)
            String contextPath = httpRequest.getContextPath();
            String requestUri = httpRequest.getRequestURI();
            String path = (contextPath != null && !contextPath.isEmpty() && requestUri.startsWith(contextPath))
                    ? requestUri.substring(contextPath.length())
                    : requestUri;

            int q = path.indexOf('?');
            if (q >= 0) {
                path = path.substring(0, q);
            }
            int semi = path.indexOf(';');
            if (semi >= 0) {
                path = path.substring(0, semi);
            }
            path = path.replaceAll("/{2,}", "/");

            // Skip redundant checks on internal JSP view forwards or requests already validated by CSRFFilter
            if (httpRequest.getDispatcherType() == jakarta.servlet.DispatcherType.FORWARD
                    && (path.startsWith("/views/") || Boolean.TRUE.equals(httpRequest.getAttribute("_csrfVerified")))) {
                chain.doFilter(request, response);
                return;
            }
            httpRequest.setAttribute("_csrfVerified", Boolean.TRUE);

            String canonicalPath = path;
            if (canonicalPath.startsWith("/v1/") || canonicalPath.startsWith("/v2/")) {
                canonicalPath = canonicalPath.substring(3);
            } else if ("/v1".equals(canonicalPath) || "/v2".equals(canonicalPath)) {
                canonicalPath = "/home";
            }

            // --- 1. Exempt known public endpoints ---
            if (PUBLIC_POST_PATHS.contains(canonicalPath)) {
                chain.doFilter(request, response);
                return;
            }

            // --- 2. Authenticated / State-changing endpoints MUST have valid session ---
            HttpSession session = httpRequest.getSession(false);
            if (session == null) {
                if (!httpResponse.isCommitted()) {
                    httpResponse.sendError(HttpServletResponse.SC_FORBIDDEN, "CSRF token validation failed: Missing session");
                }
                return;
            }

            // --- 3. Multipart endpoints handled by @MultipartConfig Servlets (e.g. /profile, /admin/products) ---
            // Strict CSRF validation for multipart requests is enforced inside ProfileServlet & AdminProductServlet.
            String contentType = httpRequest.getContentType();
            boolean isMultipart = contentType != null && contentType.toLowerCase().startsWith("multipart/");
            if (isMultipart && (canonicalPath.equals("/profile") || canonicalPath.startsWith("/profile/")
                    || canonicalPath.equals("/admin/products") || canonicalPath.startsWith("/admin/products/"))) {
                chain.doFilter(request, response);
                return;
            }

            // --- 4. Session has token -> validate it against param or header ---
            String sessionToken = (String) session.getAttribute(CSRFUtils.CSRF_TOKEN_SESSION_ATTR);
            String requestToken = httpRequest.getParameter(CSRFUtils.CSRF_TOKEN_REQ_PARAM);
            if (requestToken == null || requestToken.isEmpty()) {
                requestToken = httpRequest.getHeader("X-CSRF-TOKEN");
            }

            if (!CSRFUtils.validateToken(sessionToken, requestToken)) {
                if (!httpResponse.isCommitted()) {
                    httpResponse.sendError(HttpServletResponse.SC_FORBIDDEN, "CSRF token validation failed");
                }
                return;
            }
        }

        chain.doFilter(request, response);
    }
}
