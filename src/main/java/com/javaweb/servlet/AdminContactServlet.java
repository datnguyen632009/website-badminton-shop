package com.javaweb.servlet;


import com.javaweb.utils.ViewResolver;
import com.javaweb.utils.ValidationUtils;
import com.javaweb.utils.AjaxResponseUtil;
import com.javaweb.utils.CSRFUtils;
import com.javaweb.dao.AdminReactWorkspaceDAO;
import com.javaweb.dao.ContactDAO;
import com.javaweb.dao.ThongBaoDAO;
import com.javaweb.dao.TinNhanAdminDAO;
import com.javaweb.dao.UserDAO;
import com.javaweb.model.AdminReactAuditLog;
import com.javaweb.model.LienHe;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.ThongBao;
import com.javaweb.model.TinNhanAdmin;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;

@WebServlet(name = "AdminContactServlet", urlPatterns = {"/admin/contacts"})
public class AdminContactServlet extends HttpServlet {
    private ContactDAO contactDAO = new ContactDAO();
    private final TinNhanAdminDAO tinNhanAdminDAO = new TinNhanAdminDAO();
    private final AdminReactWorkspaceDAO workspaceDAO = new AdminReactWorkspaceDAO();
    private final ThongBaoDAO thongBaoDAO = new ThongBaoDAO();
    private final UserDAO userDAO = new UserDAO();

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        HttpSession session = request.getSession(false);
        NguoiDung currentUser = (session != null) ? (NguoiDung) session.getAttribute("user") : null;
        if (currentUser == null || !"Admin".equalsIgnoreCase(currentUser.getVaiTro())) {
            response.sendRedirect(request.getContextPath() + "/login");
            return;
        }

        List<LienHe> listContact = contactDAO.getAllContacts();
        List<Integer> contactIds = new ArrayList<>();
        if (listContact != null) {
            for (LienHe lh : listContact) {
                contactIds.add(lh.getMaLienHe());
            }
        }
        Map<Integer, List<TinNhanAdmin>> contactMessagesMap = tinNhanAdminDAO.getMessagesByContactIds(contactIds);
        request.setAttribute("listContact", listContact);
        request.setAttribute("contactMessagesMap", contactMessagesMap);
        request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "manage_contacts")).forward(request, response);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");

        HttpSession session = request.getSession(false);
        NguoiDung currentUser = (session != null) ? (NguoiDung) session.getAttribute("user") : null;
        if (currentUser == null || !"Admin".equalsIgnoreCase(currentUser.getVaiTro())) {
            response.sendRedirect(request.getContextPath() + "/login");
            return;
        }

        // Validate CSRF Token
        String sessionCsrf = (String) session.getAttribute("csrfToken");
        String requestCsrf = CSRFUtils.extractToken(request);
        if (sessionCsrf != null && !CSRFUtils.validateToken(sessionCsrf, requestCsrf)) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return;
        }

        String action = request.getParameter("action");
        boolean isAjax = AjaxResponseUtil.isAjaxRequest(request);

        try {
            if ("updateStatus".equals(action)) {
                int id = Integer.parseInt(request.getParameter("id"));
                boolean status = Boolean.parseBoolean(request.getParameter("status"));
                boolean success = contactDAO.updateContactStatus(id, status);
                if (success) {
                    recordContactAudit(request, currentUser, "UPDATE_CONTACT_STATUS",
                            "Cập nhật liên hệ #" + id + " -> " + (status ? "Đã xử lý" : "Chờ xử lý"));
                    request.getSession().setAttribute("successMessage", "Cập nhật trạng thái thành công!");
                } else {
                    request.getSession().setAttribute("errorMessage", "Cập nhật thất bại!");
                }
            } else if ("reply".equals(action)) {
                int id = Integer.parseInt(request.getParameter("id"));
                String replyRaw = request.getParameter("replyContent");
                String replyText = replyRaw != null ? replyRaw.trim() : "";
                if (replyText.isEmpty() || replyText.length() > 3000) {
                    if (isAjax) {
                        AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST,
                                "INVALID_REPLY", "Nội dung phản hồi phải từ 1 đến 3000 ký tự.");
                        return;
                    }
                    request.getSession().setAttribute("errorMessage", "Nội dung phản hồi phải từ 1 đến 3000 ký tự!");
                } else {
                    LienHe targetContact = contactDAO.getContactById(id);
                    if (targetContact == null) {
                        if (isAjax) {
                            AjaxResponseUtil.writeError(response, HttpServletResponse.SC_NOT_FOUND,
                                    "CONTACT_NOT_FOUND", "Không tìm thấy yêu cầu liên hệ.");
                            return;
                        }
                        request.getSession().setAttribute("errorMessage", "Không tìm thấy yêu cầu liên hệ!");
                    } else {
                        String safeReply = ValidationUtils.escapeHtml(replyText);
                        TinNhanAdmin msg = new TinNhanAdmin();
                        msg.setMaLienHe(id);
                        msg.setGuiTu(currentUser.getHoTen() != null ? currentUser.getHoTen() : "Quản trị viên");
                        msg.setEmailGuiTu(currentUser.getEmail() != null ? currentUser.getEmail() : "admin@badmintonshop.vn");
                        msg.setNoiDung(safeReply);
                        msg.setTuAdmin(true);
                        msg.setDaDoc(true);
                        boolean saved = tinNhanAdminDAO.insertMessage(msg);
                        if (saved) {
                            contactDAO.updateContactStatus(id, true);
                            tinNhanAdminDAO.markConversationAsRead(id);
                            notifyCustomerIfRegistered(targetContact, id, safeReply);
                            recordContactAudit(request, currentUser, "REPLY_CONTACT",
                                    "Phản hồi liên hệ #" + id + " (" + targetContact.getEmail() + ")");
                            if (isAjax) {
                                AjaxResponseUtil.writeSuccess(response, "Đã gửi phản hồi thành công!",
                                        Map.of("maLienHe", id, "maTinNhan", msg.getMaTinNhan()));
                                return;
                            }
                            request.getSession().setAttribute("successMessage",
                                    "Đã gửi phản hồi liên hệ #" + id + " và lưu vào hộp thư TIN_NHAN_ADMIN!");
                        } else {
                            if (isAjax) {
                                AjaxResponseUtil.writeError(response, HttpServletResponse.SC_INTERNAL_SERVER_ERROR,
                                        "REPLY_SAVE_FAILED", "Không thể lưu phản hồi vào CSDL.");
                                return;
                            }
                            request.getSession().setAttribute("errorMessage", "Không thể lưu phản hồi vào CSDL!");
                        }
                    }
                }
            } else if ("delete".equals(action)) {
                int id = Integer.parseInt(request.getParameter("id"));
                boolean success = contactDAO.deleteContact(id);
                if (success) {
                    recordContactAudit(request, currentUser, "DELETE_CONTACT", "Xóa liên hệ #" + id);
                    request.getSession().setAttribute("successMessage", "Xóa liên hệ thành công!");
                } else {
                    request.getSession().setAttribute("errorMessage", "Xóa liên hệ thất bại!");
                }
            }
        } catch (Exception e) {
            if (isAjax) {
                AjaxResponseUtil.writeError(response, HttpServletResponse.SC_BAD_REQUEST,
                        "INVALID_INPUT", "Dữ liệu đầu vào không hợp lệ.");
                return;
            }
            request.getSession().setAttribute("errorMessage", "Lỗi dữ liệu đầu vào!");
        }
        response.sendRedirect(request.getContextPath() + "/admin/contacts");
    }

    private void notifyCustomerIfRegistered(LienHe contact, int maLienHe, String safeReply) {
        if (contact == null || contact.getEmail() == null || contact.getEmail().trim().isEmpty()) {
            return;
        }
        NguoiDung customer = userDAO.findByEmail(contact.getEmail().trim());
        if (customer != null && customer.getMaNguoiDung() > 0) {
            ThongBao tb = new ThongBao(
                    customer.getMaNguoiDung(),
                    "Phản hồi liên hệ #" + maLienHe + " từ BadmintonShop",
                    "Chủ đề: " + (contact.getChuDeCanHoTro() != null ? contact.getChuDeCanHoTro() : "Hỗ trợ") + " — " + safeReply,
                    "SYSTEM",
                    "/notifications"
            );
            thongBaoDAO.insertNotification(tb);
        }
    }

    private void recordContactAudit(HttpServletRequest request, NguoiDung admin, String action, String detail) {
        AdminReactAuditLog log = new AdminReactAuditLog();
        log.setMaNguoiDung(admin.getMaNguoiDung());
        log.setHanhDong(action);
        log.setModule("CONTACTS");
        log.setChiTiet(detail);
        log.setIpAddress(request.getRemoteAddr());
        log.setUserAgent(request.getHeader("User-Agent"));
        workspaceDAO.recordAudit(log);
    }
}
