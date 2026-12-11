package com.javaweb.servlet;


import com.javaweb.utils.ViewResolver;
import com.javaweb.dao.CategoryDAO;
import com.javaweb.dao.LogHeThongDAO;
import com.javaweb.model.DanhMuc;
import com.javaweb.model.NguoiDung;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.File;
import java.io.IOException;
import java.util.List;

@WebServlet(name = "AdminCategoryServlet", urlPatterns = {"/admin/categories"})
public class AdminCategoryServlet extends HttpServlet {
    private final CategoryDAO categoryDAO = new CategoryDAO();
    private final LogHeThongDAO logDAO = new LogHeThongDAO();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        HttpSession session = request.getSession(false);
        NguoiDung currentUser = (session != null) ? (NguoiDung) session.getAttribute("user") : null;
        if (currentUser == null || !currentUser.isAdmin()) {
            response.sendRedirect(request.getContextPath() + "/login");
            return;
        }
        com.javaweb.utils.CSRFUtils.getToken(session);

        String action = request.getParameter("action");
        if ("add".equals(action) || "new".equals(action)) {
            request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "category_form")).forward(request, response);
        } else if ("edit".equals(action)) {
            try {
                int id = Integer.parseInt(request.getParameter("id"));
                DanhMuc dm = categoryDAO.getCategoryById(id);
                request.setAttribute("category", dm);
                request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "category_form")).forward(request, response);
            } catch (Exception e) {
                response.sendRedirect(request.getContextPath() + "/admin/categories");
            }
        } else {
            List<DanhMuc> categories = categoryDAO.getAllCategories();
            request.setAttribute("categories", categories);
            request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "manage_category")).forward(request, response);
        }
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");
        boolean isAjax = com.javaweb.utils.AjaxResponseUtil.isAjaxRequest(request);
        HttpSession session = request.getSession(false);
        NguoiDung currentUser = (session != null) ? (NguoiDung) session.getAttribute("user") : null;
        if (currentUser == null) {
            if (isAjax) {
                com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_UNAUTHORIZED, "UNAUTHORIZED", "Vui lòng đăng nhập.");
                return;
            }
            response.sendRedirect(request.getContextPath() + "/login");
            return;
        }
        if (!currentUser.isAdmin()) {
            if (isAjax) {
                com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_FORBIDDEN, "FORBIDDEN", "Bạn không có quyền quản trị danh mục.");
                return;
            }
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Access Denied");
            return;
        }

        // Validate CSRF Token
        String sessionCsrf = (String) session.getAttribute("csrfToken");
        String requestCsrf = request.getParameter("csrfToken");
        if (requestCsrf == null || requestCsrf.trim().isEmpty()) {
            requestCsrf = request.getHeader("X-CSRF-TOKEN");
        }
        if (!com.javaweb.utils.CSRFUtils.validateToken(sessionCsrf, requestCsrf)) {
            if (isAjax) {
                com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_FORBIDDEN, "INVALID_CSRF", "CSRF token không hợp lệ.");
                return;
            }
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return;
        }
        String action = request.getParameter("action");
        if ("delete".equals(action)) {
            boolean ok = false;
            String msg = "Xóa danh mục thất bại!";
            int deletedId = 0;
            try {
                int id = Integer.parseInt(request.getParameter("id"));
                deletedId = id;
                DanhMuc dm = categoryDAO.getCategoryById(id);
                ok = categoryDAO.deleteCategory(id);
                if (ok) {
                    if (currentUser != null && dm != null) {
                        logDAO.insertLog(currentUser.getMaNguoiDung(), "Xóa danh mục #" + id + " (" + dm.getTenDanhMuc() + ")", "DANH_MUC");
                    }
                    msg = "Xóa danh mục thành công!";
                    session.setAttribute("successMessage", msg);
                } else {
                    msg = "Không thể xóa danh mục này (có thể đang chứa sản phẩm).";
                    session.setAttribute("errorMessage", msg);
                }
            } catch (Exception e) {
                session.setAttribute("errorMessage", msg);
            }
            if (isAjax) {
                if (ok) {
                    com.javaweb.utils.AjaxResponseUtil.writeSuccess(response, msg, java.util.Map.of("id", deletedId, "action", "delete"));
                } else {
                    com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "CATEGORY_DELETE_FAILED", msg);
                }
                return;
            }
            response.sendRedirect(request.getContextPath() + "/admin/categories");
            return;
        }

        String idStr = request.getParameter("maDanhMuc");
        String name = request.getParameter("tenDanhMuc");
        String desc = request.getParameter("moTa");

        DanhMuc dm = new DanhMuc();
        dm.setTenDanhMuc(name != null ? name.trim() : "");
        dm.setMoTa(desc);

        boolean isNew = (idStr == null || idStr.trim().isEmpty());
        boolean ok;
        if (isNew) {
            ok = categoryDAO.insertCategory(dm);
            if (ok && currentUser != null) {
                logDAO.insertLog(currentUser.getMaNguoiDung(), "Thêm danh mục mới: " + dm.getTenDanhMuc(), "DANH_MUC");
            }
        } else {
            dm.setMaDanhMuc(Integer.parseInt(idStr.trim()));
            ok = categoryDAO.updateCategory(dm);
            if (ok && currentUser != null) {
                logDAO.insertLog(currentUser.getMaNguoiDung(), "Cập nhật danh mục #" + dm.getMaDanhMuc() + " (" + dm.getTenDanhMuc() + ")", "DANH_MUC");
            }
        }

        String resultMsg = ok
                ? (isNew ? "Thêm danh mục thành công!" : "Cập nhật danh mục thành công!")
                : (isNew ? "Thêm danh mục thất bại!" : "Cập nhật danh mục thất bại!");
        if (ok) {
            // ── Tự động tạo thư mục ảnh tương ứng với danh mục ──────────────────
            if (name != null && !name.trim().isEmpty()) {
                createCategoryImageFolders(name.trim());
            }
            session.setAttribute("successMessage", resultMsg);
        } else {
            session.setAttribute("errorMessage", resultMsg);
        }
        if (isAjax) {
            if (ok) {
                com.javaweb.utils.AjaxResponseUtil.writeSuccess(response, resultMsg, java.util.Map.of("tenDanhMuc", dm.getTenDanhMuc(), "isNew", isNew));
            } else {
                com.javaweb.utils.AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST, "CATEGORY_SAVE_FAILED", resultMsg);
            }
            return;
        }
        response.sendRedirect(request.getContextPath() + "/admin/categories");
    }

    /**
     * Tạo thư mục ảnh cho danh mục tại:
     *   1. Tomcat deploy: webapps/{app}/assets/img/{catName}/
     *   2. Maven source:  src/main/webapp/assets/img/{catName}/
     */
    private void createCategoryImageFolders(String catName) {
        // Sanitize tên thư mục (bỏ ký tự không hợp lệ, giữ tiếng Việt)
        String safeName = catName.replaceAll("[\\\\/:*?\"<>|]", "").trim();
        safeName = safeName.replaceAll("\\.{2,}", "_")
                           .replaceAll("^\\.", "").replaceAll("\\.$", "").trim();
        if (safeName.isEmpty()) return;

        // ── 1. Tomcat deploy directory ────────────────────────────────────────
        String tomcatRoot = getServletContext().getRealPath("");
        if (tomcatRoot != null) {
            File deployDir = new File(tomcatRoot,
                "assets" + File.separator + "img" + File.separator + safeName);
            if (!deployDir.exists()) {
                deployDir.mkdirs();
                java.util.logging.Logger.getLogger(AdminCategoryServlet.class.getName())
                    .info("[CATEGORY] Tạo thư mục deploy: " + deployDir.getAbsolutePath());
            }
        }

        // ── 2. Maven src/main/webapp directory ───────────────────────────────
        try {
            File candidate   = (tomcatRoot != null) ? new File(tomcatRoot).getCanonicalFile() : new File(".").getCanonicalFile();
            File projectRoot = null;
            for (int i = 0; i < 8; i++) {
                candidate = candidate.getParentFile();
                if (candidate == null) break;
                if (new File(candidate, "pom.xml").exists()) {
                    projectRoot = candidate;
                    break;
                }
            }
            if (projectRoot != null) {
                File srcDir = new File(projectRoot,
                    "src" + File.separator + "main" + File.separator + "webapp"
                    + File.separator + "assets" + File.separator + "img"
                    + File.separator + safeName);
                if (!srcDir.exists()) {
                    srcDir.mkdirs();
                    java.util.logging.Logger.getLogger(AdminCategoryServlet.class.getName())
                        .info("[CATEGORY] Tạo thư mục source: " + srcDir.getAbsolutePath());
                }
            }
        } catch (Exception ex) {
            java.util.logging.Logger.getLogger(AdminCategoryServlet.class.getName())
                .warning("[CATEGORY] Không tạo được thư mục source: " + ex.getMessage());
        }
    }
}

