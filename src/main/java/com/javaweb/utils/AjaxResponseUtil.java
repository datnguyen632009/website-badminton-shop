package com.javaweb.utils;

import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.util.Map;

/**
 * Utility chuẩn hóa phát hiện & phản hồi JSON cho các yêu cầu bất đồng bộ (Fetch API / AJAX)
 * theo định dạng envelope thống nhất toàn hệ thống mà vẫn giữ nguyên 100% luồng form POST truyền thống.
 */
public final class AjaxResponseUtil {

    private AjaxResponseUtil() {
    }

    /**
     * Phát hiện yêu cầu được gửi từ Fetch API / XMLHttpRequest.
     */
    public static boolean isAjaxRequest(HttpServletRequest request) {
        if (request == null) {
            return false;
        }
        String requestedWith = request.getHeader("X-Requested-With");
        if ("XMLHttpRequest".equalsIgnoreCase(requestedWith)) {
            return true;
        }
        String accept = request.getHeader("Accept");
        return accept != null && accept.toLowerCase().contains("application/json");
    }

    /**
     * Trả về phản hồi JSON thành công chuẩn: { "success": true, "message": "...", "data": { ... } }.
     */
    public static void writeSuccess(HttpServletResponse response, String message, Map<String, Object> data) throws IOException {
        response.setStatus(HttpServletResponse.SC_OK);
        response.setContentType("application/json;charset=UTF-8");
        response.setCharacterEncoding("UTF-8");
        StringBuilder sb = new StringBuilder();
        sb.append("{\"success\":true,\"message\":\"")
          .append(escapeJson(message != null ? message : "Thao tác thành công!"))
          .append("\",\"data\":");
        appendMap(sb, data);
        sb.append('}');
        response.getWriter().write(sb.toString());
    }

    /**
     * Trả về phản hồi JSON lỗi chuẩn: { "success": false, "error": { "code": "...", "message": "..." } }.
     */
    public static void writeError(HttpServletResponse response, int httpStatus, String code, String message) throws IOException {
        response.setStatus(httpStatus);
        response.setContentType("application/json;charset=UTF-8");
        response.setCharacterEncoding("UTF-8");
        String safeCode = escapeJson(code != null && !code.isEmpty() ? code : "REQUEST_ERROR");
        String safeMsg = escapeJson(message != null && !message.isEmpty() ? message : "Yêu cầu không thể xử lý.");
        response.getWriter().write(
            "{\"success\":false,\"error\":{\"code\":\"" + safeCode + "\",\"message\":\"" + safeMsg + "\"}}"
        );
    }

    private static void appendMap(StringBuilder sb, Map<String, Object> data) {
        sb.append('{');
        if (data != null && !data.isEmpty()) {
            boolean first = true;
            for (Map.Entry<String, Object> entry : data.entrySet()) {
                if (entry.getKey() == null) {
                    continue;
                }
                if (!first) {
                    sb.append(',');
                }
                first = false;
                sb.append('"').append(escapeJson(entry.getKey())).append("\":");
                appendValue(sb, entry.getValue());
            }
        }
        sb.append('}');
    }

    private static void appendValue(StringBuilder sb, Object value) {
        if (value == null) {
            sb.append("null");
        } else if (value instanceof Number || value instanceof Boolean) {
            sb.append(value.toString());
        } else {
            sb.append('"').append(escapeJson(value.toString())).append('"');
        }
    }

    public static String escapeJson(String input) {
        if (input == null) {
            return "";
        }
        StringBuilder out = new StringBuilder(input.length() + 16);
        for (int i = 0; i < input.length(); i++) {
            char c = input.charAt(i);
            switch (c) {
                case '"':  out.append("\\\""); break;
                case '\\': out.append("\\\\"); break;
                case '\b': out.append("\\b"); break;
                case '\f': out.append("\\f"); break;
                case '\n': out.append("\\n"); break;
                case '\r': out.append("\\r"); break;
                case '\t': out.append("\\t"); break;
                default:
                    if (c < 0x20) {
                        out.append(String.format("\\u%04x", (int) c));
                    } else {
                        out.append(c);
                    }
            }
        }
        return out.toString();
    }
}
