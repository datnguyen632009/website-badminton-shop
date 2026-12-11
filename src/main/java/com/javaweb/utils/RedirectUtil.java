package com.javaweb.utils;

/**
 * Tiện ích phòng chống lỗ hổng Open Redirect (CWE-601).
 * Đảm bảo mọi URL chuyển hướng đều thuộc phạm vi ứng dụng nội bộ an toàn.
 */
public class RedirectUtil {

    /**
     * Làm sạch URL chuyển hướng sử dụng HttpServletRequest để tự động lấy contextPath.
     */
    public static String sanitize(jakarta.servlet.http.HttpServletRequest request, String targetUrl, String defaultUrl) {
        String contextPath = (request != null) ? request.getContextPath() : "";
        String fallback = (defaultUrl != null && !defaultUrl.startsWith(contextPath)) ? (contextPath + defaultUrl) : defaultUrl;
        return sanitize(targetUrl, contextPath, fallback);
    }

    /**
     * Làm sạch URL chuyển hướng.
     *
     * @param targetUrl URL được yêu cầu chuyển hướng từ client
     * @param contextPath Đường dẫn context của ứng dụng (request.getContextPath())
     * @param defaultUrl URL dự phòng an toàn nếu targetUrl không hợp lệ
     * @return URL an toàn để sử dụng với response.sendRedirect()
     */
    public static String sanitize(String targetUrl, String contextPath, String defaultUrl) {
        if (targetUrl == null || targetUrl.trim().isEmpty()) {
            return defaultUrl;
        }

        String url = targetUrl.trim();

        // Chặn ký tự điều khiển / CRLF / null-byte
        for (int i = 0; i < url.length(); i++) {
            char ch = url.charAt(i);
            if (ch < 0x20 || ch == 0x7F) {
                return defaultUrl;
            }
        }

        // Chặn mọi URI scheme (http:, https:, javascript:, data:, vbscript:, custom:...)
        if (url.contains("://") || url.matches("(?i)^[a-z][a-z0-9+.-]*:.*")) {
            return defaultUrl;
        }

        // Chặn protocol-relative URLs (//example.com) và backslash (\)
        if (url.startsWith("//") || url.contains("\\")) {
            return defaultUrl;
        }

        // Nếu có contextPath, kiểm tra xem có bắt đầu bằng contextPath hay không
        if (contextPath != null && !contextPath.isEmpty()) {
            if (url.startsWith(contextPath + "/")) {
                return url;
            }
            if (url.equals(contextPath)) {
                return contextPath + "/home";
            }
        }

        // Cho phép đường dẫn tương đối nội bộ bắt đầu bằng / nhưng không phải //
        if (url.startsWith("/") && !url.startsWith("//")) {
            // Đảm bảo có prefix contextPath nếu cần
            if (contextPath != null && !contextPath.isEmpty() && !url.startsWith(contextPath)) {
                return contextPath + url;
            }
            return url;
        }

        return defaultUrl;
    }
}
