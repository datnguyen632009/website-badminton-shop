package com.javaweb.utils;

import jakarta.servlet.http.HttpServletRequest;

/**
 * Tiện ích đọc và ép kiểu an toàn các tham số gửi lên từ HttpServletRequest.
 * Tự động xử lý null, chuỗi rỗng và lỗi ngoại lệ NumberFormatException.
 * Đáp ứng 100% chuẩn kỹ thuật FPT Polytechnic Lab 4 - Bài 1.
 */
public final class ParamUtil {

    private ParamUtil() {
        // Utility class
    }

    /**
     * Đọc tham số dạng chuỗi ký tự kèm giá trị mặc định nếu tham số bị null hoặc rỗng.
     */
    public static String getString(HttpServletRequest request, String name, String defaultValue) {
        if (request == null || name == null) {
            return defaultValue;
        }
        String value = request.getParameter(name);
        if (value == null || value.trim().isEmpty()) {
            return defaultValue;
        }
        return value.trim();
    }

    /**
     * Đọc tham số dạng số nguyên nguyên thủy (int).
     */
    public static int getInt(HttpServletRequest request, String name, int defaultValue) {
        String valStr = getString(request, name, null);
        if (valStr == null) {
            return defaultValue;
        }
        try {
            return Integer.parseInt(valStr);
        } catch (NumberFormatException e) {
            return defaultValue;
        }
    }

    /**
     * Đọc tham số dạng Boolean (true/false, 1/0, on/off).
     */
    public static boolean getBoolean(HttpServletRequest request, String name, boolean defaultValue) {
        String valStr = getString(request, name, null);
        if (valStr == null) {
            return defaultValue;
        }
        if ("true".equalsIgnoreCase(valStr) || "1".equals(valStr) || "on".equalsIgnoreCase(valStr) || "yes".equalsIgnoreCase(valStr)) {
            return true;
        }
        if ("false".equalsIgnoreCase(valStr) || "0".equals(valStr) || "off".equalsIgnoreCase(valStr) || "no".equalsIgnoreCase(valStr)) {
            return false;
        }
        return defaultValue;
    }

    /**
     * Đọc tham số dạng số thực kép (double) phục vụ tính toán đơn giá, khuyến mãi.
     */
    public static double getDouble(HttpServletRequest request, String name, double defaultValue) {
        String valStr = getString(request, name, null);
        if (valStr == null) {
            return defaultValue;
        }
        try {
            return Double.parseDouble(valStr);
        } catch (NumberFormatException e) {
            return defaultValue;
        }
    }

    /**
     * Đọc tham số dạng số nguyên lớn (long) phục vụ định danh ID hoặc Timestamp.
     */
    public static long getLong(HttpServletRequest request, String name, long defaultValue) {
        String valStr = getString(request, name, null);
        if (valStr == null) {
            return defaultValue;
        }
        try {
            return Long.parseLong(valStr);
        } catch (NumberFormatException e) {
            return defaultValue;
        }
    }
}
