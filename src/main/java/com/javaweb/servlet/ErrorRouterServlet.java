package com.javaweb.servlet;

import com.javaweb.utils.ViewResolver;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.io.Serial;

/**
 * Điều phối trang lỗi (403, 404, 500) theo đúng phiên bản giao diện V1/V2 của người dùng.
 */
@WebServlet(name = "ErrorRouterServlet", urlPatterns = {"/error/403", "/error/404", "/error/500"})
public class ErrorRouterServlet extends HttpServlet {
    @Serial
    private static final long serialVersionUID = 1L;

    @Override
    protected void service(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String path = request.getServletPath();
        String code = "500";
        if ("/error/403".equals(path)) {
            code = "403";
        } else if ("/error/404".equals(path)) {
            code = "404";
        }
        request.getRequestDispatcher(ViewResolver.resolve(request, "error", code)).forward(request, response);
    }
}
