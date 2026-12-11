package com.javaweb.filter;

import jakarta.servlet.*;
import jakarta.servlet.annotation.WebFilter;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.util.UUID;
import java.util.regex.Pattern;

/**
 * Enterprise Request Tracing & Correlation Filter (ISO/IEC 25010 Observability)
 * Tự động gắn và lan truyền mã Request Correlation ID (X-Request-ID) qua mọi yêu cầu HTTP,
 * phục vụ việc giám sát thời gian thực, tracing lỗi và đo lường độ trễ hệ thống.
 */
@WebFilter(filterName = "RequestTracingFilter", urlPatterns = {"/*"})
public class RequestTracingFilter implements Filter {

    public static final String REQUEST_ID_HEADER = "X-Request-ID";
    public static final String REQUEST_ID_ATTR = "requestId";
    private static final Pattern SAFE_REQUEST_ID_PATTERN = Pattern.compile("^[A-Za-z0-9_-]{1,64}$");

    @Override
    public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain)
            throws IOException, ServletException {
        if (request instanceof HttpServletRequest && response instanceof HttpServletResponse) {
            HttpServletRequest httpRequest = (HttpServletRequest) request;
            HttpServletResponse httpResponse = (HttpServletResponse) response;

            String incomingId = httpRequest.getHeader(REQUEST_ID_HEADER);
            String requestId = (incomingId != null && SAFE_REQUEST_ID_PATTERN.matcher(incomingId.trim()).matches())
                    ? incomingId.trim()
                    : "REQ-" + UUID.randomUUID().toString().substring(0, 8).toUpperCase();

            httpRequest.setAttribute(REQUEST_ID_ATTR, requestId);
            httpResponse.setHeader(REQUEST_ID_HEADER, requestId);
        }

        chain.doFilter(request, response);
    }
}
