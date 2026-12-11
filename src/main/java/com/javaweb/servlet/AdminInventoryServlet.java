package com.javaweb.servlet;


import com.javaweb.utils.ViewResolver;
import com.javaweb.dao.LogHeThongDAO;
import com.javaweb.dao.ProductDAO;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.SanPham;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;
import java.util.ArrayList;
import java.util.List;

@WebServlet(name = "AdminInventoryServlet", urlPatterns = {"/admin/inventory"})
public class AdminInventoryServlet extends HttpServlet {
    private final ProductDAO productDAO = new ProductDAO();
    private final LogHeThongDAO logDAO = new LogHeThongDAO();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        HttpSession session = request.getSession();
        NguoiDung currentUser = (NguoiDung) session.getAttribute("user");
        if (currentUser == null || (!currentUser.isAdmin() && !currentUser.isWarehouse() && !"Admin".equalsIgnoreCase(currentUser.getVaiTro()))) {
            response.sendRedirect(request.getContextPath() + "/login");
            return;
        }

        int threshold = 5;
        String thresholdStr = request.getParameter("threshold");
        if (thresholdStr != null && !thresholdStr.trim().isEmpty()) {
            try {
                threshold = Math.max(1, Integer.parseInt(thresholdStr.trim()));
            } catch (NumberFormatException ignored) {}
        }

        String filter = request.getParameter("filter");
        if (filter == null || filter.trim().isEmpty()) {
            filter = "ALL";
        }

        List<SanPham> allProducts = productDAO.getAllProducts();
        List<SanPham> filteredProducts = new ArrayList<>();

        int outOfStockCount = 0;
        int lowStockCount = 0;
        int normalStockCount = 0;
        java.math.BigDecimal totalInventoryValue = java.math.BigDecimal.ZERO;
        int totalItemsInWarehouse = 0;

        for (SanPham sp : allProducts) {
            int qty = sp.getSoLuongTon();
            totalItemsInWarehouse += qty;
            if (sp.getGia() != null) {
                totalInventoryValue = totalInventoryValue.add(sp.getGia().multiply(java.math.BigDecimal.valueOf(qty)));
            }

            if (qty == 0) {
                outOfStockCount++;
                if ("OUT_OF_STOCK".equalsIgnoreCase(filter) || "ALL".equalsIgnoreCase(filter)) {
                    filteredProducts.add(sp);
                }
            } else if (qty <= threshold) {
                lowStockCount++;
                if ("LOW_STOCK".equalsIgnoreCase(filter) || "ALL".equalsIgnoreCase(filter)) {
                    filteredProducts.add(sp);
                }
            } else {
                normalStockCount++;
                if ("IN_STOCK".equalsIgnoreCase(filter) || "ALL".equalsIgnoreCase(filter)) {
                    filteredProducts.add(sp);
                }
            }
        }

        request.setAttribute("products", filteredProducts);
        request.setAttribute("threshold", threshold);
        request.setAttribute("currentFilter", filter);
        request.setAttribute("outOfStockCount", outOfStockCount);
        request.setAttribute("lowStockCount", lowStockCount);
        request.setAttribute("normalStockCount", normalStockCount);
        request.setAttribute("totalProducts", allProducts.size());
        request.setAttribute("totalItemsInWarehouse", totalItemsInWarehouse);
        request.setAttribute("totalInventoryValue", totalInventoryValue);

        request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "manage_inventory")).forward(request, response);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        HttpSession session = request.getSession();
        NguoiDung currentUser = (NguoiDung) session.getAttribute("user");
        if (currentUser == null || (!currentUser.isAdmin() && !currentUser.isWarehouse() && !"Admin".equalsIgnoreCase(currentUser.getVaiTro()))) {
            response.sendRedirect(request.getContextPath() + "/login");
            return;
        }

        // Validate CSRF Token
        String sessionCsrf = (String) session.getAttribute("csrfToken");
        String requestCsrf = request.getParameter("csrfToken");
        if (sessionCsrf != null && (requestCsrf == null || !sessionCsrf.equals(requestCsrf))) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return;
        }

        boolean isAjax = com.javaweb.utils.AjaxResponseUtil.isAjaxRequest(request);
        String action = request.getParameter("action");
        if ("quick-update-stock".equals(action)) {
            String idStr = request.getParameter("productId");
            String qtyStr = request.getParameter("quantity");
            boolean updated = false;
            String msg = "Dữ liệu số lượng không hợp lệ.";
            int finalProductId = 0;
            int finalQty = 0;
            if (idStr != null && qtyStr != null) {
                try {
                    int productId = Integer.parseInt(idStr.trim());
                    int newQty = Math.max(0, Integer.parseInt(qtyStr.trim()));
                    finalProductId = productId;
                    finalQty = newQty;
                    
                    SanPham sp = productDAO.getProductById(productId);
                    if (sp != null) {
                        int oldQty = sp.getSoLuongTon();
                        sp.setSoLuongTon(newQty);
                        updated = productDAO.updateProduct(sp);
                        if (updated) {
                            logDAO.insertLog(currentUser.getMaNguoiDung(), 
                                    "Admin cập nhật nhanh tồn kho SP #" + productId + " (" + sp.getTenSanPham() + "): " + oldQty + " -> " + newQty, 
                                    "SAN_PHAM");
                            msg = "Cập nhật tồn kho sản phẩm #" + productId + " thành " + newQty + " thành công!";
                            if (!isAjax) {
                                session.setAttribute("successMessage", msg);
                            }
                        } else {
                            msg = "Cập nhật tồn kho sản phẩm #" + productId + " thất bại.";
                            if (!isAjax) {
                                session.setAttribute("errorMessage", msg);
                            }
                        }
                    } else {
                        msg = "Không tìm thấy sản phẩm #" + productId;
                        if (!isAjax) {
                            session.setAttribute("errorMessage", msg);
                        }
                    }
                } catch (NumberFormatException e) {
                    if (!isAjax) {
                        session.setAttribute("errorMessage", msg);
                    }
                }
            }
            if (isAjax) {
                if (updated) {
                    com.javaweb.utils.AjaxResponseUtil.writeSuccess(response, msg, java.util.Map.of("productId", finalProductId, "quantity", finalQty, "displayValue", finalQty));
                } else {
                    com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "STOCK_UPDATE_FAILED", msg);
                }
                return;
            }
        }

        String filter = request.getParameter("filter");
        String threshold = request.getParameter("threshold");
        String redirectUrl = request.getContextPath() + "/admin/inventory?filter=" + (filter != null ? filter : "ALL") + "&threshold=" + (threshold != null ? threshold : "5");
        response.sendRedirect(redirectUrl);
    }
}
