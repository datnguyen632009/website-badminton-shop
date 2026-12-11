package com.javaweb.servlet;

import com.javaweb.utils.ViewResolver;
import com.javaweb.dao.BaoHanhSanPhamDAO;
import com.javaweb.dao.OrderDAO;
import com.javaweb.dao.ThongBaoDAO;
import com.javaweb.model.BaoHanhSanPham;
import com.javaweb.model.DonHang;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.ThongBao;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;
import java.io.IOException;
import java.io.PrintWriter;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.List;

/**
 * Servlet phục vụ Khách Hàng tra cứu và gửi yêu cầu thẩm định bảo hành điện tử
 * Serial Khắc Laser.
 * Master FRS Phần XVIII: FR-STR-19 -> FR-STR-30
 * URL: /warranty/claim, /warranty/lookup, /warranty/lookup-api
 */
@WebServlet(name = "CustomerWarrantyServlet", urlPatterns = {
        "/warranty/claim", "/warranty/claim/",
        "/warranty/lookup", "/warranty/lookup/",
        "/warranty/lookup-api",
        "/baohanh", "/baohanh/claim"
})
public class CustomerWarrantyServlet extends HttpServlet {
    private final BaoHanhSanPhamDAO warrantyDAO;
    private final OrderDAO orderDAO;
    private final ThongBaoDAO thongBaoDAO;

    public CustomerWarrantyServlet() {
        this(new BaoHanhSanPhamDAO(), new OrderDAO(), new ThongBaoDAO());
    }

    public CustomerWarrantyServlet(BaoHanhSanPhamDAO warrantyDAO, OrderDAO orderDAO, ThongBaoDAO thongBaoDAO) {
        this.warrantyDAO = warrantyDAO;
        this.orderDAO = orderDAO;
        this.thongBaoDAO = thongBaoDAO;
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String path = request.getServletPath();
        String action = request.getParameter("action");
        String format = request.getParameter("format");
        boolean isApi = "/warranty/lookup-api".equals(path) || "lookup".equalsIgnoreCase(action)
                || "json".equalsIgnoreCase(format);

        HttpSession session = request.getSession(false);
        NguoiDung user = (session != null) ? (NguoiDung) session.getAttribute("user") : null;
        Integer userId = (user != null) ? user.getMaNguoiDung() : null;

        // Xử lý AJAX API tra cứu tự động điền form
        if (isApi) {
            handleLookupApi(request, response, userId);
            return;
        }

        // Tra cứu chuẩn HTML
        String serial = request.getParameter("serial");
        String orderIdStr = request.getParameter("orderId");
        if (serial != null && !serial.trim().isEmpty()) {
            BaoHanhSanPham found = isOrderBasedLookup(serial.trim())
                    ? lookupAuthorizedOrderWarranty(serial.trim(), user)
                    : warrantyDAO.findWarrantyBySerialOrOrder(serial.trim(), userId);
            if (found == null && orderIdStr != null && !orderIdStr.trim().isEmpty()) {
                found = isOrderBasedLookup(orderIdStr.trim())
                        ? lookupAuthorizedOrderWarranty(orderIdStr.trim(), user)
                        : warrantyDAO.findWarrantyBySerialOrOrder(orderIdStr.trim(), userId);
            }
            request.setAttribute("searchedSerial", serial.trim());
            request.setAttribute("warrantyResult", found);
            request.setAttribute("hasSearched", true);
        } else if (orderIdStr != null && !orderIdStr.trim().isEmpty()) {
            BaoHanhSanPham found = isOrderBasedLookup(orderIdStr.trim())
                    ? lookupAuthorizedOrderWarranty(orderIdStr.trim(), user)
                    : warrantyDAO.findWarrantyBySerialOrOrder(orderIdStr.trim(), userId);
            request.setAttribute("searchedSerial", orderIdStr.trim());
            request.setAttribute("warrantyResult", found);
            request.setAttribute("hasSearched", true);
        }

        // Tải danh sách tất cả các cây vợt và serial laser thuộc các đơn hàng của khách
        // hàng (Gom theo đơn hàng)
        if (user != null) {
            try {
                // Đảm bảo tất cả các đơn hàng đã mua đều có bảo hành laser cho từng sản phẩm
                // vợt
                List<DonHang> userOrders = orderDAO.getOrdersByUserId(user.getMaNguoiDung());
                List<BaoHanhSanPham> myPurchasedRackets = new ArrayList<>();
                java.util.Map<Integer, List<BaoHanhSanPham>> orderRacketsMap = new java.util.LinkedHashMap<>();
                java.util.Map<Integer, DonHang> userOrdersMap = new java.util.HashMap<>();

                if (userOrders != null) {
                    for (DonHang ord : userOrders) {
                        userOrdersMap.put(ord.getMaDonHang(), ord);
                        List<BaoHanhSanPham> ordWarranties = warrantyDAO.ensureWarrantiesForOrder(ord.getMaDonHang(),
                                user.getMaNguoiDung());
                        if (ordWarranties != null && !ordWarranties.isEmpty()) {
                            myPurchasedRackets.addAll(ordWarranties);
                            orderRacketsMap.put(ord.getMaDonHang(), ordWarranties);
                        }
                    }
                }
                if (myPurchasedRackets.isEmpty()) {
                    myPurchasedRackets = warrantyDAO.getWarrantiesByUserId(user.getMaNguoiDung());
                    for (BaoHanhSanPham w : myPurchasedRackets) {
                        orderRacketsMap.computeIfAbsent(w.getMaDonHang(), k -> new ArrayList<>()).add(w);
                    }
                }
                request.setAttribute("myPurchasedRackets", myPurchasedRackets);
                request.setAttribute("myWarranties", myPurchasedRackets); // backward compatibility
                request.setAttribute("orderRacketsMap", orderRacketsMap);
                request.setAttribute("userOrdersMap", userOrdersMap);
            } catch (Exception ignored) {
            }
        }
        if (user != null) {
            request.setAttribute("customerUser", user);
            request.setAttribute("currentUser", user);
        }

        request.getRequestDispatcher(ViewResolver.resolve(request, "client", "warranty_claim")).forward(request,
                response);
    }

    private void handleLookupApi(HttpServletRequest request, HttpServletResponse response, Integer userId)
            throws IOException {
        response.setContentType("application/json;charset=UTF-8");
        PrintWriter out = response.getWriter();

        String query = request.getParameter("query");
        if (query == null || query.trim().isEmpty()) {
            query = request.getParameter("serial");
        }
        if (query == null || query.trim().isEmpty()) {
            query = request.getParameter("orderId");
        }

        if (query == null || query.trim().isEmpty()) {
            out.print("{\"success\":false,\"message\":\"Vui lòng cung cấp mã Serial Laser hoặc Mã Đơn Hàng!\"}");
            return;
        }

        HttpSession existingSession = request.getSession(false);
        NguoiDung sessionUser = (existingSession != null) ? (NguoiDung) existingSession.getAttribute("user") : null;
        String trimmedQuery = query.trim();
        String orderIdParam = request.getParameter("orderId");

        if (isOrderBasedLookup(trimmedQuery) || (orderIdParam != null && !orderIdParam.trim().isEmpty() && isOrderBasedLookup(orderIdParam.trim()))) {
            if (sessionUser == null) {
                response.setStatus(HttpServletResponse.SC_UNAUTHORIZED);
                out.print("{\"success\":false,\"found\":false,\"message\":\"Vui lòng đăng nhập tài khoản đặt mua để tra cứu bảo hành theo Mã Đơn Hàng!\"}");
                return;
            }
        }

        BaoHanhSanPham w = isOrderBasedLookup(trimmedQuery)
                ? lookupAuthorizedOrderWarranty(trimmedQuery, sessionUser)
                : warrantyDAO.findWarrantyBySerialOrOrder(trimmedQuery, userId);
        if (w == null && orderIdParam != null && !orderIdParam.trim().isEmpty()) {
            String trimmedOrderParam = orderIdParam.trim();
            w = isOrderBasedLookup(trimmedOrderParam)
                    ? lookupAuthorizedOrderWarranty(trimmedOrderParam, sessionUser)
                    : warrantyDAO.findWarrantyBySerialOrOrder(trimmedOrderParam, userId);
        }
        if (w == null && sessionUser != null) {
            // Read-only tra cứu trong các đơn đã mua của user (tuyệt đối không mutate DB trên GET API)
            try {
                List<DonHang> userOrders = orderDAO.getOrdersByUserId(sessionUser.getMaNguoiDung());
                if (userOrders != null && !userOrders.isEmpty()) {
                    for (DonHang ord : userOrders) {
                        String ordStr = String.valueOf(ord.getMaDonHang());
                        if (trimmedQuery.equalsIgnoreCase(ordStr) || trimmedQuery.equalsIgnoreCase("DH" + ordStr)) {
                            List<BaoHanhSanPham> ordWarranties = warrantyDAO.getWarrantiesByOrderId(ord.getMaDonHang());
                            if (ordWarranties != null && !ordWarranties.isEmpty()) {
                                w = ordWarranties.get(0);
                                break;
                            }
                        }
                    }
                }
            } catch (Exception ignored) {
            }
        }

        if (w == null) {
            out.print(
                    "{\"success\":false,\"found\":false,\"message\":\"Không tìm thấy thông tin sản phẩm vợt bảo hành khớp với mã: "
                            + escapeJson(query.trim()) + "\"}");
            return;
        }

        SimpleDateFormat sdf = new SimpleDateFormat("dd/MM/yyyy HH:mm");
        SimpleDateFormat sdfDate = new SimpleDateFormat("dd/MM/yyyy");
        String ngayKichHoatStr = (w.getNgayKichHoat() != null) ? sdf.format(w.getNgayKichHoat())
                : sdf.format(new java.util.Date());
        String ngayHetHanStr = (w.getNgayHetHan() != null) ? sdfDate.format(w.getNgayHetHan())
                : sdfDate.format(new java.util.Date(System.currentTimeMillis() + 365L * 24 * 60 * 60 * 1000));

        boolean canViewCustomerPii = sessionUser != null && (sessionUser.isAdmin()
                || (w.getMaKhachHang() > 0 && w.getMaKhachHang() == sessionUser.getMaNguoiDung()));

        NguoiDung customerOwner = null;
        if (canViewCustomerPii && w.getMaKhachHang() > 0) {
            try {
                com.javaweb.dao.UserDAO udao = new com.javaweb.dao.UserDAO();
                customerOwner = udao.getUserById(w.getMaKhachHang());
            } catch (Exception ignored) {
            }
        }
        if (canViewCustomerPii && customerOwner == null) {
            customerOwner = sessionUser;
        }

        // Chỉ hiển thị PII khi chủ sở hữu hoặc Admin tra cứu; tuyệt đối không fallback thông tin mẫu cá nhân
        String emailKh = "";
        String hoTenKh = "";
        String sdtKh = "";
        String cccdKh = "";
        String mstKh = "";
        String diaChiKh = "";
        String avatarKh = "";
        String maKhHienThi = "";

        if (canViewCustomerPii) {
            emailKh = (customerOwner != null && customerOwner.getEmail() != null
                    && !customerOwner.getEmail().trim().isEmpty())
                            ? customerOwner.getEmail().trim()
                            : (sessionUser != null && sessionUser.getEmail() != null
                                    ? sessionUser.getEmail().trim() : "");
            hoTenKh = (w.getHoTenKhachHang() != null && !w.getHoTenKhachHang().trim().isEmpty())
                    ? w.getHoTenKhachHang().trim()
                    : (customerOwner != null && customerOwner.getHoTen() != null ? customerOwner.getHoTen() : "");
            sdtKh = (w.getSoDienThoai() != null && !w.getSoDienThoai().trim().isEmpty())
                    ? w.getSoDienThoai().trim()
                    : (customerOwner != null && customerOwner.getSoDienThoai() != null ? customerOwner.getSoDienThoai() : "");
            cccdKh = (w.getCccd() != null && !w.getCccd().trim().isEmpty())
                    ? w.getCccd().trim()
                    : (customerOwner != null && customerOwner.getCccd() != null ? customerOwner.getCccd() : "");
            mstKh = (w.getMaSoThue() != null && !w.getMaSoThue().trim().isEmpty())
                    ? w.getMaSoThue().trim()
                    : (customerOwner != null && customerOwner.getMaSoThue() != null ? customerOwner.getMaSoThue() : "");
            diaChiKh = (w.getDiaChiGiaoHang() != null && !w.getDiaChiGiaoHang().trim().isEmpty())
                    ? w.getDiaChiGiaoHang().trim()
                    : (customerOwner != null && customerOwner.getDiaChi() != null ? customerOwner.getDiaChi() : "");
            avatarKh = (w.getAvatarKhachHang() != null && !w.getAvatarKhachHang().trim().isEmpty()
                    && !w.getAvatarKhachHang().contains("default-avatar.svg"))
                            ? w.getAvatarKhachHang().trim()
                            : (customerOwner != null && customerOwner.getAvatarUrl() != null ? customerOwner.getAvatarUrl() : "");
            maKhHienThi = (w.getMaKhachHang() > 0)
                    ? String.format("KH%05d", w.getMaKhachHang())
                    : (customerOwner != null && customerOwner.getMaKhachHang() != null ? customerOwner.getMaKhachHang() : "");
        }

        // Format đường dẫn ảnh an toàn cho frontend & fallback ảnh thật 100%
        String anhSp = w.getAnhSanPham();
        if (anhSp != null && anhSp.startsWith("/")) {
            anhSp = anhSp.substring(1);
        }
        if (anhSp == null || anhSp.trim().isEmpty() || anhSp.contains("default-racket")
                || anhSp.contains("no-product-image")) {
            anhSp = "assets/images/products/product-1.png";
        }

        String brand = w.getThuongHieu();
        if (brand == null || brand.trim().isEmpty() || brand.equalsIgnoreCase("null")) {
            String ten = (w.getTenSanPham() != null) ? w.getTenSanPham().toLowerCase() : "";
            if (ten.contains("yonex"))
                brand = "Yonex";
            else if (ten.contains("victor"))
                brand = "Victor";
            else if (ten.contains("li-ning") || ten.contains("lining"))
                brand = "Li-Ning";
            else if (ten.contains("mizuno"))
                brand = "Mizuno";
            else if (ten.contains("apacs"))
                brand = "Apacs";
            else
                brand = "Chính Hãng";
        }

        int safeOrderId = canViewCustomerPii ? w.getMaDonHang() : 0;
        int safeCustomerId = canViewCustomerPii ? w.getMaKhachHang() : 0;
        String safeOrderDisplay = canViewCustomerPii && w.getMaDonHang() > 0 ? "DH" + w.getMaDonHang() : "";
        String safeMaDinhDanh = canViewCustomerPii
                ? (w.getMaDinhDanhDH() != null ? w.getMaDinhDanhDH() : ("DH" + w.getMaDonHang() + "_" + w.getTenSanPham()))
                : "";

        StringBuilder warrantyObj = new StringBuilder();
        warrantyObj.append("{");
        warrantyObj.append("\"maBaoHanh\":").append(w.getMaBaoHanh()).append(",");
        warrantyObj.append("\"serialVot\":\"").append(escapeJson(w.getSerialVot())).append("\",");
        warrantyObj.append("\"maPhieuBaoHanh\":\"")
                .append(escapeJson(w.getMaPhieuBaoHanh() != null ? w.getMaPhieuBaoHanh() : "")).append("\",");
        warrantyObj.append("\"maDinhDanhDH\":\"").append(escapeJson(safeMaDinhDanh)).append("\",");
        warrantyObj.append("\"tenSanPham\":\"").append(escapeJson(w.getTenSanPham())).append("\",");
        warrantyObj.append("\"maDonHang\":").append(safeOrderId).append(",");
        warrantyObj.append("\"maDonHangHienThi\":\"").append(escapeJson(safeOrderDisplay)).append("\",");
        warrantyObj.append("\"maKhachHang\":").append(safeCustomerId).append(",");
        warrantyObj.append("\"maKhachHangHienThi\":\"").append(escapeJson(maKhHienThi)).append("\",");
        warrantyObj.append("\"emailKhachHang\":\"").append(escapeJson(emailKh)).append("\",");
        warrantyObj.append("\"email\":\"").append(escapeJson(emailKh)).append("\",");
        warrantyObj.append("\"hoTenKhachHang\":\"").append(escapeJson(hoTenKh)).append("\",");
        warrantyObj.append("\"soDienThoai\":\"").append(escapeJson(sdtKh)).append("\",");
        warrantyObj.append("\"cccd\":\"").append(escapeJson(cccdKh)).append("\",");
        warrantyObj.append("\"maSoThue\":\"").append(escapeJson(mstKh)).append("\",");
        warrantyObj.append("\"diaChiGiaoHang\":\"").append(escapeJson(diaChiKh)).append("\",");
        warrantyObj.append("\"avatarKhachHang\":\"").append(escapeJson(avatarKh)).append("\",");
        warrantyObj.append("\"anhSanPham\":\"").append(escapeJson(anhSp)).append("\",");
        warrantyObj.append("\"thuongHieu\":\"").append(escapeJson(brand)).append("\",");
        warrantyObj.append("\"ngayKichHoat\":\"").append(escapeJson(ngayKichHoatStr)).append("\",");
        warrantyObj.append("\"ngayHetHan\":\"").append(escapeJson(ngayHetHanStr)).append("\",");
        warrantyObj.append("\"thoiHanThang\":").append(w.getThoiHanThang()).append(",");
        warrantyObj.append("\"trangThai\":\"").append(escapeJson(w.getTrangThai())).append("\",");
        warrantyObj.append("\"conHieuLuc\":").append(w.isValid()).append(",");
        warrantyObj.append("\"ketQuaThamDinh\":\"")
                .append(escapeJson(w.getKetQuaThamDinh() != null ? w.getKetQuaThamDinh() : "")).append("\"");
        warrantyObj.append("}");

        StringBuilder json = new StringBuilder();
        json.append("{");
        json.append("\"success\":true,");
        json.append("\"found\":true,");
        json.append("\"warranty\":").append(warrantyObj.toString()).append(",");
        // Duy trì cả các thuộc tính phẳng ở root level để tương thích 100% mọi frontend
        json.append(warrantyObj.substring(1));

        out.print(json.toString());
    }

    private boolean isOrderBasedLookup(String input) {
        if (input == null) return false;
        return input.trim().matches("(?i)^#?(?:DH0*)?\\d+$");
    }

    private BaoHanhSanPham lookupAuthorizedOrderWarranty(String input, NguoiDung user) {
        if (user == null || input == null) return null;
        String digits = input.trim().replaceAll("[^0-9]", "");
        if (digits.isEmpty()) return null;
        try {
            int ordId = Integer.parseInt(digits);
            DonHang ord = orderDAO.getOrderById(ordId);
            if (ord == null || (!user.isAdmin() && ord.getMaNguoiDung() != user.getMaNguoiDung())) {
                return null;
            }
            List<BaoHanhSanPham> list = warrantyDAO.getWarrantiesByOrderId(ordId);
            return (list != null && !list.isEmpty()) ? list.get(0) : null;
        } catch (NumberFormatException ignored) {
            return null;
        }
    }

    private String escapeJson(String input) {
        if (input == null)
            return "";
        return input.replace("\\", "\\\\")
                .replace("\"", "\\\"")
                .replace("\b", "\\b")
                .replace("\f", "\\f")
                .replace("\n", "\\n")
                .replace("\r", "\\r")
                .replace("\t", "\\t");
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");
        HttpSession session = request.getSession(false);
        NguoiDung user = (session != null) ? (NguoiDung) session.getAttribute("user") : null;
        if (user == null) {
            request.getSession(true).setAttribute("errorMessage", "Vui lòng đăng nhập để gửi yêu cầu bảo hành!");
            response.sendRedirect(request.getContextPath() + "/login");
            return;
        }

        String sessionCsrf = (String) session.getAttribute("csrfToken");
        String requestCsrf = request.getParameter("csrfToken");
        if (requestCsrf == null || requestCsrf.trim().isEmpty()) {
            requestCsrf = request.getHeader("X-CSRF-TOKEN");
        }
        if (!com.javaweb.utils.CSRFUtils.validateToken(sessionCsrf, requestCsrf)) {
            response.sendError(HttpServletResponse.SC_FORBIDDEN, "Invalid CSRF Token");
            return;
        }

        String serialVot = request.getParameter("serialVot");
        String maDinhDanhDH = request.getParameter("maDinhDanhDH");
        if (maDinhDanhDH == null || maDinhDanhDH.trim().isEmpty()) {
            maDinhDanhDH = request.getParameter("maDonHangTenSP");
        }
        String tenSanPham = request.getParameter("tenSanPham");
        String hoTen = request.getParameter("hoTen");
        String soDienThoai = request.getParameter("soDienThoai");
        String lyDo = request.getParameter("lyDoBaoHanh");
        if (lyDo == null || lyDo.trim().isEmpty()) {
            lyDo = request.getParameter("moTaLoi");
        }
        String maDonHangStr = request.getParameter("maDonHang");

        if (serialVot == null || serialVot.trim().isEmpty() || lyDo == null || lyDo.trim().isEmpty()) {
            session.setAttribute("errorMessage",
                    "Vui lòng nhập đầy đủ Mã Serial khắc laser và Mô tả chi tiết tình trạng hư hỏng!");
            response.sendRedirect(request.getContextPath() + "/warranty/claim");
            return;
        }

        String trimmedSerial = serialVot.trim().toUpperCase();
        int userId = user.getMaNguoiDung();
        boolean isAdmin = user.isAdmin();
        int orderId = 0;
        try {
            if (maDonHangStr != null && !maDonHangStr.trim().isEmpty()) {
                orderId = Integer.parseInt(maDonHangStr.trim().replaceAll("[^0-9]", ""));
            }
        } catch (Exception ignored) {
        }

        if (orderId > 0 && !isAdmin) {
            DonHang ord = orderDAO.getOrderById(orderId);
            if (ord == null || ord.getMaNguoiDung() != userId) {
                response.sendError(HttpServletResponse.SC_FORBIDDEN,
                        "Bạn không có quyền gửi yêu cầu bảo hành cho đơn hàng không thuộc tài khoản của mình.");
                return;
            }
        }

        String fullReason = "[Mã DH_SP: " + (maDinhDanhDH != null ? maDinhDanhDH : "N/A") + " | KH: "
                + (hoTen != null ? hoTen : "Khách hàng") + " - SĐT: " + (soDienThoai != null ? soDienThoai : "") + "] "
                + lyDo.trim();

        BaoHanhSanPham existing = warrantyDAO.getWarrantyBySerial(trimmedSerial);
        if (existing != null) {
            boolean ownsWarranty = isAdmin || (existing.getMaKhachHang() > 0 && existing.getMaKhachHang() == userId);
            if (!ownsWarranty && existing.getMaKhachHang() <= 0 && existing.getMaDonHang() > 0) {
                DonHang existingOrder = orderDAO.getOrderById(existing.getMaDonHang());
                ownsWarranty = (existingOrder != null && existingOrder.getMaNguoiDung() == userId);
            }
            if (!ownsWarranty) {
                response.sendError(HttpServletResponse.SC_FORBIDDEN,
                        "Bạn không có quyền cập nhật hồ sơ bảo hành không thuộc tài khoản của mình.");
                return;
            }
            existing.setTrangThai(BaoHanhSanPham.STATUS_PROCESSING);
            String oldReason = existing.getLyDoBaoHanh() != null ? existing.getLyDoBaoHanh() + " | " : "";
            existing.setLyDoBaoHanh(oldReason + fullReason);
            warrantyDAO.updateWarrantyClaim(existing.getMaBaoHanh(), BaoHanhSanPham.STATUS_PROCESSING,
                    existing.getLyDoBaoHanh(), "Đang chờ chuyên viên kỹ thuật tiếp nhận & thẩm định vết nứt carbon");
        } else {
            if (!isAdmin && orderId <= 0) {
                response.sendError(HttpServletResponse.SC_FORBIDDEN,
                        "Vui lòng chọn đơn hàng hợp lệ thuộc tài khoản của bạn để gửi yêu cầu bảo hành.");
                return;
            }
            BaoHanhSanPham newClaim = new BaoHanhSanPham(0, trimmedSerial, orderId, userId, 0,
                    (tenSanPham != null && !tenSanPham.trim().isEmpty()) ? tenSanPham.trim()
                            : "Vợt Cầu Lông Chính Hãng",
                    12);
            newClaim.setMaDinhDanhDH(maDinhDanhDH);
            newClaim.setTrangThai(BaoHanhSanPham.STATUS_PROCESSING);
            newClaim.setLyDoBaoHanh(fullReason);
            newClaim.setKetQuaThamDinh("Chờ tiếp nhận tại phòng Kỹ thuật Smash");
            warrantyDAO.createWarranty(newClaim);
        }

        // Gửi thông báo trực tiếp cho toàn bộ Admin và chuyển hướng khách hàng
        try {
            List<NguoiDung> adminUsers = new com.javaweb.dao.UserDAO().getAdminUsers();
            if (adminUsers != null) {
                for (NguoiDung admin : adminUsers) {
                    ThongBao tbAdmin = new ThongBao();
                    tbAdmin.setMaNguoiDung(admin.getMaNguoiDung());
                    tbAdmin.setLoaiThongBao("ADMIN_ALERT");
                    tbAdmin.setTieuDe("[BẢO HÀNH] Yêu cầu thẩm định mới: " + trimmedSerial + " ("
                            + (hoTen != null ? hoTen : "Khách hàng") + ")");
                    tbAdmin.setNoiDung("Khách hàng " + (hoTen != null ? hoTen : "Khách hàng") + " (SĐT: "
                            + (soDienThoai != null ? soDienThoai : "")
                            + ") vừa gửi yêu cầu thẩm định bảo hành cho cây vợt serial " + trimmedSerial + ". Mô tả hư hỏng: "
                            + lyDo.trim());
                    tbAdmin.setLienKet(request.getContextPath() + "/admin/warranty?serial=" + trimmedSerial);
                    thongBaoDAO.insertNotification(tbAdmin);
                }
            }

            session.setAttribute("successMessage",
                    "Gửi yêu cầu bảo hành thành công! Mã Serial Laser: " + trimmedSerial
                            + ". Bộ phận Kỹ thuật & Quản trị viên Badminton Shop sẽ thẩm định và liên hệ qua SĐT "
                            + (soDienThoai != null ? soDienThoai : "") + " trong 24h.");
            response.sendRedirect(request.getContextPath() + "/warranty/claim?serial=" + trimmedSerial);
        } catch (Exception e) {
            response.sendRedirect(request.getContextPath() + "/warranty/claim?serial=" + trimmedSerial);
        }
    }
}
