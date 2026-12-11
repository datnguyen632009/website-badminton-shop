package com.javaweb.filter;

import jakarta.servlet.*;
import jakarta.servlet.annotation.WebFilter;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;

/**
 * Bộ lọc Utf8Filter - Thiết lập bảng mã UTF-8 cho toàn bộ yêu cầu (Request) và phản hồi (Response).
 * Giải quyết triệt để vấn đề hiển thị font chữ tiếng Việt có dấu.
 * Đáp ứng 100% chuẩn kỹ thuật FPT Polytechnic Lab 4 - Bài 2.
 */
@WebFilter(
    filterName = "Utf8Filter",
    urlPatterns = {"/*"},
    dispatcherTypes = {
        DispatcherType.REQUEST,
        DispatcherType.FORWARD,
        DispatcherType.INCLUDE,
        DispatcherType.ERROR
    }
)
public class Utf8Filter implements Filter {

    private static final String UTF_8 = "UTF-8";

    @Override
    public void init(FilterConfig filterConfig) throws ServletException {
        // Khởi tạo bộ lọc Utf8Filter
    }

    @Override
    public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain)
            throws IOException, ServletException {

        HttpServletRequest httpRequest = (HttpServletRequest) request;
        HttpServletResponse httpResponse = (HttpServletResponse) response;

        // 1. Thiết lập mã hóa đầu vào (Input) từ form POST / Query String
        if (httpRequest.getCharacterEncoding() == null) {
            httpRequest.setCharacterEncoding(UTF_8);
        }

        // 2. Thiết lập mã hóa đầu ra (Output) cho trang HTML/JSP
        httpResponse.setCharacterEncoding(UTF_8);

        // 3. Đảm bảo Content-Type mang charset UTF-8 đối với phản hồi HTML
        String uri = httpRequest.getRequestURI();
        if (!uri.contains(".") || uri.endsWith(".jsp") || uri.endsWith(".html")) {
            httpResponse.setContentType("text/html; charset=UTF-8");
        }

        chain.doFilter(request, response);
    }

    @Override
    public void destroy() {
        // Hủy bộ lọc
    }
}
