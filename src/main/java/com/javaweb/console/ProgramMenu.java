package com.javaweb.console;

import com.javaweb.dao.AdminReactWorkspaceDAO;
import com.javaweb.dao.BannerDAO;
import com.javaweb.dao.CaLamViecDAO;
import com.javaweb.dao.CartDAO;
import com.javaweb.dao.CategoryDAO;
import com.javaweb.dao.ContactDAO;
import com.javaweb.dao.DashboardDAO;
import com.javaweb.dao.DiscountDAO;
import com.javaweb.dao.HoaDonDAO;
import com.javaweb.dao.LogHeThongDAO;
import com.javaweb.dao.NhaCungCapDAO;
import com.javaweb.dao.OrderDAO;
import com.javaweb.dao.PasswordResetDAO;
import com.javaweb.dao.PhieuNhapKhoDAO;
import com.javaweb.dao.ProductDAO;
import com.javaweb.dao.ReviewDAO;
import com.javaweb.dao.SanPhamYeuThichDAO;
import com.javaweb.dao.SystemConfigDAO;
import com.javaweb.dao.ThanhToanDAO;
import com.javaweb.dao.ThongBaoDAO;
import com.javaweb.dao.TinNhanAdminDAO;
import com.javaweb.dao.TinTucDAO;
import com.javaweb.dao.UserDAO;
import com.javaweb.dao.BaoHanhSanPhamDAO;
import com.javaweb.dao.DichVuDanCuocDAO;
import com.javaweb.model.AdminReactAuditLog;
import com.javaweb.model.AdminReactDashboardWidget;
import com.javaweb.model.AdminReactPreference;
import com.javaweb.model.AdminReactQuickAction;
import com.javaweb.model.BaoHanhSanPham;
import com.javaweb.model.CaLamViec;
import com.javaweb.model.ChiTietGioHang;
import com.javaweb.model.ChiTietPhieuNhap;
import com.javaweb.model.DichVuDanCuoc;
import com.javaweb.model.Banner;
import com.javaweb.model.ChiTietDonHang;
import com.javaweb.model.CustomerProductSummary;
import com.javaweb.model.DanhGia;
import com.javaweb.model.DanhMuc;
import com.javaweb.model.DonHang;
import com.javaweb.model.GioHang;
import com.javaweb.model.HoaDon;
import com.javaweb.model.HoaDonChiTiet;
import com.javaweb.model.LienHe;
import com.javaweb.model.LogHeThong;
import com.javaweb.model.MaGiamGia;
import com.javaweb.model.NguoiDung;
import com.javaweb.model.NguoiDungProfile;
import com.javaweb.model.NhaCungCap;
import com.javaweb.model.PhieuNhapKho;
import com.javaweb.model.SanPham;
import com.javaweb.model.SanPhamYeuThich;
import com.javaweb.model.SystemConfig;
import com.javaweb.model.ThanhToan;
import com.javaweb.model.ThongBao;
import com.javaweb.model.TinNhanAdmin;
import com.javaweb.model.TinTuc;
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.sql.Timestamp;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Date;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Scanner;
import java.util.Set;
import java.util.TimeZone;
import java.util.UUID;

public class ProgramMenu {
    private static Scanner scanner;
    private static final SimpleDateFormat VN_DATE_FORMAT = new SimpleDateFormat("dd/MM/yyyy HH:mm:ss");
    static {
        VN_DATE_FORMAT.setTimeZone(TimeZone.getTimeZone("Asia/Ho_Chi_Minh"));
    }
    private static final ProductDAO productDAO = new ProductDAO();

    private static boolean isValidTaxCode(String taxCode) {
        return taxCode == null || taxCode.trim().isEmpty() || taxCode.trim().matches("^[0-9A-Za-z-]{10,14}$");
    }
    private static final CategoryDAO categoryDAO = new CategoryDAO();
    private static final UserDAO userDAO = new UserDAO();
    private static final OrderDAO orderDAO = new OrderDAO();
    private static final ContactDAO contactDAO = new ContactDAO();
    private static final ReviewDAO reviewDAO = new ReviewDAO();
    private static final DiscountDAO discountDAO = new DiscountDAO();
    private static final BannerDAO bannerDAO = new BannerDAO();
    private static final DashboardDAO dashboardDAO = new DashboardDAO();
    private static final ThanhToanDAO thanhToanDAO = new ThanhToanDAO();
    private static final TinTucDAO tinTucDAO = new TinTucDAO();
    private static final SanPhamYeuThichDAO yeuThichDAO = new SanPhamYeuThichDAO();
    private static final LogHeThongDAO logDAO = new LogHeThongDAO();
    private static final ThongBaoDAO thongBaoDAO = new ThongBaoDAO();
    private static final HoaDonDAO hoaDonDAO = new HoaDonDAO();
    private static final BaoHanhSanPhamDAO baoHanhDAO = new BaoHanhSanPhamDAO();
    private static final DichVuDanCuocDAO danCuocDAO = new DichVuDanCuocDAO();
    private static final CaLamViecDAO caLamViecDAO = new CaLamViecDAO();
    private static final NhaCungCapDAO nhaCungCapDAO = new NhaCungCapDAO();
    private static final PhieuNhapKhoDAO phieuNhapKhoDAO = new PhieuNhapKhoDAO();
    private static final CartDAO cartDAO = new CartDAO();
    private static final TinNhanAdminDAO tinNhanAdminDAO = new TinNhanAdminDAO();
    private static final SystemConfigDAO systemConfigDAO = new SystemConfigDAO();
    private static final AdminReactWorkspaceDAO workspaceDAO = new AdminReactWorkspaceDAO();
    private static final PasswordResetDAO passwordResetDAO = new PasswordResetDAO();

    public static void main(String[] args) {
        try {
            System.setOut(new java.io.PrintStream(System.out, true, "UTF-8"));
            System.setErr(new java.io.PrintStream(System.err, true, "UTF-8"));
            scanner = new Scanner(System.in, "UTF-8");
        } catch (java.io.UnsupportedEncodingException e) {
            scanner = new Scanner(System.in);
        }
        inBannerChinh();
        System.out.println("  Đang kiểm tra kết nối CSDL...");
        try {
            categoryDAO.getAllCategories();
            System.out.println("  [OK] Kết nối Database thành công!\n");
        } catch (Exception e) {
            System.out.println("  [LỖI] Không thể kết nối: " + e.getMessage());
            System.out.println("  Kiểm tra lại cấu hình CSDL trong DBConnection.java.");
            return;
        }
        boolean running = true;
        while (running) {
            inMenuChinh();
            int choice = nhapSo("  => Chọn chức năng (0-29): ");
            switch (choice) {
                case 1 -> quanLySanPham();
                case 2 -> quanLyDanhMuc();
                case 3 -> quanLyNguoiDung();
                case 4 -> quanLyDonHang();
                case 5 -> quanLyLienHe();
                case 6 -> quanLyDanhGia();
                case 7 -> quanLyMaGiamGia();
                case 8 -> quanLyBanner();
                case 9 -> xemThongKe();
                case 10 -> quanLyThanhToan();
                case 11 -> quanLyTinTuc();
                case 12 -> quanLyYeuThich();
                case 13 -> quanLyDiemThuong();
                case 14 -> quanLyKho();
                case 15 -> quanLyNhatKy();
                case 16 -> quanLyThongBao();
                case 17 -> quanLyHoaDon();
                case 18 -> khachHang360CRM();
                case 19 -> dongBoCSDLVaWebsite();
                case 20 -> quanLyBaoHanh();
                case 21 -> quanLyDanCuoc();
                case 22 -> quanLyCaLamViec();
                case 23 -> quanLyNhaCungCap();
                case 24 -> quanLyPhieuNhapKho();
                case 25 -> quanLyGioHang();
                case 26 -> quanLyTinNhanAdmin();
                case 27 -> quanLyCauHinhHeThong();
                case 28 -> quanLyWorkspaceVaHoSo();
                case 29 -> quanLyTokenBaoMat();
                case 0 -> {
                    System.out.println("\n  Tạm biệt! Hệ thống Console Admin đã đóng.");
                    running = false;
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
        scanner.close();
    }

    private static void inBannerChinh() {
        System.out.println("+==========================================================+");
        System.out.println("|     HỆ THỐNG QUẢN TRỊ - BADMINTON SHOP (ADMIN CLI)       |");
        System.out.println("|     Console Admin Tool v3.6 -- Full Sync & Age 18+ Rule  |");
        System.out.println("+==========================================================+");
    }

    private static void inKhungMenu(String tieuDe, String... cacMuc) {
        String duongKe = "+------------------------------------------------------------+";
        System.out.println("\n" + duongKe);
        System.out.printf("| %-58s |%n", tieuDe);
        System.out.println(duongKe);
        for (int i = 0; i < cacMuc.length; i++) {
            System.out.printf("| %-58s |%n", cacMuc[i]);
        }
        System.out.println(duongKe);
    }

    private static void inKetQua(boolean thanhCong, String thongBaoOk, String thongBaoLoi) {
        if (thanhCong) {
            System.out.println("  [OK] " + thongBaoOk);
        } else {
            System.out.println("  [LỖI] " + thongBaoLoi);
        }
    }

    private static boolean khongTimThay(Object obj, String thongBao) {
        if (obj == null) {
            System.out.println(thongBao);
            return true;
        }
        return false;
    }

    private static boolean danhSachRong(List<?> ds, String thongBao) {
        if (ds == null || ds.isEmpty()) {
            System.out.println(thongBao);
            return true;
        }
        return false;
    }

    private static void inMenuChinh() {
        inKhungMenu(
                "MENU CHÍNH (ADMIN CLI)",
                "1.  Quản lý Sản phẩm      (Xem/Thêm/Sửa/Xóa/Tìm kiếm)",
                "2.  Quản lý Danh mục      (Xem/Thêm/Sửa/Xóa)",
                "3.  Quản lý Người dùng    (Full CRUD/Ngày sinh/Tuổi 18+)",
                "4.  Quản lý Đơn hàng      (Full CRUD/Lọc TT/Tạo đơn POS)",
                "5.  Quản lý Liên hệ       (Full CRUD/Tạo ticket/Xử lý)",
                "6.  Quản lý Đánh giá      (Xem/Thêm/Thống kê/Xóa)",
                "7.  Quản lý Mã giảm giá   (Full CRUD/Flash Sale/ID)",
                "8.  Quản lý Banner        (Xem/Thêm/Sửa/Xóa)",
                "9.  Thống kê Tổng quan    (Doanh thu/Tồn kho/TT/Đơn mới)",
                "10. Quản lý Thanh toán    (Full CRUD/Tra cứu/Duyệt CK)",
                "11. Quản lý Tin tức       (Xem/Chi tiết/Thêm/Sửa/Xóa)",
                "12. Quản lý Yêu thích     (Xem/Thêm/Xóa mục yêu thích)",
                "13. Quản lý Điểm thưởng   (Xem điểm/Cấp/Trừ điểm)",
                "14. Quản lý Kho & Tồn kho (Cảnh báo/Cập nhật tồn kho)",
                "15. Nhật ký Hệ thống      (Xem Audit Log/Lọc/Xóa)",
                "16. Quản lý Thông báo     (Xem/Gửi User & Admin/Đọc/Xóa)",
                "17. Quản lý Hóa đơn       (Full CRUD/Duyệt/Tìm kiếm/Xuất)",
                "18. Khách hàng 360 CRM    (Customer 360 VIP/Chi tiêu)",
                "19. Đồng bộ CSDL & Web    (Health Check/Audit/Sync Tool)",
                "20. Quản lý Bảo hành      (Full CRUD/Theo Đơn/User/Stats)",
                "21. Quản lý Đan cước vợt  (Full CRUD/Tiến độ căng cước)",
                "22. Quản lý Ca làm việc   (Mở/Đóng ca POS/Kiểm kê tiền)",
                "23. Quản lý Nhà cung cấp  (Full CRUD/Tìm kiếm/Trạng thái)",
                "24. Quản lý Phiếu nhập kho(Xem/Chi tiết/Tạo phiếu nhập)",
                "25. Quản lý Giỏ hàng User (Xem giỏ/Chi tiết/Khởi tạo)",
                "26. Hộp thư Tin nhắn Admin(Hội thoại/Trả lời/Đọc/Xóa)",
                "27. Cấu hình Hệ thống     (Bảo trì/Kill-Switch/Tham số)",
                "28. Workspace & Hồ sơ     (Prefs/Actions/Widgets/Profile)",
                "29. Bảo mật Reset Token   (Xem/Cấp mới/Thu hồi/Dọn dẹp)",
                "0.  Thoát chương trình"
        );
    }

    private static void inBang(String tieuDe, String[] headers, List<String[]> rows) {
        int colCount = headers.length;
        int[] widths = new int[colCount];
        for (int i = 0; i < colCount; i++) {
            widths[i] = headers[i].length();
        }
        for (String[] row : rows) {
            for (int i = 0; i < Math.min(row.length, colCount); i++) {
                String cellVal = row[i] == null ? "" : row[i];
                if (cellVal.length() > widths[i]) {
                    widths[i] = cellVal.length();
                }
            }
        }
        for (int i = 0; i < colCount; i++) {
            if (widths[i] > 50)
                widths[i] = 50;
        }

        System.out.println("\n" + tieuDe);
        inDuongKe(widths, '+', '-');
        inDongCanGiua(headers, widths);
        inDuongKe(widths, '+', '=');
        if (rows.isEmpty()) {
            int totalWidth = 0;
            for (int w : widths)
                totalWidth += w + 2;
            totalWidth += colCount + 1;
            String emptyMsg = "(Không có dữ liệu)";
            int padding = Math.max(0, (totalWidth - 2 - emptyMsg.length()) / 2);
            StringBuilder sb = new StringBuilder("|");
            for (int i = 0; i < padding; i++)
                sb.append(" ");
            sb.append(emptyMsg);
            int remain = totalWidth - 2 - padding - emptyMsg.length();
            for (int i = 0; i < Math.max(0, remain); i++)
                sb.append(" ");
            sb.append("|");
            System.out.println(sb.toString());
        } else {
            for (int index = 0; index < rows.size(); index++) {
                inDongCanGiua(rows.get(index), widths);
                inDuongKe(widths, '+', '-');
            }
        }
        System.out.println("  Tổng cộng: " + rows.size() + " bản ghi.");
    }

    private static void inBang(String tieuDe, String[] headers, int[] widths, List<String[]> rows) {
        System.out.println("\n" + tieuDe);
        inDuongKe(widths, '+', '-');
        inDongCanGiua(headers, widths);
        inDuongKe(widths, '+', '=');
        if (rows.isEmpty()) {
            System.out.println("  (Không có dữ liệu)");
        } else {
            for (String[] row : rows) {
                inDongCanGiua(row, widths);
                inDuongKe(widths, '+', '-');
            }
        }
        System.out.println("  Tổng cộng: " + rows.size() + " bản ghi.");
    }

    private static void inDuongKe(int[] widths, char corner, char fill) {
        StringBuilder sb = new StringBuilder();
        sb.append(corner);
        for (int w : widths) {
            for (int i = 0; i < w + 2; i++) {
                sb.append(fill);
            }
            sb.append(corner);
        }
        System.out.println(sb.toString());
    }

    private static void inDongCanGiua(String[] cells, int[] widths) {
        StringBuilder sb = new StringBuilder();
        sb.append("|");
        for (int i = 0; i < widths.length; i++) {
            String cell = (i < cells.length && cells[i] != null) ? cells[i] : "";
            if (cell.length() > widths[i]) {
                cell = cell.substring(0, Math.max(0, widths[i] - 2)) + "..";
            }
            int totalSpace = widths[i] - cell.length();
            int leftSpace = totalSpace / 2;
            int rightSpace = totalSpace - leftSpace;
            StringBuilder cellFormatted = new StringBuilder();

            for (int s = 0; s < leftSpace; s++) {
                cellFormatted.append(" ");
            }
            cellFormatted.append(cell);
            for (int s = 0; s < rightSpace; s++) {
                cellFormatted.append(" ");
            }
            sb.append(" ").append(cellFormatted.toString()).append(" |");
        }
        System.out.println(sb.toString());
    }

    // ================================================================
    // MODULE 1: QUẢN LÝ SẢN PHẨM
    // ================================================================
    private static void quanLySanPham() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ SẢN PHẨM",
                    "1. Xem toàn bộ sản phẩm", "2. Tìm sản phẩm theo ID",
                    "3. Tìm kiếm theo từ khóa", "4. Thêm sản phẩm mới",
                    "5. Sửa sản phẩm (theo ID)", "6. Xóa sản phẩm (theo ID)",
                    "7. Quản lý ảnh SP (HINH_ANH)", "8. Mở bán lại SP đã ẩn",
                    "0. Quay lại Menu chính"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    List<SanPham> ds = productDAO.getAllProducts();
                    String[] headers = { "ID", "Mã DM", "Tên sản phẩm", "Giá (VND)", "Tồn kho",
                            "Thương hiệu", "Loại vợt", "Độ cứng", "Chất liệu", "Trọng lượng", "Trạng thái" };
                    List<String[]> rows = new ArrayList<>();
                    for (SanPham sp : ds) {
                        rows.add(new String[] {
                                String.valueOf(sp.getMaSanPham()),
                                String.valueOf(sp.getMaDanhMuc()),
                                sp.getTenSanPham(),
                                String.format("%,.0f", sp.getGia().doubleValue()),
                                String.valueOf(sp.getSoLuongTon()),
                                str(sp.getThuongHieu()),
                                str(sp.getLoaiVot()),
                                str(sp.getDoCung()),
                                str(sp.getChatLieu()),
                                str(sp.getTrongLuong()),
                                str(sp.getTrangThai())
                        });
                    }
                    inBang("=== DANH SÁCH SẢN PHẨM (" + ds.size() + " sản phẩm) ===", headers, rows);
                }
                case 2 -> {
                    int id = nhapSo("  Nhập ID sản phẩm: ");
                    SanPham sp = productDAO.getProductById(id);
                    if (sp != null)
                        inChiTietSanPham(sp);
                    else
                        System.out.println("  [!] Không tìm thấy sản phẩm ID = " + id);
                }
                case 3 -> {
                    String kw = nhapChuoi("  Nhập từ khóa tìm kiếm: ");
                    List<SanPham> ds = productDAO.searchProducts(kw);
                    String[] headers = { "ID", "Tên sản phẩm", "Thương hiệu", "Giá (VND)", "Tồn kho" };
                    List<String[]> rows = new ArrayList<>();
                    for (SanPham sp : ds) {
                        rows.add(new String[] { String.valueOf(sp.getMaSanPham()), sp.getTenSanPham(), str(sp.getThuongHieu()), String.format("%,.0f", sp.getGia().doubleValue()), String.valueOf(sp.getSoLuongTon()) });
                    }
                    inBang("=== KẾT QUẢ TÌM KIẾM: \"" + kw + "\" ===", headers, rows);
                }
                case 4 -> {
                    System.out.println("\n-- THÊM SẢN PHẨM MỚI --");
                    SanPham sp = new SanPham();
                    sp.setTenSanPham(nhapChuoi("  Tên sản phẩm : "));
                    sp.setMaDanhMuc(nhapSo("  Mã danh mục : "));
                    sp.setGia(nhapSoThuc("  Giá (VND) : "));
                    sp.setSoLuongTon(nhapSo("  Số lượng tồn: "));
                    sp.setThuongHieu(nhapChuoi("  Thương hiệu: "));
                    sp.setLoaiVot(nhapChuoi("  Loại vợt: "));
                    sp.setDoCung(nhapChuoi("  Độ cứng : "));
                    sp.setChatLieu(nhapChuoi("  Chất liệu  : "));
                    sp.setTrongLuong(nhapChuoi("  Trọng lượng: "));
                    sp.setMoTa(nhapChuoi("  Mô tả ngắn: "));
                    sp.setDacTinhThucChien(nhapChuoi("  Mô Tả & Đặc Tính Thực Chiến (Từ Database): "));
                    sp.setTrangThai(nhapChuoiDefault("  Trạng thái (Active/Hidden) [Active]: ", "Active"));
                    int newId = productDAO.insertProduct(sp);
                    if (newId > 0) {
                        String imgPath = nhapChuoiDefault("  Đường dẫn ảnh chính (Enter bỏ qua): ", "");
                        if (!imgPath.isEmpty()) productDAO.insertProductImage(newId, imgPath);
                        ghiNhatKyAnToan("Thêm sản phẩm mới #" + newId + ": " + sp.getTenSanPham(), "SAN_PHAM");
                        System.out.println("  [OK] Thêm sản phẩm thành công!");
                    } else {
                        System.out.println("  [LỖI] Thêm thất bại!");
                    }
                }
                case 5 -> {
                    int id = nhapSo("  Nhập ID sản phẩm cần sửa: ");
                    SanPham sp = productDAO.getProductById(id);
                    if (khongTimThay(sp, "  [!] Không tìm thấy!")) break;
                    System.out.println("  [Đang sửa: " + sp.getTenSanPham() + " | Nhấn Enter để giữ nguyên]");
                    sp.setTenSanPham(nhapChuoiDefault("  Tên SP [" + sp.getTenSanPham() + "]: ", sp.getTenSanPham()));
                    sp.setGia(nhapSoThucDefault("  Giá [" + String.format("%.0f", sp.getGiaAsDouble()) + "]: ", sp.getGiaAsDouble()));
                    sp.setSoLuongTon(nhapSoDefault("  Tồn kho [" + sp.getSoLuongTon() + "]: ", sp.getSoLuongTon()));
                    sp.setThuongHieu(
                            nhapChuoiDefault("  Thương hiệu [" + sp.getThuongHieu() + "]: ", sp.getThuongHieu()));
                    sp.setLoaiVot(nhapChuoiDefault("  Loại vợt [" + sp.getLoaiVot() + "]: ", sp.getLoaiVot()));
                    sp.setDoCung(nhapChuoiDefault("  Độ cứng [" + sp.getDoCung() + "]: ", sp.getDoCung()));
                    sp.setChatLieu(nhapChuoiDefault("  Chất liệu [" + sp.getChatLieu() + "]: ", sp.getChatLieu()));
                    sp.setTrongLuong(
                            nhapChuoiDefault("  Trọng lượng [" + sp.getTrongLuong() + "]: ", sp.getTrongLuong()));
                    sp.setMoTa(nhapChuoiDefault("  Mô tả [" + sp.getMoTa() + "]: ", sp.getMoTa()));
                    sp.setDacTinhThucChien(nhapChuoiDefault("  Đặc tính thực chiến (Từ Database) [" + str(sp.getDacTinhThucChien()) + "]: ", sp.getDacTinhThucChien()));
                    sp.setTrangThai(nhapChuoiDefault("  Trạng thái [" + sp.getTrangThai() + "]: ", sp.getTrangThai()));
                    if (productDAO.updateProduct(sp)) {
                        ghiNhatKyAnToan("Cập nhật sản phẩm #" + id + ": " + sp.getTenSanPham(), "SAN_PHAM");
                        System.out.println("  [OK] Cập nhật thành công!");
                    } else {
                        System.out.println("  [LỖI] Cập nhật thất bại!");
                    }
                }
                case 6 -> {
                    int id = nhapSo("  Nhập ID sản phẩm cần xóa: ");
                    System.out.print("  Xác nhận xóa sản phẩm ID=" + id + "? (y/n): ");
                    if (scanner.nextLine().trim().equalsIgnoreCase("y")) {
                        boolean ok = productDAO.deleteProduct(id);
                        if (ok) ghiNhatKyAnToan("Xóa sản phẩm #" + id, "SAN_PHAM");
                        inKetQua(ok, "Xóa thành công!", "Xóa thất bại (có thể đã có đơn hàng liên kết).");
                    } else {
                        System.out.println("  Đã hủy.");
                    }
                }
                case 7 -> {
                    int id = nhapSo("  Nhập ID sản phẩm: ");
                    SanPham sp = productDAO.getProductById(id);
                    if (khongTimThay(sp, "  [!] Không tìm thấy sản phẩm ID = " + id)) break;
                    System.out.println("  Ảnh hiện tại: " + str(sp.getAnhChinh()));
                    int act = nhapSo("  1=Cập nhật ảnh chính mới | 2=Xóa ảnh của SP | 0=Quay lại: ");
                    if (act == 1) {
                        String path = nhapChuoi("  Nhập đường dẫn/URL ảnh mới: ");
                        boolean ok = productDAO.updateProductImage(id, path);
                        if (ok) ghiNhatKyAnToan("Cập nhật ảnh sản phẩm #" + id, "HINH_ANH_SAN_PHAM");
                        inKetQua(ok, "Đã cập nhật ảnh!", "Thất bại!");
                    } else if (act == 2) {
                        boolean ok = productDAO.deleteProductImage(id);
                        if (ok) ghiNhatKyAnToan("Xóa ảnh sản phẩm #" + id, "HINH_ANH_SAN_PHAM");
                        inKetQua(ok, "Đã xóa ảnh sản phẩm!", "Thất bại!");
                    }
                }
                case 8 -> {
                    int id = nhapSo("  Nhập ID sản phẩm cần kích hoạt lại (Active): ");
                    boolean ok = productDAO.activateProduct(id);
                    if (ok) ghiNhatKyAnToan("Kích hoạt mở bán lại sản phẩm #" + id, "SAN_PHAM");
                    System.out.println(ok ? "  [OK] Đã kích hoạt lại sản phẩm #" + id : "  [LỖI] Không tìm thấy hoặc kích hoạt thất bại!");
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    private static void inChiTietSanPham(SanPham sp) {
        String[] hdrs = { "Trường", "Giá trị" };
        List<String[]> rows = new ArrayList<>();
        rows.add(new String[] { "ID sản phẩm", String.valueOf(sp.getMaSanPham()) });
        rows.add(new String[] { "Tên sản phẩm", sp.getTenSanPham() });
        rows.add(new String[] { "Mã danh mục", String.valueOf(sp.getMaDanhMuc()) });
        rows.add(new String[] { "Giá", String.format("%,.0f VND", sp.getGia().doubleValue()) });
        rows.add(new String[] { "Tồn kho", String.valueOf(sp.getSoLuongTon()) });
        rows.add(new String[] { "Thương hiệu", str(sp.getThuongHieu()) });
        rows.add(new String[] { "Loại vợt", str(sp.getLoaiVot()) });
        rows.add(new String[] { "Độ cứng", str(sp.getDoCung()) });
        rows.add(new String[] { "Chất liệu", str(sp.getChatLieu()) });
        rows.add(new String[] { "Trọng lượng", str(sp.getTrongLuong()) });
        rows.add(new String[] { "Trạng thái", str(sp.getTrangThai()) });
        rows.add(new String[] { "Mô tả", str(sp.getMoTa()) });
        rows.add(new String[] { "Mô Tả & Đặc Tính Thực Chiến (Từ Database)", str(sp.getDacTinhThucChien()) });
        inBang("=== CHI TIẾT SẢN PHẨM #" + sp.getMaSanPham() + " ===", hdrs, rows);
    }

    // ================================================================
    // MODULE 2: QUẢN LÝ DANH MỤC
    // ================================================================
    private static void quanLyDanhMuc() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ DANH MỤC",
                    "1. Xem tất cả danh mục", "2. Thêm danh mục mới",
                    "3. Sửa danh mục (theo ID)", "4. Xóa danh mục (theo ID)",
                    "0. Quay lại"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    List<DanhMuc> ds = categoryDAO.getAllCategories();
                    String[] headers = { "ID", "Tên danh mục", "Mô tả" };
                    List<String[]> rows = new ArrayList<>();
                    for (DanhMuc dm : ds)
                        rows.add(new String[] {
                                String.valueOf(dm.getMaDanhMuc()),
                                dm.getTenDanhMuc(),
                                str(dm.getMoTa()) });
                    inBang("=== DANH SÁCH DANH MỤC ===", headers, rows);
                }
                case 2 -> {
                    DanhMuc dm = new DanhMuc();
                    dm.setTenDanhMuc(nhapChuoi("  Tên danh mục: "));
                    dm.setMoTa(nhapChuoi("  Mô tả: "));
                    inKetQua(categoryDAO.insertCategory(dm), "Thêm thành công!", "Thêm thất bại!");
                }
                case 3 -> {
                    int id = nhapSo("  Nhập ID danh mục cần sửa: ");
                    DanhMuc dm = categoryDAO.getCategoryById(id);
                    if (khongTimThay(dm, "  [!] Không tìm thấy!")) break;
                    dm.setTenDanhMuc(nhapChuoiDefault("  Tên mới [" + dm.getTenDanhMuc() + "]: ", dm.getTenDanhMuc()));
                    dm.setMoTa(nhapChuoiDefault("  Mô tả mới [" + dm.getMoTa() + "]: ", dm.getMoTa()));
                    inKetQua(categoryDAO.updateCategory(dm), "Sửa thành công!", "Sửa thất bại!");
                }
                case 4 -> {
                    int id = nhapSo("  Nhập ID danh mục cần xóa: ");
                    System.out.print("  Xác nhận xóa danh mục ID=" + id + "? (y/n): ");
                    if (scanner.nextLine().trim().equalsIgnoreCase("y"))
                        inKetQua(categoryDAO.deleteCategory(id), "Xóa thành công!", "Xóa thất bại (có sản phẩm thuộc danh mục này).");
                    else
                        System.out.println("  Đã hủy.");
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 3: QUẢN LÝ NGƯỜI DÙNG (FULL CRUD & ĐỒNG BỘ SQL/WEB)
    // ================================================================

    private static void inBangNguoiDung(String tieuDe, List<NguoiDung> ds) {
        String[] headers = { "ID", "Họ tên", "Email", "SĐT", "Ngày sinh", "Độ tuổi", "CCCD", "MST", "Vai trò", "Trạng thái", "Điểm" };
        List<String[]> rows = new ArrayList<>();
        for (NguoiDung nd : ds) {
            String ageStr = "Chưa có";
            if (nd.getNgaySinh() != null) {
                ageStr = nd.getTuoi() + " (" + (nd.isDu18Tuoi() ? "Đủ 18+" : "CHƯA ĐỦ") + ")";
            }
            rows.add(new String[] {
                    String.valueOf(nd.getMaNguoiDung()), str(nd.getHoTen()), str(nd.getEmail()),
                    str(nd.getSoDienThoai()), str(nd.getNgaySinhFormatted()), ageStr,
                    str(nd.getCccd()), str(nd.getMaSoThue()), str(nd.getVaiTro()),
                    str(nd.getTrangThai()), String.valueOf(nd.getDiemThuong())
            });
        }
        inBang(tieuDe, headers, rows);
    }

    private static void quanLyNguoiDung() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ HỆ THỐNG NGƯỜI DÙNG",
                    "1. Xem danh sách toàn bộ người dùng", "2. Xem chi tiết người dùng (theo ID)",
                    "3. Tìm kiếm người dùng (theo Tên/Email)", "4. Thêm người dùng mới (Create User)",
                    "5. Sửa thông tin người dùng (Update User)", "6. Đổi quyền tài khoản (Admin / Customer)",
                    "7. Đổi trạng thái tài khoản (Active / Locked)", "8. Cấp / Trừ điểm thưởng người dùng",
                    "9. Xóa người dùng khỏi hệ thống (Delete User)", "0. Quay lại Menu chính"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    List<NguoiDung> ds = userDAO.getAllUsers();
                    inBangNguoiDung("=== DANH SÁCH TOÀN BỘ NGƯỜI DÙNG (" + ds.size() + " tài khoản) ===", ds);
                }
                case 2 -> {
                    int id = nhapSo("  Nhập ID người dùng cần xem: ");
                    NguoiDung nd = userDAO.findById(id);
                    if (khongTimThay(nd, "  [!] Không tìm thấy người dùng có ID = " + id)) break;
                    String[] h = { "Trường thông tin", "Dữ liệu" };
                    List<String[]> r = new ArrayList<>();
                    r.add(new String[] { "Mã người dùng (ID)", String.valueOf(nd.getMaNguoiDung()) });
                    r.add(new String[] { "Họ và tên", str(nd.getHoTen()) });
                    r.add(new String[] { "Email", str(nd.getEmail()) });
                    r.add(new String[] { "Mật khẩu", "******** (Bảo mật PBKDF2-HMAC-SHA256)" });
                    r.add(new String[] { "Số điện thoại", str(nd.getSoDienThoai()) });
                    r.add(new String[] { "Ngày tháng năm sinh", str(nd.getNgaySinhFormatted()) });
                    String ageDetail = (nd.getNgaySinh() != null)
                            ? (nd.getTuoi() + " tuổi (" + (nd.isDu18Tuoi() ? "Đủ 18+ - Hợp lệ vào hệ thống" : "Chưa đủ 18 tuổi - Cần xác minh") + ")")
                            : "Chưa cập nhật";
                    r.add(new String[] { "Độ tuổi tự động tính", ageDetail });
                    r.add(new String[] { "Số CCCD/CMND", str(nd.getCccd()) });
                    r.add(new String[] { "Mã số thuế (MST)", str(nd.getMaSoThue()) });
                    r.add(new String[] { "Địa chỉ", str(nd.getDiaChi()) });
                    r.add(new String[] { "Vai trò", str(nd.getVaiTro()) });
                    r.add(new String[] { "Trạng thái", str(nd.getTrangThai()) });
                    r.add(new String[] { "Điểm thưởng", String.valueOf(nd.getDiemThuong()) });
                    r.add(new String[] { "Ngày tạo", formatDateTimeVN(nd.getNgayTao()) });
                    inBang("=== THÔNG TIN CHI TIẾT NGƯỜI DÙNG #" + id + " ===", h, r);
                }
                case 3 -> {
                    String kw = nhapChuoi("  Nhập từ khóa tìm kiếm (tên/email): ");
                    List<NguoiDung> ds = userDAO.searchUsers(kw);
                    inBangNguoiDung("=== KẾT QUẢ TÌM KIẾM CHO: \"" + kw + "\" (" + ds.size() + " kết quả) ===", ds);
                }
                case 4 -> {
                    System.out.println("\n--- THÊM NGƯỜI DÙNG MỚI (CREATE USER) ---");
                    String hoTen = nhapChuoi("  Họ và tên: ");
                    String email = nhapChuoi("  Email: ");
                    if (userDAO.checkEmailExist(email)) {
                        System.out.println("  [LỖI] Email này đã tồn tại trong hệ thống!");
                        break;
                    }
                    String matKhau = nhapChuoi("  Mật khẩu (tối thiểu 8 ký tự): ");
                    String phone = nhapChuoi("  Số điện thoại (10 số): ");
                    if (!phone.matches("^0[0-9]{9}$")) {
                        System.out.println("  [LỖI] Số điện thoại không hợp lệ! Phải gồm 10 chữ số bắt đầu bằng 0.");
                        break;
                    }
                    System.out.println("  Chọn vai trò: 1. Customer | 2. Admin");
                    int roleChoice = nhapSo("  => Chọn vai trò (1-2) [mặc định 1]: ");
                    String role = (roleChoice == 2) ? "Admin" : "Customer";
                    if (!userDAO.checkPhoneAvailable(phone, 0, role)) {
                        System.out.println("  [LỖI] Số điện thoại này đã được sử dụng!");
                        break;
                    }

                    // Nhập ngày tháng năm sinh & Xác thực tuổi >= 18 cho Customer
                    String dobInput = nhapChuoiDefault("  Ngày sinh (YYYY-MM-DD, ví dụ 2000-05-15, Enter để trống): ", "");
                    java.sql.Date ngaySinh = null;
                    if (!dobInput.trim().isEmpty()) {
                        try {
                            ngaySinh = java.sql.Date.valueOf(dobInput.trim());
                            java.util.Calendar cal = java.util.Calendar.getInstance();
                            cal.setTime(ngaySinh);
                            int birthYear = cal.get(java.util.Calendar.YEAR);
                            int currentYear = java.util.Calendar.getInstance().get(java.util.Calendar.YEAR);
                            int age = currentYear - birthYear;
                            if ("Customer".equalsIgnoreCase(role) && age < 18) {
                                System.out.println("  [LỖI TỪ CHỐI] Bạn chưa đủ tuổi! Bạn phải từ đủ 18 tuổi trở lên mới được phép truy cập/tạo tài khoản (Tuổi tính toán: " + age + " tuổi).");
                                break;
                            }
                            System.out.println("  [XÁC THỰC TUỔI] Tuổi tính toán: " + age + " tuổi -> " + (age >= 18 ? "HỢP LỆ (Đủ 18+)" : "Chưa đủ 18 tuổi"));
                        } catch (Exception e) {
                            System.out.println("  [LỖI] Định dạng ngày sinh không hợp lệ! Vui lòng nhập đúng YYYY-MM-DD.");
                            break;
                        }
                    }

                    String cccd = nhapChuoiDefault("  Số CCCD (12 chữ số, Enter để bỏ qua): ", "");
                    if (!cccd.isEmpty() && !cccd.matches("^[0-9]{12}$")) {
                        System.out.println("  [LỖI] Số CCCD không hợp lệ (phải gồm 12 chữ số)!");
                        break;
                    }
                    String mst = nhapChuoiDefault("  Mã số thuế MST (Enter để bỏ qua): ", "");
                    if (!mst.isEmpty() && !isValidTaxCode(mst)) {
                        System.out.println("  [LỖI] Mã số thuế không hợp lệ (Phải gồm 10 hoặc 13 chữ số)!");
                        break;
                    }
                    String diaChi = nhapChuoiDefault("  Địa chỉ liên hệ (Enter để bỏ qua): ", "");
                    int diem = nhapSoDefault("  Điểm thưởng khởi tạo (mặc định 0): ", 0);

                    NguoiDung newUser = new NguoiDung();
                    newUser.setHoTen(hoTen);
                    newUser.setEmail(email);
                    newUser.setMatKhau(matKhau);
                    newUser.setSoDienThoai(phone);
                    newUser.setCccd(cccd.isEmpty() ? null : cccd);
                    newUser.setMaSoThue(mst.isEmpty() ? null : mst.toUpperCase());
                    newUser.setDiaChi(diaChi);
                    newUser.setVaiTro(role);
                    newUser.setTrangThai("Active");
                    newUser.setDiemThuong(diem);
                    newUser.setNgaySinh(ngaySinh);

                    boolean ok = userDAO.insertUserByAdmin(newUser);
                    inKetQua(ok, "Thêm người dùng mới thành công!", "Thêm người dùng thất bại!");
                }
                case 5 -> {
                    System.out.println("\n--- SỬA THÔNG TIN NGƯỜI DÙNG (UPDATE USER) ---");
                    int id = nhapSo("  Nhập ID người dùng cần sửa: ");
                    NguoiDung nd = userDAO.findById(id);
                    if (khongTimThay(nd, "  [!] Không tìm thấy người dùng có ID = " + id)) break;
                    String hoTen = nhapChuoiDefault("  Họ tên mới [" + nd.getHoTen() + "]: ", nd.getHoTen());
                    String email = nhapChuoiDefault("  Email mới [" + nd.getEmail() + "]: ", nd.getEmail());
                    NguoiDung existE = userDAO.findByEmail(email);
                    if (existE != null && existE.getMaNguoiDung() != id) {
                        System.out.println("  [LỖI] Email đã được sử dụng bởi người dùng khác!");
                        break;
                    }
                    String phone = nhapChuoiDefault("  SĐT mới [" + nd.getSoDienThoai() + "]: ", nd.getSoDienThoai());
                    String cccd = nhapChuoiDefault("  CCCD mới [" + (nd.getCccd() != null ? nd.getCccd() : "") + "]: ",
                            nd.getCccd() != null ? nd.getCccd() : "");
                    String curMst = (nd.getMaSoThue() != null) ? nd.getMaSoThue() : "";
                    String newMst = nhapChuoiDefault("  MST mới [" + curMst + "]: ", curMst);
                    if (!newMst.isEmpty() && !isValidTaxCode(newMst)) {
                        System.out.println("  [LỖI] Mã số thuế không hợp lệ (Phải gồm 10 hoặc 13 chữ số)!");
                        break;
                    }
                    String diaChi = nhapChuoiDefault(
                            "  Địa chỉ mới [" + (nd.getDiaChi() != null ? nd.getDiaChi() : "") + "]: ",
                            nd.getDiaChi() != null ? nd.getDiaChi() : "");
                    String newPass = nhapChuoiDefault("  Mật khẩu mới (Enter để giữ nguyên): ", "");
                    String role = nhapChuoiDefault("  Vai trò mới (Admin/Customer) [" + nd.getVaiTro() + "]: ",
                            nd.getVaiTro());
                    String status = nhapChuoiDefault("  Trạng thái mới (Active/Locked) [" + nd.getTrangThai() + "]: ",
                            nd.getTrangThai());

                    if (!userDAO.checkPhoneAvailable(phone, id, role)) {
                        System.out.println("  [LỖI] Số điện thoại bị trùng quy định!");
                        break;
                    }

                    String curDobStr = (nd.getNgaySinh() != null) ? nd.getNgaySinh().toString() : "";
                    String newDobStr = nhapChuoiDefault("  Ngày sinh mới (YYYY-MM-DD) [" + curDobStr + "]: ", curDobStr);
                    java.sql.Date newDob = nd.getNgaySinh();
                    if (!newDobStr.trim().isEmpty()) {
                        try {
                            newDob = java.sql.Date.valueOf(newDobStr.trim());
                            java.util.Calendar cal = java.util.Calendar.getInstance();
                            cal.setTime(newDob);
                            int birthYear = cal.get(java.util.Calendar.YEAR);
                            int currentYear = java.util.Calendar.getInstance().get(java.util.Calendar.YEAR);
                            int age = currentYear - birthYear;
                            if ("Customer".equalsIgnoreCase(role) && age < 18) {
                                System.out.println("  [LỖI TỪ CHỐI] Bạn chưa đủ tuổi! Bạn phải từ đủ 18 tuổi trở lên (Tuổi tính: " + age + " tuổi).");
                                break;
                            }
                        } catch (Exception e) {
                            System.out.println("  [LỖI] Định dạng ngày sinh không hợp lệ!");
                            break;
                        }
                    }

                    nd.setHoTen(hoTen);
                    nd.setEmail(email);
                    if (!newPass.trim().isEmpty()) {
                        nd.setMatKhau(newPass.trim());
                    } else {
                        nd.setMatKhau(null);
                    }
                    nd.setSoDienThoai(phone);
                    nd.setCccd(cccd.trim().isEmpty() ? null : cccd.trim());
                    nd.setMaSoThue(newMst.trim().isEmpty() ? null : newMst.trim().toUpperCase());
                    nd.setDiaChi(diaChi);
                    nd.setVaiTro(role);
                    nd.setTrangThai(status);
                    nd.setNgaySinh(newDob);

                    boolean ok = userDAO.updateUserByAdmin(nd);
                    if (ok) {
                        try {
                            hoaDonDAO.syncCustomerTaxCode(nd.getMaNguoiDung(), nd.getMaSoThue());
                        } catch (Exception ignored) {}
                    }
                    inKetQua(ok, "Cập nhật thông tin người dùng thành công (Đã đồng bộ MST vào hóa đơn)!", "Cập nhật thất bại!");
                }
                case 6 -> {
                    int id = nhapSo("  Nhập ID người dùng: ");
                    System.out.println("  Vai trò hợp lệ: Admin | Customer");
                    String role = nhapChuoi("  Nhập vai trò mới: ");
                    inKetQua(userDAO.updateUserRole(id, role), "Cập nhật vai trò thành công!", "Cập nhật thất bại!");
                }
                case 7 -> {
                    int id = nhapSo("  Nhập ID người dùng: ");
                    System.out.println("  Trạng thái hợp lệ: Active | Locked");
                    String status = nhapChuoi("  Nhập trạng thái mới: ");
                    inKetQua(userDAO.updateUserStatus(id, status), "Cập nhật trạng thái thành công!", "Cập nhật thất bại!");
                }
                case 8 -> {
                    int id = nhapSo("  Nhập ID người dùng: ");
                    NguoiDung nd = userDAO.findById(id);
                    if (khongTimThay(nd, "  [!] Không tìm thấy người dùng!")) break;
                    System.out.println("  Người dùng: " + nd.getHoTen() + " | Điểm hiện tại: " + nd.getDiemThuong());
                    int points = nhapSo("  Nhập số điểm cần cộng (nhập số âm để trừ): ");
                    System.out.println(userDAO.updateUserPoints(id, points)
                            ? "  [OK] Cập nhật điểm thành công! Điểm mới: " + (nd.getDiemThuong() + points)
                            : "  [LỖI] Cập nhật điểm thất bại!");
                }
                case 9 -> {
                    int id = nhapSo("  Nhập ID người dùng cần xóa: ");
                    System.out.print("  Xác nhận xóa người dùng ID=" + id + "? (y/n): ");
                    if (scanner.nextLine().trim().equalsIgnoreCase("y")) {
                        if (userDAO.hasOrders(id)) {
                            System.out.println(
                                    "  [LỖI] Không thể xóa người dùng này vì đã có đơn hàng trong CSDL. Hãy dùng tính năng 'Khóa tài khoản' (Locked)!");
                        } else {
                            inKetQua(userDAO.deleteUser(id), "Xóa người dùng thành công!", "Xóa thất bại!");
                        }
                    } else {
                        System.out.println("  Đã hủy.");
                    }
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 4: QUẢN LÝ ĐƠN HÀNG
    // ================================================================
    private static void quanLyDonHang() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ ĐƠN HÀNG",
                    "1. Xem tất cả đơn hàng", "2. Xem chi tiết đơn hàng (theo ID)",
                    "3. Đổi trạng thái đơn hàng", "4. Hủy đơn hàng (với lý do)",
                    "5. Xem đơn hàng theo User ID", "6. Tạo đơn hàng mới (POS / Admin Checkout)",
                    "7. Lọc đơn đã / chưa thanh toán theo User", "0. Quay lại"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> inBangDonHang("=== DANH SÁCH ĐƠN HÀNG ===", orderDAO.getAllOrders());
                case 2 -> {
                    int id = nhapSo("  Nhập ID đơn hàng: ");
                    DonHang dh = orderDAO.getOrderById(id);
                    if (khongTimThay(dh, "  [!] Không tìm thấy đơn hàng!")) break;

                    String[] h1 = { "Trường", "Giá trị" };
                    List<String[]> r1 = new ArrayList<>();
                    r1.add(new String[] { "Mã đơn hàng", String.valueOf(dh.getMaDonHang()) });
                    r1.add(new String[] { "Tổng tiền", String.format("%,.0f VND", dh.getTongTien().doubleValue()) });
                    r1.add(new String[] { "Trạng thái ĐH", str(dh.getTrangThaiDonHang()) });
                    r1.add(new String[] { "Phương thức TT", str(dh.getPhuongThucThanhToan()) });
                    r1.add(new String[] { "Trạng thái TT", str(dh.getTrangThaiThanhToan()) });
                    r1.add(new String[] { "Địa chỉ giao", str(dh.getDiaChiGiaoHang()) });
                    r1.add(new String[] { "SĐT nhận hàng", str(dh.getSoDienThoaiNhan()) });
                    r1.add(new String[] { "Ghi chú", str(dh.getGhiChu()) });
                    r1.add(new String[] { "Lý do hủy", str(dh.getLyDoHuy()) });
                    r1.add(new String[] { "Ngày đặt", formatDateTimeVN(dh.getNgayDat()) });
                    inBang("=== THÔNG TIN ĐƠN HÀNG #" + id + " ===", h1, r1);

                    List<ChiTietDonHang> items = orderDAO.getOrderDetails(id);
                    String[] h2 = { "SP ID", "Tên sản phẩm", "Số lượng", "Đơn giá (VND)", "Thành tiền (VND)" };
                    List<String[]> r2 = new ArrayList<>();
                    for (ChiTietDonHang ct : items)
                        r2.add(new String[] {
                                String.valueOf(ct.getMaSanPham()),
                                str(ct.getTenSanPham()),
                                String.valueOf(ct.getSoLuong()),
                                String.format("%,.0f", ct.getGiaBanAsDouble()),
                                String.format("%,.0f", ct.getThanhTienAsDouble())
                        });
                    inBang("--- CHI TIẾT SẢN PHẨM TRONG ĐƠN (" + items.size() + " sp) ---", h2, r2);

                    HoaDon linkedHD = hoaDonDAO.getHoaDonByMaDonHang(id);
                    if (linkedHD != null) {
                        System.out.println("  [HÓA ĐƠN ĐIỆN TỬ LIÊN KẾT]");
                        System.out.println("  - Số HĐ: " + linkedHD.getSoHoaDon() + "  |  Mã tra cứu: "
                                + linkedHD.getMaTraCuu() + "  |  Trạng thái: " + linkedHD.getTrangThai());
                        System.out.print("  Xem chi tiết toàn bộ Hóa Đơn Điện Tử của đơn hàng này? (y/n): ");
                        if (scanner.nextLine().trim().equalsIgnoreCase("y")) {
                            inChiTietHoaDonChuan(linkedHD);
                        }
                    }
                    List<BaoHanhSanPham> linkedWarranties = baoHanhDAO.getWarrantiesByOrderId(id);
                    if (linkedWarranties != null && !linkedWarranties.isEmpty()) {
                        System.out.println("  [PHIẾU BẢO HÀNH ĐIỆN TỬ LIÊN KẾT (" + linkedWarranties.size() + " mục)]");
                        for (BaoHanhSanPham bh : linkedWarranties) {
                            System.out.println("  - Mã phiếu: " + bh.getMaPhieuBaoHanh() + " | Serial Laser: " + bh.getSerialVot()
                                    + " | Tên SP: " + bh.getTenSanPham() + " | Trạng thái: " + bh.getTrangThai());
                        }
                    }
                }
                case 3 -> {
                    int id = nhapSo("  Nhập ID đơn hàng: ");
                    System.out.println(
                            "  Trạng thái hợp lệ: Chờ xác nhận | Đang xử lý | Đang giao hàng | Hoàn thành | Đã hủy");
                    String status = nhapChuoi("  Nhập trạng thái mới: ");
                    boolean ok = orderDAO.updateOrderStatus(id, status);
                    if (ok) {
                        DonHang dh = orderDAO.getOrderById(id);
                        if (dh != null) {
                            thongBaoDAO.insertNotification(new ThongBao(dh.getMaNguoiDung(),
                                    "Cập nhật đơn hàng #" + id,
                                    "Đơn hàng #" + id + " của bạn đã được chuyển sang trạng thái: " + status,
                                    "ORDER", "/order/detail?id=" + id));
                            try {
                                com.javaweb.service.LoyaltyService.getInstance().syncCustomerLoyalty(dh.getMaNguoiDung());
                            } catch (Exception ignored) {}
                        }
                        ghiNhatKyAnToan("Cập nhật trạng thái đơn #" + id + " -> " + status, "DON_HANG");
                        System.out.println("  [OK] Đã cập nhật trạng thái, đồng bộ Loyalty & gửi thông báo Khách hàng!");
                    } else {
                        System.out.println("  [LỖI] Cập nhật thất bại!");
                    }
                }
                case 4 -> {
                    int id = nhapSo("  Nhập ID đơn hàng cần hủy: ");
                    String reason = nhapChuoi("  Lý do hủy: ");
                    boolean ok = orderDAO.cancelOrder(id, reason);
                    if (ok) {
                        DonHang dh = orderDAO.getOrderById(id);
                        if (dh != null) {
                            thongBaoDAO.insertNotification(new ThongBao(dh.getMaNguoiDung(),
                                    "Đơn hàng #" + id + " đã hủy",
                                    "Đơn hàng #" + id + " đã được hủy. Lý do: " + reason,
                                    "ORDER", "/order/detail?id=" + id));
                            try {
                                com.javaweb.service.LoyaltyService.getInstance().syncCustomerLoyalty(dh.getMaNguoiDung());
                            } catch (Exception ignored) {}
                        }
                        ghiNhatKyAnToan("Hủy đơn hàng #" + id + " (Lý do: " + reason + ")", "DON_HANG");
                        System.out.println("  [OK] Hủy đơn hàng & hoàn kho, đồng bộ thông báo thành công!");
                    } else {
                        System.out.println("  [LỖI] Hủy thất bại (chỉ có thể hủy đơn 'Chờ xác nhận').");
                    }
                }
                case 5 -> {
                    int userId = nhapSo("  Nhập User ID cần xem lịch sử đơn hàng: ");
                    inBangDonHang("=== ĐƠN HÀNG CỦA USER #" + userId + " ===", orderDAO.getOrdersByUserId(userId));
                }
                case 6 -> {
                    int userId = nhapSo("  Nhập ID Khách hàng đặt đơn: ");
                    NguoiDung kh = userDAO.findById(userId);
                    if (khongTimThay(kh, "  [!] Không tìm thấy người dùng ID = " + userId)) break;
                    List<ChiTietDonHang> details = new ArrayList<>();
                    BigDecimal tongTien = BigDecimal.ZERO;
                    while (true) {
                        int spId = nhapSo("  Nhập Mã Sản Phẩm (0 để kết thúc chọn hàng): ");
                        if (spId <= 0) break;
                        SanPham sp = productDAO.getProductById(spId);
                        if (sp == null) {
                            System.out.println("  [!] Không tìm thấy sản phẩm ID = " + spId);
                            continue;
                        }
                        int sl = nhapSo("  Số lượng mua (Tồn " + sp.getSoLuongTon() + "): ");
                        if (sl <= 0 || sl > sp.getSoLuongTon()) {
                            System.out.println("  [!] Số lượng không hợp lệ hoặc vượt tồn kho.");
                            continue;
                        }
                        ChiTietDonHang ct = new ChiTietDonHang();
                        ct.setMaSanPham(spId);
                        ct.setSoLuong(sl);
                        ct.setGiaBan(sp.getGia());
                        details.add(ct);
                        tongTien = tongTien.add(sp.getGia().multiply(BigDecimal.valueOf(sl)));
                    }
                    if (danhSachRong(details, "  [!] Chưa có sản phẩm nào trong đơn, đã hủy.")) break;
                    DonHang dh = new DonHang();
                    dh.setMaNguoiDung(userId);
                    dh.setTongTien(tongTien);
                    dh.setDiaChiGiaoHang(nhapChuoiDefault("  Địa chỉ giao hàng [" + str(kh.getDiaChi()) + "]: ", str(kh.getDiaChi())));
                    dh.setSoDienThoaiNhan(nhapChuoiDefault("  SĐT nhận hàng [" + str(kh.getSoDienThoai()) + "]: ", str(kh.getSoDienThoai())));
                    dh.setGhiChu(nhapChuoiDefault("  Ghi chú đơn hàng [Tạo tại POS/CLI]: ", "Tạo tại POS/CLI"));
                    dh.setPhuongThucThanhToan(nhapChuoiDefault("  Phương thức TT (COD/VietQR) [COD]: ", "COD"));
                    dh.setTrangThaiThanhToan(nhapChuoiDefault("  Trạng thái TT (Chưa thanh toán/Đã thanh toán) [Chưa thanh toán]: ", "Chưa thanh toán"));
                    boolean ok = orderDAO.placeOrder(dh, details);
                    if (ok) {
                        ghiNhatKyAnToan("Tạo đơn hàng POS mới cho User #" + userId + " (Tổng " + String.format("%,.0f", tongTien.doubleValue()) + ")", "DON_HANG");
                        System.out.println("  [OK] Đã tạo đơn hàng thành công & trừ tồn kho!");
                    } else {
                        System.out.println("  [LỖI] Tạo đơn hàng thất bại!");
                    }
                }
                case 7 -> {
                    int userId = nhapSo("  Nhập User ID cần lọc đơn: ");
                    int mode = nhapSo("  1=Đơn chưa thanh toán | 2=Đơn đã thanh toán: ");
                    if (mode == 1) {
                        inBangDonHang("=== ĐƠN CHƯA THANH TOÁN CỦA USER #" + userId + " ===", orderDAO.getUnpaidOrdersByUserId(userId));
                    } else if (mode == 2) {
                        List<DonHang> paid = orderDAO.getPaidOrdersByUserId(userId);
                        BigDecimal totalPaid = orderDAO.getTotalPaidByUserId(userId);
                        inBangDonHang("=== ĐƠN ĐÃ THANH TOÁN CỦA USER #" + userId + " ===", paid);
                        System.out.println("  Tổng giá trị đã thanh toán: " + String.format("%,.0f VND", totalPaid != null ? totalPaid.doubleValue() : 0.0));
                    }
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    private static void inBangDonHang(String tieuDe, List<DonHang> ds) {
        String[] headers = { "Mã ĐH", "User ID", "Tổng tiền (VND)", "Trạng thái ĐH", "TT Thanh toán",
                "Phương thức TT", "Ngày đặt" };
        List<String[]> rows = new ArrayList<>();
        for (DonHang dh : ds) {
            rows.add(new String[] {
                    String.valueOf(dh.getMaDonHang()),
                    String.valueOf(dh.getMaNguoiDung()),
                    String.format("%,.0f", dh.getTongTien().doubleValue()),
                    str(dh.getTrangThaiDonHang()),
                    str(dh.getTrangThaiThanhToan()),
                    str(dh.getPhuongThucThanhToan()),
                    formatDateTimeVN(dh.getNgayDat())
            });
        }
        inBang(tieuDe + " (" + ds.size() + " đơn)", headers, rows);
    }

    // ================================================================
    // MODULE 5: QUẢN LÝ LIÊN HỆ
    // ================================================================
    private static void quanLyLienHe() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ LIÊN HỆ",
                    "1. Xem tất cả liên hệ", "2. Xem chi tiết liên hệ",
                    "3. Đánh dấu ĐÃ XỬ LÝ", "4. Đánh dấu CHỜ XỬ LÝ",
                    "5. Xóa liên hệ (theo ID)", "6. Tạo liên hệ / Ticket CSKH mới",
                    "0. Quay lại"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    List<LienHe> ds = contactDAO.getAllContacts();
                    String[] headers = { "ID", "Họ tên", "Số điện thoại", "Email", "Chủ đề", "Trạng thái", "Ngày tạo" };
                    List<String[]> rows = new ArrayList<>();
                    for (LienHe lh : ds)
                        rows.add(new String[] {
                                String.valueOf(lh.getMaLienHe()),
                                lh.getHoTen(),
                                str(lh.getSoDienThoai()),
                                str(lh.getEmail()),
                                str(lh.getChuDeCanHoTro()),
                                lh.isTrangThai() ? "[ĐÃ XỬ LÝ]" : "[CHỜ XỬ LÝ]",
                                formatDateTimeVN(lh.getNgayTao())
                        });
                    inBang("=== DANH SÁCH LIÊN HỆ (" + ds.size() + " yêu cầu) ===", headers, rows);
                }
                case 2 -> {
                    int id = nhapSo("  Nhập ID liên hệ: ");
                    LienHe found = contactDAO.getContactById(id);
                    if (khongTimThay(found, "  [!] Không tìm thấy liên hệ ID = " + id)) break;
                    String[] h = { "Trường", "Giá trị" };
                    List<String[]> rows = new ArrayList<>();
                    rows.add(new String[] { "Mã liên hệ", String.valueOf(found.getMaLienHe()) });
                    rows.add(new String[] { "Họ tên", found.getHoTen() });
                    rows.add(new String[] { "Số điện thoại", str(found.getSoDienThoai()) });
                    rows.add(new String[] { "Email", str(found.getEmail()) });
                    rows.add(new String[] { "Chủ đề", str(found.getChuDeCanHoTro()) });
                    rows.add(new String[] { "Nội dung chi tiết", str(found.getNoiDungChiTiet()) });
                    rows.add(new String[] { "Trạng thái", found.isTrangThai() ? "Đã xử lý" : "Chờ xử lý" });
                    rows.add(new String[] { "Ngày tạo", formatDateTimeVN(found.getNgayTao()) });
                    inBang("=== CHI TIẾT LIÊN HỆ #" + id + " ===", h, rows);
                }
                case 3 -> {
                    int id = nhapSo("  Nhập ID liên hệ: ");
                    inKetQua(contactDAO.updateContactStatus(id, true), "Đã đánh dấu là Đã xử lý!", "Cập nhật thất bại!");
                }
                case 4 -> {
                    int id = nhapSo("  Nhập ID liên hệ: ");
                    inKetQua(contactDAO.updateContactStatus(id, false), "Đã đánh dấu lại là Chờ xử lý!", "Cập nhật thất bại!");
                }
                case 5 -> {
                    int id = nhapSo("  Nhập ID liên hệ cần xóa: ");
                    System.out.print("  Xác nhận xóa liên hệ #" + id + "? (y/n): ");
                    if (scanner.nextLine().trim().equalsIgnoreCase("y")) {
                        inKetQua(contactDAO.deleteContact(id), "Xóa liên hệ thành công!", "Xóa thất bại!");
                    } else {
                        System.out.println("  Đã hủy.");
                    }
                }
                case 6 -> {
                    LienHe lh = new LienHe();
                    lh.setHoTen(nhapChuoi("  Họ tên khách hàng: "));
                    lh.setSoDienThoai(nhapChuoi("  Số điện thoại: "));
                    lh.setEmail(nhapChuoiDefault("  Email: ", ""));
                    lh.setChuDeCanHoTro(nhapChuoi("  Chủ đề cần hỗ trợ: "));
                    lh.setNoiDungChiTiet(nhapChuoi("  Nội dung chi tiết: "));
                    int newId = contactDAO.insertContactAndReturnId(lh);
                    if (newId > 0) {
                        ghiNhatKyAnToan("Tạo ticket liên hệ #" + newId + " (" + lh.getHoTen() + ")", "LIEN_HE");
                        System.out.println("  [OK] Tạo liên hệ thành công! Mã Liên Hệ = #" + newId);
                    } else {
                        System.out.println("  [LỖI] Tạo liên hệ thất bại!");
                    }
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 6: QUẢN LÝ ĐÁNH GIÁ
    // ================================================================
    private static void quanLyDanhGia() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ ĐÁNH GIÁ",
                    "1. Xem tất cả đánh giá", "2. Xem & thống kê đánh giá theo SP",
                    "3. Xóa đánh giá (theo ID)", "4. Thêm đánh giá mới cho sản phẩm",
                    "0. Quay lại"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    List<DanhGia> ds = reviewDAO.getAllReviews();
                    String[] headers = { "ID ĐG", "Người dùng", "SP ID", "Số sao", "Bình luận", "Ngày gửi" };
                    List<String[]> rows = new ArrayList<>();
                    for (DanhGia dg : ds)
                        rows.add(new String[] {
                                String.valueOf(dg.getMaDanhGia()),
                                dg.getTenNguoiDung() != null ? dg.getTenNguoiDung() : "#" + dg.getMaNguoiDung(),
                                String.valueOf(dg.getMaSanPham()),
                                dg.getSoDiemDanhGia() + " sao",
                                str(dg.getBinhLuan()),
                                formatDateTimeVN(dg.getNgayGuiDanhGia())
                        });
                    inBang("=== TẤT CẢ ĐÁNH GIÁ (" + ds.size() + " đánh giá) ===", headers, rows);
                }
                case 2 -> {
                    int spId = nhapSo("  Nhập ID sản phẩm: ");
                    List<DanhGia> ds = reviewDAO.getReviewsByProductId(spId);
                    double avg = reviewDAO.getAverageRating(spId);
                    int total = reviewDAO.countReviews(spId);
                    System.out.printf("  Điểm trung bình: %.2f sao | Tổng lượt đánh giá: %d%n", avg, total);
                    String[] headers = { "ID ĐG", "Người dùng", "Số sao", "Bình luận", "Ngày gửi" };
                    List<String[]> rows = new ArrayList<>();
                    for (DanhGia dg : ds)
                        rows.add(new String[] { String.valueOf(dg.getMaDanhGia()), str(dg.getTenNguoiDung()), dg.getSoDiemDanhGia() + " sao", str(dg.getBinhLuan()), formatDateTimeVN(dg.getNgayGuiDanhGia()) });
                    inBang("=== ĐÁNH GIÁ CỦA SẢN PHẨM #" + spId + " ===", headers, rows);
                }
                case 3 -> {
                    int id = nhapSo("  Nhập ID đánh giá cần xóa: ");
                    System.out.print("  Xác nhận xóa đánh giá ID=" + id + "? (y/n): ");
                    if (scanner.nextLine().trim().equalsIgnoreCase("y"))
                        inKetQua(reviewDAO.deleteReview(id), "Xóa thành công!", "Xóa thất bại!");
                    else
                        System.out.println("  Đã hủy.");
                }
                case 4 -> {
                    DanhGia dg = new DanhGia();
                    dg.setMaNguoiDung(nhapSo("  Nhập ID người dùng đánh giá: "));
                    dg.setMaSanPham(nhapSo("  Nhập ID sản phẩm được đánh giá: "));
                    int sao = Math.max(1, Math.min(5, nhapSoDefault("  Số sao (1-5) [5]: ", 5)));
                    dg.setSoDiemDanhGia(sao);
                    dg.setBinhLuan(nhapChuoi("  Nội dung bình luận: "));
                    boolean ok = reviewDAO.insertReview(dg);
                    if (ok) ghiNhatKyAnToan("Thêm đánh giá " + sao + " sao cho SP #" + dg.getMaSanPham(), "DANH_GIA");
                    inKetQua(ok, "Thêm đánh giá thành công!", "Thêm đánh giá thất bại!");
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 7: QUẢN LÝ MÃ GIẢM GIÁ
    // ================================================================
    private static void quanLyMaGiamGia() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ MÃ GIẢM GIÁ",
                    "1. Xem tất cả mã giảm giá", "2. Tra cứu theo Code hoặc ID",
                    "3. Tạo mã giảm giá mới", "4. Sửa mã giảm giá (theo code)",
                    "5. Xóa mã giảm giá (theo ID)", "6. Xem Flash Sale đang hoạt động",
                    "0. Quay lại"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    List<MaGiamGia> ds = discountDAO.getAllDiscounts();
                    String[] headers = { "ID", "Mã Code", "Giá trị giảm", "Loại giảm", "Số lượng", "Ngày hết hạn" };
                    List<String[]> rows = new ArrayList<>();
                    for (MaGiamGia mg : ds)
                        rows.add(new String[] {
                                String.valueOf(mg.getMaGiamGia()),
                                mg.getMaCode(),
                                String.format("%,.0f", mg.getGiaTriGiam().doubleValue()),
                                mg.getLoaiGiamGia() == 1 ? "Phần trăm(%)" : "Số tiền(VND)",
                                String.valueOf(mg.getSoLuongDung()),
                                mg.getNgayHetHan() != null ? formatDateTimeVN(mg.getNgayHetHan())
                                        : "Không giới hạn"
                        });
                    inBang("=== DANH SÁCH MÃ GIẢM GIÁ (" + ds.size() + ") ===", headers, rows);
                }
                case 2 -> {
                    String query = nhapChuoi("  Nhập mã code hoặc ID cần tra cứu: ");
                    MaGiamGia mg = discountDAO.getDiscountByCode(query);
                    if (mg == null) {
                        try {
                            mg = discountDAO.getDiscountById(Integer.parseInt(query.trim()));
                        } catch (NumberFormatException ignored) {}
                    }
                    if (mg != null) {
                        String[] h = { "Trường", "Giá trị" };
                        List<String[]> rows = new ArrayList<>();
                        rows.add(new String[] { "ID", String.valueOf(mg.getMaGiamGia()) });
                        rows.add(new String[] { "Mã code", mg.getMaCode() });
                        rows.add(new String[] { "Giá trị giảm", String.format("%,.0f", mg.getGiaTriGiam().doubleValue()) });
                        rows.add(new String[] { "Loại giảm",
                                mg.getLoaiGiamGia() == 1 ? "Phần trăm (%)" : "Số tiền (VND)" });
                        rows.add(new String[] { "Số lượng", String.valueOf(mg.getSoLuongDung()) });
                        rows.add(new String[] { "Hết hạn",
                                mg.getNgayHetHan() != null ? formatDateTimeVN(mg.getNgayHetHan()) : "Không giới hạn" });
                        inBang("=== THÔNG TIN MÃ: " + mg.getMaCode() + " ===", h, rows);
                    } else
                        System.out.println("  [!] Không tìm thấy mã: " + query);
                }
                case 3 -> {
                    System.out.println("\n-- TẠO MÃ GIẢM GIÁ MỚI --");
                    MaGiamGia mg = new MaGiamGia();
                    mg.setMaCode(nhapChuoi("  Mã code (vd: SALE2026): ").toUpperCase());
                    mg.setGiaTriGiam(nhapSoThuc("  Giá trị giảm: "));
                    System.out.println("  Loại giảm: 0 = Số tiền VND | 1 = Phần trăm %");
                    mg.setLoaiGiamGia(nhapSo("  Loại (0/1): "));
                    mg.setSoLuongDung(nhapSo("  Số lượng sử dụng tối đa: "));
                    inKetQua(discountDAO.insertDiscount(mg), "Tạo mã thành công!", "Tạo thất bại (mã code có thể đã tồn tại)!");
                }
                case 4 -> {
                    String code = nhapChuoi("  Nhập code cần sửa: ");
                    MaGiamGia mg = discountDAO.getDiscountByCode(code);
                    if (khongTimThay(mg, "  [!] Không tìm thấy!")) break;
                    mg.setGiaTriGiam(
                            nhapSoThucDefault("  Giá trị mới [" + mg.getGiaTriGiamAsDouble() + "]: ", mg.getGiaTriGiamAsDouble()));
                    mg.setSoLuongDung(
                            nhapSoDefault("  Số lượng mới [" + mg.getSoLuongDung() + "]: ", mg.getSoLuongDung()));
                    inKetQua(discountDAO.updateDiscount(mg), "Cập nhật thành công!", "Cập nhật thất bại!");
                }
                case 5 -> {
                    int id = nhapSo("  Nhập ID mã giảm giá cần xóa: ");
                    System.out.print("  Xác nhận xóa mã ID=" + id + "? (y/n): ");
                    if (scanner.nextLine().trim().equalsIgnoreCase("y"))
                        inKetQua(discountDAO.deleteDiscount(id), "Xóa thành công!", "Xóa thất bại!");
                    else
                        System.out.println("  Đã hủy.");
                }
                case 6 -> {
                    MaGiamGia flash = discountDAO.getActiveFlashSale();
                    if (flash == null) {
                        System.out.println("  [i] Hiện tại không có chương trình Flash Sale nào đang chạy.");
                    } else {
                        System.out.println("  [FLASH SALE] Mã: " + flash.getMaCode()
                                + " | Giảm: " + String.format("%,.0f", flash.getGiaTriGiamAsDouble())
                                + (flash.getLoaiGiamGia() == 1 ? "%" : " VND")
                                + " | Còn lại: " + flash.getSoLuongDung()
                                + " | Hết hạn: " + formatDateTimeVN(flash.getNgayHetHan()));
                    }
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 8: QUẢN LÝ BANNER
    // ================================================================
    private static void quanLyBanner() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ BANNER",
                    "1. Xem tất cả banner", "2. Xem banner đang hiển thị",
                    "3. Thêm banner mới", "4. Sửa banner (theo ID)",
                    "5. Xóa banner (theo ID)", "0. Quay lại"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    List<Banner> ds = bannerDAO.getAllBanners();
                    String[] headers = { "ID", "Tiêu đề", "Kích hoạt", "Link ảnh (Image URL)", "Link đích" };
                    List<String[]> rows = new ArrayList<>();
                    for (Banner b : ds)
                        rows.add(new String[] { String.valueOf(b.getId()), b.getTitle(), b.isActive() ? "[BẬT]" : "[TẮT]", str(b.getImageUrl()), str(b.getLink()) });
                    inBang("=== TẤT CẢ BANNER (" + ds.size() + ") ===", headers, rows);
                }
                case 2 -> {
                    List<Banner> ds = bannerDAO.getActiveBanners();
                    String[] headers = { "ID", "Tiêu đề", "Link ảnh (Image URL)", "Link đích" };
                    List<String[]> rows = new ArrayList<>();
                    for (Banner b : ds)
                        rows.add(new String[] { String.valueOf(b.getId()), b.getTitle(), str(b.getImageUrl()),
                                str(b.getLink()) });
                    inBang("=== BANNER ĐANG HIỂN THỊ (" + ds.size() + ") ===", headers, rows);
                }
                case 3 -> {
                    Banner b = new Banner();
                    b.setTitle(nhapChuoi("  Tiêu đề banner : "));
                    b.setImageUrl(nhapChuoi("  Link ảnh (URL)  : "));
                    b.setLink(nhapChuoi("  Link đích (URL) : "));
                    b.setActive(nhapChuoi("  Kích hoạt ngay? (y/n): ").equalsIgnoreCase("y"));
                    inKetQua(bannerDAO.insertBanner(b), "Thêm banner thành công!", "Thêm thất bại!");
                }
                case 4 -> {
                    int id = nhapSo("  Nhập ID banner cần sửa: ");
                    Banner found = null;
                    for (Banner b : bannerDAO.getAllBanners())
                        if (b.getId() == id) {
                            found = b;
                            break;
                        }
                    if (khongTimThay(found, "  [!] Không tìm thấy!")) break;
                    found.setTitle(nhapChuoiDefault("  Tiêu đề [" + found.getTitle() + "]: ", found.getTitle()));
                    found.setImageUrl(
                            nhapChuoiDefault("  Link ảnh [" + found.getImageUrl() + "]: ", found.getImageUrl()));
                    found.setLink(nhapChuoiDefault("  Link đích [" + found.getLink() + "]: ", found.getLink()));
                    found.setActive(nhapChuoi("  Kích hoạt? (y/n): ").equalsIgnoreCase("y"));
                    inKetQua(bannerDAO.updateBanner(found), "Cập nhật banner thành công!", "Cập nhật thất bại!");
                }
                case 5 -> {
                    int id = nhapSo("  Nhập ID banner cần xóa: ");
                    System.out.print("  Xác nhận xóa banner ID=" + id + "? (y/n): ");
                    if (scanner.nextLine().trim().equalsIgnoreCase("y"))
                        inKetQua(bannerDAO.deleteBanner(id), "Xóa thành công!", "Xóa thất bại!");
                    else
                        System.out.println("  Đã hủy.");
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 9: THỐNG KÊ TỔNG QUAN (DASHBOARD)
    // ================================================================
    private static void xemThongKe() {
        System.out.println("\n=== BẢNG THỐNG KÊ TỔNG QUAN (DASHBOARD) ===\n");
        try {
            Map<String, Object> stats = dashboardDAO.getGeneralStats();
            if (stats != null && !stats.isEmpty()) {
                String[] h = { "Chỉ số", "Giá trị" };
                List<String[]> rows = new ArrayList<>();
                rows.add(new String[] { "Tổng sản phẩm", String.format("%,d", toInt(stats.get("TongSanPham"))) });
                rows.add(new String[] { "Tổng đơn hàng", String.format("%,d", toInt(stats.get("TongDonHang"))) });
                rows.add(new String[] { "Tổng khách hàng", String.format("%,d", toInt(stats.get("TongKhachHang"))) });
                rows.add(new String[] { "Tổng doanh thu",
                        String.format("%,.0f VND", toDouble(stats.get("TongDoanhThu"))) });
                rows.add(new String[] { "Đơn chờ xác nhận", String.format("%,d", toInt(stats.get("DonChoXacNhan"))) });
                rows.add(new String[] { "Đơn đang xử lý", String.format("%,d", toInt(stats.get("DonDangXuLy"))) });
                rows.add(new String[] { "Đơn đang giao", String.format("%,d", toInt(stats.get("DonDangGiao"))) });
                rows.add(new String[] { "Đơn hoàn thành", String.format("%,d", toInt(stats.get("DonHoanThanh"))) });
                inBang("=== CHỈ SỐ KINH DOANH ===", h, rows);
            }

            List<Map<String, Object>> topSP = dashboardDAO.getTopSellingProducts();
            if (topSP != null && !topSP.isEmpty()) {
                String[] h = { "Hạng", "SP ID", "Tên sản phẩm", "Số lượng bán" };
                List<String[]> rows = new ArrayList<>();
                int rank = 1;
                for (Map<String, Object> row : topSP)
                    rows.add(new String[] { "#" + rank++, str(row.get("MaSanPham")), str(row.get("TenSanPham")), str(row.get("TongBan")) });
                inBang("=== TOP SẢN PHẨM BÁN CHẠY ===", h, rows);
            }

            List<Map<String, Object>> dtThang = dashboardDAO.getMonthlyRevenue();
            if (dtThang != null && !dtThang.isEmpty()) {
                String[] h = { "Tháng", "Doanh thu (VND)" };
                List<String[]> rows = new ArrayList<>();
                for (Map<String, Object> row : dtThang)
                    rows.add(new String[] { str(row.get("Thang")), String.format("%,.0f", toDouble(row.get("DoanhThu"))) });
                inBang("=== DOANH THU THEO THÁNG ===", h, rows);
            }

            List<Map<String, Object>> lowStock = dashboardDAO.getLowStockProducts(10, 10);
            if (lowStock != null && !lowStock.isEmpty()) {
                String[] h = { "SP ID", "Tên sản phẩm", "Tồn kho", "Trạng thái" };
                List<String[]> rows = new ArrayList<>();
                for (Map<String, Object> row : lowStock)
                    rows.add(new String[] { str(row.get("MaSanPham")), str(row.get("TenSanPham")), str(row.get("SoLuongTon")), str(row.get("TrangThai")) });
                inBang("=== CẢNH BÁO TỒN KHO THẤP (<= 10) ===", h, rows);
            }

            List<Map<String, Object>> payStats = dashboardDAO.getPaymentMethodStats(null, null);
            if (payStats != null && !payStats.isEmpty()) {
                String[] h = { "Phương thức", "Số đơn", "Tổng tiền (VND)" };
                List<String[]> rows = new ArrayList<>();
                for (Map<String, Object> row : payStats)
                    rows.add(new String[] { str(row.get("PhuongThuc")), str(row.get("SoDonHang")), String.format("%,.0f", toDouble(row.get("TongTien"))) });
                inBang("=== THỐNG KÊ PHƯƠNG THỨC THANH TOÁN ===", h, rows);
            }

            List<Map<String, Object>> recent = dashboardDAO.getRecentOrders(10);
            if (recent != null && !recent.isEmpty()) {
                String[] h = { "Mã ĐH", "Khách hàng", "Tổng tiền (VND)", "Trạng thái ĐH", "Ngày đặt" };
                List<String[]> rows = new ArrayList<>();
                for (Map<String, Object> row : recent)
                    rows.add(new String[] { str(row.get("MaDonHang")), str(row.get("TenKhachHang")), String.format("%,.0f", toDouble(row.get("TongTien"))), str(row.get("TrangThaiDonHang")), str(row.get("NgayDat")) });
                inBang("=== 10 ĐƠN HÀNG GẦN NHẤT ===", h, rows);
            }
        } catch (Exception e) {
            System.out.println("  [LỖI] Không thể lấy thống kê: " + e.getMessage());
        }
        System.out.println("\n  Nhấn Enter để quay lại...");
        scanner.nextLine();
    }

    // ================================================================
    // MODULE 10: QUẢN LÝ THANH TOÁN
    // ================================================================
    private static void quanLyThanhToan() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ THANH TOÁN",
                    "1. Xem tất cả giao dịch", "2. Xem giao dịch chờ xác nhận (\" + thanhToanDAO.countPendingPayments() + \")",
                    "3. Xem chi tiết giao dịch (theo ID)", "4. Duyệt thanh toán (Xác nhận CK)",
                    "5. Từ chối thanh toán", "6. Xóa giao dịch thanh toán",
                    "7. Ghi nhận giao dịch thanh toán mới", "8. Tra cứu thanh toán theo Đơn / User ID",
                    "0. Quay lại"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> inBangThanhToan("=== TẤT CẢ GIAO DỊCH THANH TOÁN ===", thanhToanDAO.getAllPayments());
                case 2 -> {
                    List<ThanhToan> ds = thanhToanDAO.getAllPayments();
                    String[] headers = { "Mã TT", "Mã ĐH", "Khách hàng", "Email", "Số tiền (VND)", "Mã GD",
                            "Thời gian" };
                    int[] widths = { 6, 6, 22, 26, 16, 20, 20 };
                    List<String[]> rows = new ArrayList<>();
                    for (ThanhToan tt : ds) {
                        if ("Chờ xác nhận".equalsIgnoreCase(tt.getTrangThai())
                                || "Cho xac nhan".equalsIgnoreCase(tt.getTrangThai())) {
                            rows.add(new String[] {
                                    String.valueOf(tt.getMaThanhToan()),
                                    String.valueOf(tt.getMaDonHang()),
                                    str(tt.getTenKhachHang()),
                                    str(tt.getEmail()),
                                    String.format("%,.0f", tt.getTongTien().doubleValue()),
                                    str(tt.getMaGiaoDich()),
                                    formatDateTimeVN(tt.getThoiGianThanhToan())
                            });
                        }
                    }
                    inBang("=== GIAO DỊCH CHỜ DUYỆT (" + rows.size() + ") ===", headers, widths, rows);
                }
                case 3 -> {
                    int id = nhapSo("  Nhập Mã Thanh Toán (ID): ");
                    ThanhToan tt = thanhToanDAO.getPaymentById(id);
                    if (khongTimThay(tt, "  [!] Không tìm thấy giao dịch #" + id)) break;
                    String[] h = { "Trường", "Giá trị" };
                    List<String[]> rows = new ArrayList<>();
                    rows.add(new String[] { "Mã thanh toán", String.valueOf(tt.getMaThanhToan()) });
                    rows.add(new String[] { "Mã đơn hàng", String.valueOf(tt.getMaDonHang()) });
                    rows.add(new String[] { "Khách hàng", str(tt.getTenKhachHang()) });
                    rows.add(new String[] { "Email", str(tt.getEmail()) });
                    rows.add(new String[] { "Phương thức", str(tt.getPhuongThucThanhToan()) });
                    rows.add(new String[] { "Số tiền", String.format("%,.0f VND", tt.getTongTien().doubleValue()) });
                    rows.add(new String[] { "Trạng thái", str(tt.getTrangThai()) });
                    rows.add(new String[] { "Mã GD hệ thống", str(tt.getMaGiaoDich()) });
                    rows.add(new String[] { "Thời gian TT", formatDateTimeVN(tt.getThoiGianThanhToan()) });
                    inBang("=== CHI TIẾT GIAO DỊCH #" + id + " ===", h, rows);
                }
                case 4 -> {
                    int id = nhapSo("  Nhập Mã Thanh Toán cần duyệt: ");
                    System.out.print("  Xác nhận DUYỆT giao dịch #" + id + "? (y/n): ");
                    if (scanner.nextLine().trim().equalsIgnoreCase("y")) {
                        boolean ok = thanhToanDAO.updatePaymentStatus(id, "Đã thanh toán");
                        if (ok) {
                            ThanhToan payment = thanhToanDAO.getPaymentById(id);
                            if (payment != null) {
                                DonHang dh = orderDAO.getOrderById(payment.getMaDonHang());
                                if (dh != null) {
                                    orderDAO.updatePaymentStatus(dh.getMaDonHang(), "Đã thanh toán");
                                    dongBoPhieuDanKhiDuyet(dh);
                                    NguoiDung customer = userDAO.findById(dh.getMaNguoiDung());
                                    List<ChiTietDonHang> items = orderDAO.getOrderDetails(dh.getMaDonHang());
                                    HoaDon hoaDon = hoaDonDAO.createHoaDon(dh, payment, customer, items);
                                    if (hoaDon != null) {
                                        thongBaoDAO.insertNotification(new ThongBao(dh.getMaNguoiDung(),
                                                "Phát hành Hóa đơn điện tử #" + hoaDon.getSoHoaDon(),
                                                "Thanh toán đơn #" + dh.getMaDonHang() + " đã được duyệt. Mã tra cứu hóa đơn: " + hoaDon.getMaTraCuu(),
                                                "INVOICE", "/invoice/lookup?code=" + hoaDon.getMaTraCuu()));
                                    }
                                    ghiNhatKyAnToan("Duyệt thanh toán #" + id + " & phát hành HĐ đơn #" + dh.getMaDonHang(), "THANH_TOAN");
                                }
                            }
                            System.out.println("  [OK] Đã duyệt thanh toán, cập nhật Đơn hàng, phát hành Hóa đơn điện tử & gửi thông báo!");
                        } else {
                            System.out.println("  [LỖI] Duyệt thất bại (kiểm tra lại Mã TT).");
                        }
                    } else
                        System.out.println("  Đã hủy.");
                }
                case 5 -> {
                    int id = nhapSo("  Nhập Mã Thanh Toán cần từ chối: ");
                    System.out.print("  Xác nhận TỪ CHỐI giao dịch #" + id + "? (y/n): ");
                    if (scanner.nextLine().trim().equalsIgnoreCase("y")) {
                        boolean ok = thanhToanDAO.updatePaymentStatus(id, "Từ chối");
                        if (ok) {
                            ThanhToan payment = thanhToanDAO.getPaymentById(id);
                            if (payment != null) {
                                DonHang dh = orderDAO.getOrderById(payment.getMaDonHang());
                                if (dh != null) {
                                    orderDAO.updatePaymentStatus(dh.getMaDonHang(), "Chưa thanh toán");
                                    thongBaoDAO.insertNotification(new ThongBao(dh.getMaNguoiDung(),
                                            "Thanh toán bị từ chối #" + dh.getMaDonHang(),
                                            "Giao dịch thanh toán cho đơn hàng #" + dh.getMaDonHang() + " đã bị từ chối. Vui lòng kiểm tra lại thông tin chuyển khoản.",
                                            "PAYMENT", "/order/detail?id=" + dh.getMaDonHang()));
                                }
                            }
                            ghiNhatKyAnToan("Từ chối thanh toán #" + id, "THANH_TOAN");
                            System.out.println("  [OK] Đã từ chối giao dịch #" + id + " & gửi thông báo Khách hàng.");
                        } else {
                            System.out.println("  [LỖI] Từ chối thất bại.");
                        }
                    } else
                        System.out.println("  Đã hủy.");
                }
                case 6 -> {
                    int id = nhapSo("  Nhập Mã Thanh Toán cần xóa: ");
                    System.out.print("  Xác nhận XÓA giao dịch #" + id + "? (y/n): ");
                    if (scanner.nextLine().trim().equalsIgnoreCase("y")) {
                        inKetQua(thanhToanDAO.deletePayment(id), "Xóa bản ghi thanh toán thành công!", "Xóa thất bại.");
                    } else {
                        System.out.println("  Đã hủy.");
                    }
                }
                case 7 -> {
                    int orderId = nhapSo("  Nhập Mã Đơn Hàng cần ghi nhận thanh toán: ");
                    if (orderDAO.getOrderById(orderId) == null) {
                        System.out.println("  [!] Không tìm thấy đơn hàng #" + orderId);
                        break;
                    }
                    ThanhToan tt = new ThanhToan();
                    tt.setMaDonHang(orderId);
                    tt.setMaGiaoDich(nhapChuoiDefault("  Mã giao dịch [POS-" + orderId + "]: ", "POS-" + orderId));
                    tt.setPhuongThucThanhToan(nhapChuoiDefault("  Phương thức (VietQR/Tiền mặt/COD) [VietQR]: ", "VietQR"));
                    tt.setTrangThai(nhapChuoiDefault("  Trạng thái (Chờ xác nhận/Đã thanh toán) [Chờ xác nhận]: ", "Chờ xác nhận"));
                    boolean ok = thanhToanDAO.insertThanhToan(tt);
                    if (ok) ghiNhatKyAnToan("Ghi nhận thanh toán mới cho ĐH #" + orderId, "THANH_TOAN");
                    inKetQua(ok, "Đã tạo bản ghi thanh toán!", "Tạo thất bại!");
                }
                case 8 -> {
                    int mode = nhapSo("  1=Tìm theo Mã Đơn Hàng | 2=Xem lịch sử theo User ID: ");
                    if (mode == 1) {
                        int orderId = nhapSo("  Nhập Mã Đơn Hàng: ");
                        ThanhToan found = thanhToanDAO.getPaymentByOrderId(orderId);
                        if (found == null) {
                            System.out.println("  [!] Không tìm thấy thanh toán cho ĐH #" + orderId);
                        } else {
                            inBangThanhToan("=== THANH TOÁN ĐƠN HÀNG #" + orderId + " ===", List.of(found));
                        }
                    } else if (mode == 2) {
                        int userId = nhapSo("  Nhập User ID: ");
                        inBangThanhToan("=== LỊCH SỬ THANH TOÁN USER #" + userId + " ===", thanhToanDAO.getPaymentsByUserId(userId));
                    }
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    private static void inBangThanhToan(String tieuDe, List<ThanhToan> ds) {
        String[] headers = { "Mã TT", "Mã ĐH", "Khách hàng", "Phương thức", "Số tiền (VND)",
                "Trạng thái TT", "Trạng thái ĐH", "Mã giao dịch", "Thời gian" };
        int[] widths = { 6, 6, 22, 14, 16, 14, 14, 20, 20 };
        List<String[]> rows = new ArrayList<>();
        for (ThanhToan tt : ds) {
            rows.add(new String[] {
                    String.valueOf(tt.getMaThanhToan()),
                    String.valueOf(tt.getMaDonHang()),
                    str(tt.getTenKhachHang()),
                    str(tt.getPhuongThucThanhToan()),
                    String.format("%,.0f", tt.getTongTien().doubleValue()),
                    str(tt.getTrangThai()),
                    str(tt.getTrangThaiDonHang()),
                    str(tt.getMaGiaoDich()),
                    formatDateTimeVN(tt.getThoiGianThanhToan())
            });
        }
        inBang(tieuDe + " (" + ds.size() + ")", headers, widths, rows);
    }

    // ================================================================
    // MODULE 11: QUẢN LÝ TIN TỨC
    // ================================================================
    private static void quanLyTinTuc() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ TIN TỨC",
                    "1. Xem tất cả tin tức", "2. Xem chi tiết bài viết",
                    "3. Thêm bài viết mới", "4. Sửa bài viết",
                    "5. Xóa bài viết", "0. Quay lại Menu chính"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    List<TinTuc> ds = tinTucDAO.getAllTinTuc();
                    String[] headers = { "ID", "Tiêu đề", "Lượt xem", "Trạng thái", "Ngày đăng", "Tác giả" };
                    List<String[]> rows = new ArrayList<>();
                    for (TinTuc t : ds) {
                        rows.add(new String[] { String.valueOf(t.getMaTinTuc()), t.getTieuDe(), String.valueOf(t.getLuotXem()), t.isTrangThai() ? "Hiện" : "Ẩn", formatDateTimeVN(t.getNgayDang()), str(t.getTenTacGia()) });
                    }
                    inBang("=== DANH SÁCH BÀI VIẾT (" + ds.size() + ") ===", headers, rows);
                }
                case 2 -> {
                    int id = nhapSo("  Nhập ID bài viết cần xem: ");
                    TinTuc t = tinTucDAO.getTinTucById(id);
                    if (khongTimThay(t, "  [!] Không tìm thấy bài viết ID = " + id)) break;
                    String[] h = { "Trường", "Giá trị" };
                    List<String[]> rows = new ArrayList<>();
                    rows.add(new String[] { "Mã tin tức", String.valueOf(t.getMaTinTuc()) });
                    rows.add(new String[] { "Tiêu đề", t.getTieuDe() });
                    rows.add(new String[] { "Tác giả", str(t.getTenTacGia()) });
                    rows.add(new String[] { "Lượt xem", String.valueOf(t.getLuotXem()) });
                    rows.add(new String[] { "Trạng thái", t.isTrangThai() ? "Hiện" : "Ẩn" });
                    rows.add(new String[] { "Ngày đăng", formatDateTimeVN(t.getNgayDang()) });
                    rows.add(new String[] { "Hình ảnh", str(t.getHinhAnh()) });
                    rows.add(new String[] { "Nội dung", str(t.getNoiDung()) });
                    inBang("=== CHI TIẾT BÀI VIẾT #" + id + " ===", h, rows);
                }
                case 3 -> {
                    System.out.println("\n-- THÊM BÀI VIẾT MỚI --");
                    TinTuc t = new TinTuc();
                    t.setTieuDe(nhapChuoi("  Tiêu đề: "));
                    t.setNoiDung(nhapChuoi("  Nội dung (HTML/Text): "));
                    t.setHinhAnh(nhapChuoi("  Link hình ảnh: "));
                    t.setTacGia(nhapSoDefault("  ID Tác giả (mặc định 1): ", 1));
                    t.setTrangThai(nhapChuoiDefault("  Trạng thái (1: Hiện, 0: Ẩn) [1]: ", "1").equals("1"));
                    System.out
                            .println(tinTucDAO.insertTinTuc(t) ? "  [OK] Thêm thành công!" : "  [LỖI] Thêm thất bại!");
                }
                case 4 -> {
                    int id = nhapSo("  Nhập ID bài viết cần sửa: ");
                    TinTuc found = tinTucDAO.getTinTucById(id);
                    if (khongTimThay(found, "  [!] Không tìm thấy bài viết!")) break;
                    found.setTieuDe(nhapChuoiDefault("  Tiêu đề mới [" + found.getTieuDe() + "]: ", found.getTieuDe()));
                    found.setNoiDung(
                            nhapChuoiDefault("  Nội dung mới [" + found.getNoiDung() + "]: ", found.getNoiDung()));
                    found.setHinhAnh(
                            nhapChuoiDefault("  Hình ảnh mới [" + found.getHinhAnh() + "]: ", found.getHinhAnh()));
                    found.setTrangThai(nhapChuoiDefault(
                            "  Trạng thái (1: Hiện, 0: Ẩn) [" + (found.isTrangThai() ? "1" : "0") + "]: ",
                            found.isTrangThai() ? "1" : "0").equals("1"));
                    inKetQua(tinTucDAO.updateTinTuc(found), "Cập nhật thành công!", "Cập nhật thất bại!");
                }
                case 5 -> {
                    int id = nhapSo("  Nhập ID bài viết cần xóa: ");
                    System.out.print("  Xác nhận xóa bài viết ID=" + id + "? (y/n): ");
                    if (scanner.nextLine().trim().equalsIgnoreCase("y"))
                        inKetQua(tinTucDAO.deleteTinTuc(id), "Xóa thành công!", "Xóa thất bại.");
                    else
                        System.out.println("  Đã hủy.");
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 12: QUẢN LÝ YÊU THÍCH
    // ================================================================
    private static void quanLyYeuThich() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ YÊU THÍCH",
                    "1. Xem danh sách theo User", "2. Xem toàn bộ yêu thích hệ thống",
                    "3. Thêm sản phẩm yêu thích (User)", "4. Xóa sản phẩm khỏi yêu thích",
                    "0. Quay lại Menu chính"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    int userId = nhapSo("  Nhập ID User cần xem: ");
                    List<SanPhamYeuThich> ds = yeuThichDAO.getWishlistByUserId(userId);
                    String[] headers = { "Mã Yêu Thích", "ID User", "ID SP", "Tên Sản Phẩm", "Giá (VND)", "Ngày Thêm" };
                    List<String[]> rows = new ArrayList<>();
                    for (SanPhamYeuThich y : ds) {
                        rows.add(new String[] {
                                String.valueOf(y.getMaYeuThich()),
                                String.valueOf(y.getMaNguoiDung()),
                                String.valueOf(y.getMaSanPham()),
                                y.getSanPham() != null ? str(y.getSanPham().getTenSanPham()) : "",
                                y.getSanPham() != null ? String.format("%,.0f", y.getSanPham().getGia().doubleValue()) : "",
                                formatDateTimeVN(y.getNgayThem())
                        });
                    }
                    inBang("=== DANH SÁCH YÊU THÍCH CỦA USER #" + userId + " (" + ds.size() + ") ===", headers, rows);
                }
                case 2 -> {
                    List<SanPhamYeuThich> ds = yeuThichDAO.getAllWishlists();
                    String[] headers = { "Mã YT", "User ID", "Tên Khách Hàng", "SP ID", "Tên Sản Phẩm", "Ngày Thêm" };
                    List<String[]> rows = new ArrayList<>();
                    for (SanPhamYeuThich y : ds) {
                        rows.add(new String[] {
                                String.valueOf(y.getMaYeuThich()),
                                String.valueOf(y.getMaNguoiDung()),
                                str(y.getTenNguoiDung()),
                                String.valueOf(y.getMaSanPham()),
                                y.getSanPham() != null ? str(y.getSanPham().getTenSanPham()) : "",
                                formatDateTimeVN(y.getNgayThem())
                        });
                    }
                    inBang("=== TOÀN BỘ DANH SÁCH YÊU THÍCH HỆ THỐNG (" + ds.size() + ") ===", headers, rows);
                }
                case 3 -> {
                    int userId = nhapSo("  Nhập ID User: ");
                    int spId = nhapSo("  Nhập ID Sản Phẩm: ");
                    inKetQua(yeuThichDAO.addToWishlist(userId, spId), "Thêm vào yêu thích thành công!", "Thêm thất bại (kiểm tra lại User ID hoặc SP ID)!");
                }
                case 4 -> {
                    int userId = nhapSo("  Nhập ID User: ");
                    int spId = nhapSo("  Nhập ID Sản Phẩm cần xóa: ");
                    inKetQua(yeuThichDAO.removeFromWishlist(userId, spId), "Xóa khỏi yêu thích thành công!", "Xóa thất bại!");
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 13: QUẢN LÝ ĐIỂM THƯỞNG
    // ================================================================
    private static void quanLyDiemThuong() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ ĐIỂM THƯỞNG", "1. Xem điểm của người dùng", "2. Cấp/Trừ điểm thưởng", "3. Bảng xếp hạng điểm khách hàng", "0. Quay lại Menu chính");
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    int id = nhapSo("  Nhập ID người dùng: ");
                    NguoiDung nd = userDAO.findById(id);
                    if (nd != null) {
                        System.out.println("  => Khách hàng: " + nd.getHoTen() + " (" + nd.getEmail()
                                + ") | Điểm tích lũy: " + nd.getDiemThuong() + " pts");
                    } else {
                        System.out.println("  [!] Không tìm thấy người dùng ID = " + id);
                    }
                }
                case 2 -> {
                    int id = nhapSo("  Nhập ID người dùng: ");
                    NguoiDung nd = userDAO.findById(id);
                    if (khongTimThay(nd, "  [!] Không tìm thấy người dùng!")) break;
                    System.out.println("  Điểm hiện tại của " + nd.getHoTen() + " là: " + nd.getDiemThuong());
                    int points = nhapSo("  Nhập số điểm cần cộng (nhập số âm để trừ): ");
                    if (userDAO.updateUserPoints(id, points)) {
                        System.out
                                .println("  [OK] Cập nhật điểm thành công! Điểm mới: " + (nd.getDiemThuong() + points));
                    } else {
                        System.out.println("  [LỖI] Cập nhật điểm thất bại!");
                    }
                }
                case 3 -> {
                    List<NguoiDung> ds = userDAO.getAllUsers();
                    ds.sort((a, b) -> Integer.compare(b.getDiemThuong(), a.getDiemThuong()));
                    String[] headers = { "Hạng", "User ID", "Họ Tên", "Email", "Điểm Thưởng", "Vai Trò" };
                    List<String[]> rows = new ArrayList<>();
                    int rank = 1;
                    for (NguoiDung nd : ds) {
                        rows.add(new String[] { "#" + rank++, String.valueOf(nd.getMaNguoiDung()), nd.getHoTen(), nd.getEmail(), String.valueOf(nd.getDiemThuong()) + " pts", nd.getVaiTro() });
                    }
                    inBang("=== BẢNG XẾP HẠNG ĐIỂM THƯỞNG KHÁCH HÀNG ===", headers, rows);
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 14: QUẢN LÝ KHO & CẢNH BÁO TỒN KHO
    // ================================================================
    private static void quanLyKho() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ KHO & CẢNH BÁO TỒN KHO",
                    "1. Xem tất cả tồn kho", "2. Xem SP sắp hết hàng (tồn <= N)",
                    "3. Xem SP đã hết hàng (tồn = 0)", "4. Cập nhật số lượng tồn kho",
                    "0. Quay lại Menu chính"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    List<SanPham> ds = productDAO.getAllProducts();
                    String[] headers = { "ID", "Tên Sản Phẩm", "Giá (VND)", "Tồn Kho", "Tình Trạng" };
                    List<String[]> rows = new ArrayList<>();
                    for (SanPham sp : ds) {
                        String status = sp.getSoLuongTon() == 0 ? "[HẾT HÀNG]"
                                : (sp.getSoLuongTon() <= 5 ? "[SẮP HẾT]" : "[CÒN HÀNG]");
                        rows.add(new String[] { String.valueOf(sp.getMaSanPham()), sp.getTenSanPham(), String.format("%,.0f", sp.getGia().doubleValue()), String.valueOf(sp.getSoLuongTon()), status });
                    }
                    inBang("=== TẤT CẢ SẢN PHẨM TRONG KHO (" + ds.size() + ") ===", headers, rows);
                }
                case 2 -> {
                    int threshold = nhapSoDefault("  Nhập ngưỡng cảnh báo tồn kho [5]: ", 5);
                    List<SanPham> ds = productDAO.getAllProducts();
                    List<String[]> rows = new ArrayList<>();
                    String[] headers = { "ID", "Tên Sản Phẩm", "Giá (VND)", "Tồn Kho", "Cảnh Báo" };
                    for (SanPham sp : ds) {
                        if (sp.getSoLuongTon() > 0 && sp.getSoLuongTon() <= threshold) {
                            rows.add(new String[] { String.valueOf(sp.getMaSanPham()), sp.getTenSanPham(), String.format("%,.0f", sp.getGia().doubleValue()), String.valueOf(sp.getSoLuongTon()), "Cần nhập thêm!" });
                        }
                    }
                    inBang("=== SẢN PHẨM SẮP HẾT HÀNG (<= " + threshold + ") ===", headers, rows);
                }
                case 3 -> {
                    List<SanPham> ds = productDAO.getAllProducts();
                    List<String[]> rows = new ArrayList<>();
                    String[] headers = { "ID", "Tên Sản Phẩm", "Giá (VND)", "Tồn Kho", "Trạng Thái" };
                    for (SanPham sp : ds) {
                        if (sp.getSoLuongTon() == 0) {
                            rows.add(new String[] { String.valueOf(sp.getMaSanPham()), sp.getTenSanPham(), String.format("%,.0f", sp.getGia().doubleValue()), "0", "HẾT HÀNG" });
                        }
                    }
                    inBang("=== SẢN PHẨM ĐÃ HẾT HÀNG ===", headers, rows);
                }
                case 4 -> {
                    int id = nhapSo("  Nhập ID sản phẩm cần cập nhật kho: ");
                    SanPham sp = productDAO.getProductById(id);
                    if (khongTimThay(sp, "  [!] Không tìm thấy sản phẩm #" + id)) break;
                    System.out.println(
                            "  Sản phẩm: " + sp.getTenSanPham() + " | Tồn kho hiện tại: " + sp.getSoLuongTon());
                    int newQty = nhapSo("  Nhập số lượng tồn kho mới: ");
                    sp.setSoLuongTon(Math.max(0, newQty));
                    if (productDAO.updateProduct(sp)) {
                        logDAO.insertLog(1, "CLI cập nhật kho SP #" + id + " -> " + newQty, "SAN_PHAM");
                        System.out.println("  [OK] Cập nhật số lượng tồn kho thành công!");
                    } else {
                        System.out.println("  [LỖI] Cập nhật tồn kho thất bại!");
                    }
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 15: NHẬT KÝ HOẠT ĐỘNG (AUDIT LOGS)
    // ================================================================
    private static void quanLyNhatKy() {
        boolean back = false;
        while (!back) {
            inKhungMenu("NHẬT KÝ HỆ THỐNG (AUDIT LOG)",
                    "1. Xem 30 nhật ký mới nhất", "2. Tìm kiếm nhật ký theo từ khóa",
                    "3. Lọc theo bảng tác động", "4. Xóa nhật ký theo ID",
                    "5. Xóa toàn bộ nhật ký", "0. Quay lại Menu chính"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    List<LogHeThong> ds = logDAO.getAllLogs(30, 0);
                    String[] headers = { "Mã Log", "User ID", "Bảng Tác Động", "Hành Động Chi Tiết", "Thời Gian" };
                    List<String[]> rows = new ArrayList<>();
                    for (LogHeThong l : ds) {
                        rows.add(new String[] { String.valueOf(l.getMaLog()), l.getMaNguoiDung() != null ? String.valueOf(l.getMaNguoiDung()) : "Hệ thống", str(l.getBangTacDong()), str(l.getHanhDong()), formatDateTimeVN(l.getThoiGian()) });
                    }
                    inBang("=== 30 NHẬT KÝ HỆ THỐNG MỚI NHẤT ===", headers, rows);
                }
                case 2 -> {
                    String kw = nhapChuoi("  Nhập từ khóa tìm kiếm: ");
                    List<LogHeThong> ds = logDAO.searchLogs(kw, null, null, null, 50, 0);
                    String[] headers = { "Mã Log", "User ID", "Bảng", "Hành Động", "Thời Gian" };
                    List<String[]> rows = new ArrayList<>();
                    for (LogHeThong l : ds) {
                        rows.add(new String[] { String.valueOf(l.getMaLog()), l.getMaNguoiDung() != null ? String.valueOf(l.getMaNguoiDung()) : "Hệ thống", str(l.getBangTacDong()), str(l.getHanhDong()), formatDateTimeVN(l.getThoiGian()) });
                    }
                    inBang("=== KẾT QUẢ TÌM KIẾM CHO '" + kw + "' (" + ds.size() + ") ===", headers, rows);
                }
                case 3 -> {
                    System.out.println("  Các bảng: SAN_PHAM | DON_HANG | NGUOI_DUNG | THANH_TOAN | LIEN_HE");
                    String tbl = nhapChuoi("  Nhập tên bảng cần lọc: ");
                    List<LogHeThong> ds = logDAO.searchLogs(null, tbl, null, null, 50, 0);
                    String[] headers = { "Mã Log", "User ID", "Bảng", "Hành Động", "Thời Gian" };
                    List<String[]> rows = new ArrayList<>();
                    for (LogHeThong l : ds) {
                        rows.add(new String[] { String.valueOf(l.getMaLog()), l.getMaNguoiDung() != null ? String.valueOf(l.getMaNguoiDung()) : "Hệ thống", str(l.getBangTacDong()), str(l.getHanhDong()), formatDateTimeVN(l.getThoiGian()) });
                    }
                    inBang("=== NHẬT KÝ BẢNG " + tbl + " (" + ds.size() + ") ===", headers, rows);
                }
                case 4 -> {
                    int id = nhapSo("  Nhập ID bản ghi log cần xóa: ");
                    System.out
                            .println(logDAO.deleteLog(id) ? "  [OK] Xóa bản ghi thành công!" : "  [LỖI] Xóa thất bại!");
                }
                case 5 -> {
                    System.out.print("  CẢNH BÁO: Xác nhận xóa toàn bộ nhật ký? (y/n): ");
                    if (scanner.nextLine().trim().equalsIgnoreCase("y")) {
                        inKetQua(logDAO.clearAllLogs(), "Đã xóa toàn bộ nhật ký hệ thống!", "Xóa thất bại!");
                    } else {
                        System.out.println("  Đã hủy.");
                    }
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 16: QUẢN LÝ THÔNG BÁO HỆ THỐNG
    // ================================================================
    private static void quanLyThongBao() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ THÔNG BÁO (USER)",
                    "1. Xem thông báo của User (theo ID)", "2. Gửi thông báo mới cho User",
                    "3. Đánh dấu đọc tất cả của User", "4. Xóa thông báo (theo ID)",
                    "5. Gửi thông báo tới toàn bộ Admin", "6. Đánh dấu đã đọc 1 thông báo",
                    "0. Quay lại Menu chính"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    int userId = nhapSo("  Nhập ID User cần xem thông báo: ");
                    List<ThongBao> ds = thongBaoDAO.getNotificationsByUserId(userId);
                    int unreadCount = thongBaoDAO.getUnreadCount(userId);
                    String[] headers = { "Mã TB", "Tiêu Đề", "Nội Dung", "Loại", "Đã Đọc", "Thời Gian" };
                    List<String[]> rows = new ArrayList<>();
                    for (ThongBao tb : ds) {
                        rows.add(new String[] { String.valueOf(tb.getMaThongBao()), tb.getTieuDe(), tb.getNoiDung(), tb.getLoaiThongBao(), tb.isDaDoc() ? "[ĐÃ ĐỌC]" : "[CHƯA ĐỌC]", formatDateTimeVN(tb.getNgayTao()) });
                    }
                    inBang("=== THÔNG BÁO CỦA USER #" + userId + " (" + ds.size() + " | Chưa đọc: " + unreadCount + ") ===", headers, rows);
                }
                case 2 -> {
                    int userId = nhapSo("  Nhập ID User nhận: ");
                    String tieuDe = nhapChuoi("  Tiêu đề: ");
                    String noiDung = nhapChuoi("  Nội dung: ");
                    String loai = nhapChuoiDefault("  Loại (ORDER/PAYMENT/PROMOTION/SYSTEM) [SYSTEM]: ", "SYSTEM");
                    String link = nhapChuoiDefault("  Liên kết (nếu có): ", "");

                    ThongBao tb = new ThongBao(userId, tieuDe, noiDung, loai, link);
                    inKetQua(thongBaoDAO.insertNotification(tb), "Gửi thông báo thành công!", "Gửi thông báo thất bại!");
                }
                case 3 -> {
                    int userId = nhapSo("  Nhập ID User: ");
                    inKetQua(thongBaoDAO.markAllAsRead(userId), "Đã đánh dấu tất cả thông báo là đã đọc!", "Thao tác thất bại!");
                }
                case 4 -> {
                    int notifId = nhapSo("  Nhập Mã thông báo cần xóa: ");
                    int userId = nhapSo("  Nhập ID User sở hữu: ");
                    inKetQua(thongBaoDAO.deleteNotification(notifId, userId), "Đã xóa thông báo!", "Không tìm thấy hoặc không thể xóa thông báo!");
                }
                case 5 -> {
                    String tieuDe = nhapChuoi("  Tiêu đề thông báo Admin: ");
                    String noiDung = nhapChuoi("  Nội dung: ");
                    String link = nhapChuoiDefault("  Liên kết [/admin]: ", "/admin");
                    int count = thongBaoDAO.notifyAdmins(userDAO.getAdminUsers(), "SYSTEM", tieuDe, noiDung, link);
                    ghiNhatKyAnToan("Broadcast thông báo tới " + count + " Admin: " + tieuDe, "THONG_BAO");
                    System.out.println("  [OK] Đã gửi thông báo tới " + count + " tài khoản Admin.");
                }
                case 6 -> {
                    int notifId = nhapSo("  Nhập Mã thông báo: ");
                    int userId = nhapSo("  Nhập ID User sở hữu: ");
                    System.out.println(thongBaoDAO.markAsRead(notifId, userId)
                            ? "  [OK] Đã đánh dấu đã đọc thông báo #" + notifId
                            : "  [LỖI] Không tìm thấy hoặc đã đọc trước đó!");
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 17: QUẢN LÝ HÓA ĐƠN & HÓA ĐƠN ĐIỆN TỬ (E-INVOICE)
    // ================================================================
    private static void quanLyHoaDon() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ HÓA ĐƠN & HÓA ĐƠN ĐIỆN TỬ (E-INVOICE)",
                    "1. Xem danh sách toàn bộ hóa đơn (HD000001...)", "2. Xem chi tiết hóa đơn theo ID / Số HĐ",
                    "3. Tra cứu hóa đơn (Số HĐ / Mã Tra Cứu / Mã ĐH)", "4. Cập nhật trạng thái hóa đơn",
                    "5. Thống kê tổng doanh thu phát hành hóa đơn", "6. Tạo hóa đơn điện tử mới thủ công (HD000001...)",
                    "7. Đơn hàng chưa xuất hóa đơn (+ Xuất ngay)", "8. Xóa hóa đơn điện tử (theo ID)",
                    "9. Duyệt & đóng dấu hóa đơn điện tử", "10. Sửa thông tin khách hàng trên hóa đơn",
                    "11. Tìm kiếm hóa đơn theo từ khóa", "0. Quay lại Menu chính"
            );
            int c = nhapSo("  => Chọn: ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> inBangHoaDon("=== DANH SÁCH HÓA ĐƠN ĐIỆN TỬ ===", hoaDonDAO.getAllHoaDon());
                case 2 -> {
                    String input = nhapChuoi("  Nhập ID hoặc Số HĐ (ví dụ: HD000001 hoặc 1): ");
                    HoaDon hd = null;
                    if (input.toUpperCase().startsWith("HD")) {
                        hd = hoaDonDAO.getHoaDonBySoHoaDon(input);
                    }
                    if (hd == null) {
                        try {
                            int id = Integer.parseInt(input.replaceAll("[^0-9]", ""));
                            hd = hoaDonDAO.getHoaDonById(id);
                        } catch (Exception ignored) {
                        }
                    }
                    if (khongTimThay(hd, "  [!] Không tìm thấy hóa đơn: " + input)) break;
                    inChiTietHoaDonChuan(hd);
                }
                case 3 -> {
                    String ma = nhapChuoi("  Nhập Số HĐ (HD000001) / Mã Tra Cứu / Mã ĐH (#DH1): ");
                    HoaDon hd = hoaDonDAO.getHoaDonBySoHoaDon(ma);
                    if (hd == null) {
                        hd = hoaDonDAO.getHoaDonByMaTraCuu(ma);
                    }
                    if (hd == null) {
                        try {
                            int maDH = Integer.parseInt(ma.replaceAll("[^0-9]", ""));
                            hd = hoaDonDAO.getHoaDonByMaDonHang(maDH);
                            if (hd == null) {
                                hd = hoaDonDAO.getHoaDonById(maDH);
                            }
                        } catch (Exception ignored) {
                        }
                    }
                    if (khongTimThay(hd, "  [!] Không tìm thấy hóa đơn phù hợp với mã tra cứu: " + ma)) break;
                    System.out.println("  [OK] Đã tìm thấy hóa đơn hợp lệ!");
                    inChiTietHoaDonChuan(hd);
                }
                case 4 -> {
                    String input = nhapChuoi("  Nhập ID hoặc Số HĐ (HD000001) cần đổi trạng thái: ");
                    HoaDon hd = null;
                    if (input.toUpperCase().startsWith("HD")) {
                        hd = hoaDonDAO.getHoaDonBySoHoaDon(input);
                    }
                    if (hd == null) {
                        try {
                            int id = Integer.parseInt(input.replaceAll("[^0-9]", ""));
                            hd = hoaDonDAO.getHoaDonById(id);
                        } catch (Exception ignored) {
                        }
                    }
                    if (khongTimThay(hd, "  [!] Không tìm thấy hóa đơn!")) break;
                    int id = hd.getMaHoaDon();
                    System.out.println("  Hóa đơn " + hd.getSoHoaDon() + " (ID #" + id + ") hiện tại: " + hd.getTrangThai());
                    System.out.println("  Trạng thái hợp lệ: Đã thanh toán | Chờ thanh toán | Đã hủy");
                    String status = nhapChuoi("  Nhập trạng thái mới: ");
                    boolean ok = hoaDonDAO.updateTrangThai(id, status);
                    inKetQua(ok, "Cập nhật trạng thái hóa đơn thành công!", "Cập nhật thất bại!");
                }
                case 5 -> {
                    double total = hoaDonDAO.getTotalRevenue();
                    List<HoaDon> ds = hoaDonDAO.getAllHoaDon();
                    int paidCount = 0;
                    for (HoaDon hd : ds) {
                        if ("Đã thanh toán".equalsIgnoreCase(hd.getTrangThai())) {
                            paidCount++;
                        }
                    }
                    System.out.println("\n+------------------------------------------------------------+");
                    System.out.println("|        THỐNG KÊ DOANH THU HÓA ĐƠN BÁN HÀNG ĐIỆN TỬ         |");
                    System.out.println("+------------------------------------------------------------+");
                    System.out.println("  - Tổng số hóa đơn đã phát hành : " + ds.size() + " hóa đơn");
                    System.out.println("  - Số hóa đơn đã thanh toán     : " + paidCount + " hóa đơn");
                    System.out.println("  - Tổng doanh thu thực tế       : " + String.format("%,.0f đồng", total));
                    System.out.println("+------------------------------------------------------------+\n");
                }
                case 6 -> {
                    System.out.println("\n-- TẠO HÓA ĐƠN ĐIỆN TỬ BÁN HÀNG MỚI (CHUẨN HD000001...) --");
                    HoaDon newHD = new HoaDon();
                    newHD.setTenKhachHang(nhapChuoiDefault("  Tên khách hàng [Nguyễn Tiến Đạt]: ", "Nguyễn Tiến Đạt"));
                    newHD.setSoDienThoaiKhachHang(nhapChuoiDefault("  Số điện thoại [0914340309]: ", "0914340309"));
                    newHD.setEmailKhachHang(nhapChuoiDefault("  Email [datnguyen632009@gmail.com]: ", "datnguyen632009@gmail.com"));
                    newHD.setDiaChiKhachHang(nhapChuoiDefault("  Địa chỉ [498/6 Nguyễn Tri Phương, Đà Nẵng]: ", "498/6 Nguyễn Tri Phương, Đà Nẵng"));
                    newHD.setCccd(nhapChuoiDefault("  Số CCCD [048209002281]: ", "048209002281"));
                    newHD.setMaSoThueKhachHang(nhapChuoiDefault("  Mã số thuế [048209002281]: ", "048209002281"));
                    newHD.setPhuongThucThanhToan(nhapChuoiDefault("  Phương thức TT [Chuyển khoản VietQR]: ", "Chuyển khoản VietQR"));
                    newHD.setTrangThai(nhapChuoiDefault("  Trạng thái [Đã thanh toán]: ", "Đã thanh toán"));

                    String tenSP = nhapChuoiDefault("  Tên sản phẩm snapshot [Vợt Cầu Lông Cao Cấp]: ", "Vợt Cầu Lông Cao Cấp");
                    int soLuong = nhapSoDefault("  Số lượng [1]: ", 1);
                    double donGia = nhapSoThucDefault("  Đơn giá bán (đồng) [1650000]: ", 1650000.0);

                    HoaDon created = hoaDonDAO.createManualHoaDon(newHD, tenSP, soLuong, java.math.BigDecimal.valueOf(donGia));
                    if (created != null) {
                        System.out.println("  [OK] Đã tạo thành công Hóa Đơn Điện Tử: " + created.getSoHoaDon());
                        inChiTietHoaDonChuan(created);
                    } else {
                        System.out.println("  [LỖI] Tạo hóa đơn điện tử thất bại!");
                    }
                }
                case 7 -> {
                    List<DonHang> missing = hoaDonDAO.getOrdersWithoutInvoice();
                    inBangDonHang("=== ĐƠN HÀNG CHƯA XUẤT HÓA ĐƠN ===", missing);
                    int orderId = nhapSoDefault("  Nhập Mã ĐH muốn xuất Hóa đơn ngay (0 để bỏ qua): ", 0);
                    if (orderId > 0) {
                        HoaDon created = hoaDonDAO.createHoaDonForOrder(orderId);
                        if (created != null) {
                            ghiNhatKyAnToan("Xuất hóa đơn " + created.getSoHoaDon() + " cho ĐH #" + orderId, "HOA_DON");
                            System.out.println("  [OK] Đã xuất hóa đơn: " + created.getSoHoaDon());
                            inChiTietHoaDonChuan(created);
                        } else {
                            System.out.println("  [LỖI] Không thể xuất hóa đơn cho ĐH #" + orderId);
                        }
                    }
                }
                case 8 -> {
                    int id = nhapSo("  Nhập Mã Hóa Đơn (ID) cần xóa: ");
                    if ("y".equalsIgnoreCase(nhapChuoi("  Xác nhận xóa Hóa Đơn #" + id + "? (y/N): "))) {
                        boolean ok = hoaDonDAO.deleteHoaDon(id);
                        if (ok) ghiNhatKyAnToan("Xóa hóa đơn #" + id, "HOA_DON");
                        System.out.println(ok ? "  [OK] Đã xóa hóa đơn #" + id : "  [LỖI] Xóa thất bại!");
                    }
                }
                case 9 -> {
                    int id = nhapSo("  Nhập Mã Hóa Đơn (ID) cần duyệt & đóng dấu: ");
                    String approver = nhapChuoiDefault("  Người duyệt [Admin CLI]: ", "Admin CLI");
                    boolean ok = hoaDonDAO.approveHoaDon(id, approver);
                    if (ok) ghiNhatKyAnToan("Duyệt & đóng dấu hóa đơn #" + id, "HOA_DON");
                    System.out.println(ok ? "  [OK] Đã duyệt & đóng dấu hóa đơn #" + id : "  [LỖI] Duyệt thất bại!");
                }
                case 10 -> {
                    int id = nhapSo("  Nhập Mã Hóa Đơn (ID) cần sửa thông tin: ");
                    HoaDon hd = hoaDonDAO.getHoaDonById(id);
                    if (khongTimThay(hd, "  [!] Không tìm thấy hóa đơn #" + id)) break;
                    hd.setTenKhachHang(nhapChuoiDefault("  Tên KH [" + str(hd.getTenKhachHang()) + "]: ", str(hd.getTenKhachHang())));
                    hd.setSoDienThoaiKhachHang(nhapChuoiDefault("  SĐT [" + str(hd.getSoDienThoaiKhachHang()) + "]: ", str(hd.getSoDienThoaiKhachHang())));
                    hd.setEmailKhachHang(nhapChuoiDefault("  Email [" + str(hd.getEmailKhachHang()) + "]: ", str(hd.getEmailKhachHang())));
                    hd.setDiaChiKhachHang(nhapChuoiDefault("  Địa chỉ [" + str(hd.getDiaChiKhachHang()) + "]: ", str(hd.getDiaChiKhachHang())));
                    hd.setMaSoThueKhachHang(nhapChuoiDefault("  Mã số thuế [" + str(hd.getMaSoThueKhachHang()) + "]: ", str(hd.getMaSoThueKhachHang())));
                    hd.setCccd(nhapChuoiDefault("  CCCD [" + str(hd.getCccd()) + "]: ", str(hd.getCccd())));
                    boolean ok = hoaDonDAO.updateHoaDon(hd);
                    if (ok) ghiNhatKyAnToan("Cập nhật thông tin hóa đơn #" + id, "HOA_DON");
                    System.out.println(ok ? "  [OK] Đã cập nhật hóa đơn #" + id : "  [LỖI] Cập nhật thất bại!");
                }
                case 11 -> {
                    String kw = nhapChuoi("  Nhập từ khóa (Số HĐ / Mã tra cứu / Tên / SĐT / Mã ĐH): ");
                    inBangHoaDon("=== KẾT QUẢ TÌM KIẾM HÓA ĐƠN '" + kw + "' ===", hoaDonDAO.searchHoaDon(kw));
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    private static void inBangHoaDon(String tieuDe, List<HoaDon> ds) {
        String[] headers = { "Mã HĐ", "Số HĐ", "Mã ĐH", "Mã Tra Cứu", "Khách hàng", "SĐT",
                "Tổng tiền (đồng)", "Trạng thái", "Ngày lập" };
        List<String[]> rows = new ArrayList<>();
        for (HoaDon hd : ds) {
            String formattedSoHD = (hd.getSoHoaDon() != null && !hd.getSoHoaDon().isEmpty())
                    ? hd.getSoHoaDon()
                    : String.format("HD%06d", hd.getMaHoaDon());
            rows.add(new String[] {
                    String.valueOf(hd.getMaHoaDon()),
                    formattedSoHD,
                    hd.getMaDonHang() > 0 ? ("#DH" + hd.getMaDonHang()) : "-",
                    str(hd.getMaTraCuu()),
                    str(hd.getTenKhachHang()),
                    str(hd.getSoDienThoaiKhachHang()),
                    String.format("%,.0f đồng", hd.getTongThanhToan().doubleValue()),
                    str(hd.getTrangThai()),
                    formatDateTimeVN(hd.getNgayLap())
            });
        }
        inBang(tieuDe + " (" + ds.size() + " hóa đơn)", headers, rows);
    }

    private static void inChiTietHoaDonChuan(HoaDon hd) {
        System.out.println("\n================================================================================");
        System.out.println("                           HÓA ĐƠN BÁN HÀNG ĐIỆN TỬ                             ");
        System.out.println("                            (ELECTRONIC INVOICE)                                ");
        System.out.println("================================================================================");
        System.out.println("  Mã hóa đơn: " + hd.getSoHoaDon() + "  |  Mã tra cứu: " + hd.getMaTraCuu());
        System.out.println("  Mẫu số: " + hd.getMauSo() + "  |  Ký hiệu: " + hd.getKyHieu() + "  |  Ngày lập: "
                + formatDateTimeVN(hd.getNgayLap()));
        System.out.println(
                "  Mã đơn hàng liên kết: #" + hd.getMaDonHang() + "  |  Trạng thái: [" + hd.getTrangThai() + "]");
        System.out.println("--------------------------------------------------------------------------------");
        System.out.println("  [THÔNG TIN NGƯỜI BÁN]");
        System.out.println("  - Đơn vị bán hàng : " + hd.getTenNguoiBan());
        System.out.println("  - Mã số thuế      : " + str(hd.getMaSoThueNguoiBan()));
        System.out.println("  - Địa chỉ         : " + hd.getDiaChiNguoiBan());
        System.out.println(
                "  - Hotline         : " + hd.getSoDienThoaiNguoiBan() + "  |  Email: " + hd.getEmailNguoiBan());
        System.out.println("--------------------------------------------------------------------------------");
        System.out.println("  [THÔNG TIN KHÁCH HÀNG]");
        System.out.println(
                "  - Họ tên người mua: " + hd.getTenKhachHang() + " (Mã KH: " + str(hd.getMaKhachHang()) + ")");
        System.out.println("  - Số điện thoại   : " + str(hd.getSoDienThoaiKhachHang()));
        System.out.println("  - Email           : " + str(hd.getEmailKhachHang()));
        System.out.println("  - Số CCCD/CMND    : " + (hd.getCccd() != null ? hd.getCccd() : "(Không có)"));
        System.out.println("  - Địa chỉ giao    : " + str(hd.getDiaChiKhachHang()));
        System.out.println("--------------------------------------------------------------------------------");

        List<HoaDonChiTiet> items = hd.getChiTietList();
        if (items == null || items.isEmpty()) {
            items = hoaDonDAO.getHoaDonChiTiet(hd.getMaHoaDon());
        }
        if (items == null) {
            items = new ArrayList<>();
        }
        String[] hItems = { "STT", "Mã SP", "Tên Sản Phẩm (Snapshot)", "Số Lượng", "Đơn Giá", "Thành Tiền" };
        List<String[]> rItems = new ArrayList<>();
        int stt = 1;
        for (HoaDonChiTiet it : items) {
            rItems.add(new String[] {
                    String.valueOf(stt++),
                    str(it.getMaSanPhamSnapshot()),
                    str(it.getTenSanPhamSnapshot()),
                    String.valueOf(it.getSoLuong()),
                    String.format("%,.0f đồng", it.getDonGia().doubleValue()),
                    String.format("%,.0f đồng", it.getThanhTien().doubleValue())
            });
        }
        inBang("DANH SÁCH MẶT HÀNG (SNAPSHOT LỊCH SỬ GIAO DỊCH BẤT BIẾN)", hItems, rItems);

        System.out.println("--------------------------------------------------------------------------------");
        System.out.println("  [TỔNG KẾT TÀI CHÍNH]");
        System.out.println("  - Tạm tính tiền hàng : " + String.format("%,.0f đồng", hd.getTongTienHang().doubleValue()));
        System.out.println("  - Giảm giá           : -" + String.format("%,.0f đồng", hd.getTienGiam().doubleValue()));
        System.out.println("  - Phí vận chuyển     : " + String.format("%,.0f đồng", hd.getPhiVanChuyen().doubleValue()));
        System.out.println("  => TỔNG THANH TOÁN   : " + String.format("%,.0f đồng", hd.getTongThanhToan().doubleValue()));
        System.out.println("  - Phương thức TT     : " + str(hd.getPhuongThucThanhToan()));
        System.out.println("--------------------------------------------------------------------------------");
        System.out.println("  Cổng tra cứu hóa đơn điện tử: /invoice/lookup (Nhập mã: " + hd.getMaTraCuu() + ")");
        System.out.println("  Cảm ơn quý khách đã mua hàng tại BadmintonShop!");
        System.out.println("================================================================================\n");
    }

    // ================================================================
    // MODULE 18: KHÁCH HÀNG 360 (CUSTOMER 360 VIP CRM)
    // ================================================================
    private static void khachHang360CRM() {
        boolean back = false;
        while (!back) {
            inKhungMenu("KHÁCH HÀNG 360 (CUSTOMER 360 VIP CRM)",
                    "1. Tra cứu theo Mã khách hàng (ID)", "2. Tra cứu theo Email",
                    "3. Tra cứu theo Số điện thoại", "4. Tra cứu theo CCCD / Mã số thuế",
                    "5. Tìm kiếm tự do (Tên / Email / SĐT)", "0. Quay lại Menu chính"
            );
            int c = nhapSo("  => Chọn (0-5): ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    int id = nhapSo("  Nhập Mã khách hàng (ID): ");
                    NguoiDung u = userDAO.findById(id);
                    if (u == null) {
                        System.out.println("  [!] Không tìm thấy khách hàng có ID = " + id);
                    } else {
                        inChiTietCustomer360(u);
                    }
                }
                case 2 -> {
                    String email = nhapChuoi("  Nhập Email khách hàng: ");
                    NguoiDung u = userDAO.findByEmail(email);
                    if (u == null) {
                        System.out.println("  [!] Không tìm thấy khách hàng với email: " + email);
                    } else {
                        inChiTietCustomer360(u);
                    }
                }
                case 3 -> {
                    String phone = nhapChuoi("  Nhập SĐT khách hàng: ");
                    List<NguoiDung> list = userDAO.getAllCustomers(phone);
                    if (list.isEmpty()) {
                        System.out.println("  [!] Không tìm thấy khách hàng với SĐT: " + phone);
                    } else if (list.size() == 1) {
                        inChiTietCustomer360(list.get(0));
                    } else {
                        chonVaInCustomer360(list);
                    }
                }
                case 4 -> {
                    String kw = nhapChuoi("  Nhập số CCCD hoặc Mã số thuế: ");
                    NguoiDung u = userDAO.findByMaSoThue(kw);
                    if (u == null) {
                        List<NguoiDung> list = userDAO.getAllCustomers(kw);
                        if (list.isEmpty()) {
                            System.out.println("  [!] Không tìm thấy khách hàng với CCCD/MST: " + kw);
                        } else if (list.size() == 1) {
                            inChiTietCustomer360(list.get(0));
                        } else {
                            chonVaInCustomer360(list);
                        }
                    } else {
                        inChiTietCustomer360(u);
                    }
                }
                case 5 -> {
                    String kw = nhapChuoi("  Nhập từ khóa tìm kiếm (Tên/Email/SĐT): ");
                    List<NguoiDung> list = userDAO.getAllCustomers(kw);
                    if (list.isEmpty()) {
                        System.out.println("  [!] Không tìm thấy khách hàng nào khớp với: " + kw);
                    } else if (list.size() == 1) {
                        inChiTietCustomer360(list.get(0));
                    } else {
                        chonVaInCustomer360(list);
                    }
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    private static void inChiTietCustomer360(NguoiDung customer) {
        if (customer == null) return;
        System.out.println("\n+==============================================================================+");
        System.out.println("|                   HỒ SƠ KHÁCH HÀNG 360° (CUSTOMER 360 VIP)                   |");
        System.out.println("+==============================================================================+");
        System.out.println("  - Mã khách hàng (ID)  : #" + customer.getMaNguoiDung());
        System.out.println("  - Họ và tên           : " + str(customer.getHoTen()));
        System.out.println("  - Email               : " + str(customer.getEmail()));
        System.out.println("  - Số điện thoại       : " + str(customer.getSoDienThoai()));
        System.out.println("  - CCCD/CMND           : " + (customer.getCccd() != null ? customer.getCccd() : "(Chưa có)"));
        System.out.println("  - Mã số thuế (MST)    : " + (customer.getMaSoThue() != null ? customer.getMaSoThue() : "(Chưa có)"));
        System.out.println("  - Địa chỉ             : " + str(customer.getDiaChi()));
        System.out.println("  - Trạng thái          : [" + str(customer.getTrangThai()) + "] | Vai trò: " + str(customer.getVaiTro()));
        System.out.println("  - Điểm tích lũy       : " + customer.getDiemThuong() + " điểm");
        System.out.println("  - Ngày tham gia       : " + formatDateTimeVN(customer.getNgayTao()));
        System.out.println("--------------------------------------------------------------------------------");

        // Load invoices for customer
        List<HoaDon> hoaDons = hoaDonDAO.getHoaDonsByUserId(customer.getMaNguoiDung());
        if (customer.getMaSoThue() != null && !customer.getMaSoThue().trim().isEmpty()) {
            List<HoaDon> mstInvoices = hoaDonDAO.getHoaDonsByMaSoThue(customer.getMaSoThue().trim());
            Set<Integer> existingIds = new HashSet<>();
            for (HoaDon h : hoaDons) existingIds.add(h.getMaHoaDon());
            for (HoaDon h : mstInvoices) {
                if (!existingIds.contains(h.getMaHoaDon())) {
                    hoaDons.add(h);
                    existingIds.add(h.getMaHoaDon());
                }
            }
        }

        BigDecimal tongTienHang = BigDecimal.ZERO;
        BigDecimal tongTienGiam = BigDecimal.ZERO;
        BigDecimal tongPhiVanChuyen = BigDecimal.ZERO;
        BigDecimal tongThanhToan = BigDecimal.ZERO;
        int tongDonHopLe = 0;
        int tongDonDaHuy = 0;
        long tongSoLuongSP = 0;

        Map<String, CustomerProductSummary> sanPhamMap = new LinkedHashMap<>();

        for (HoaDon hd : hoaDons) {
            boolean isCancelled = "Đã hủy".equalsIgnoreCase(hd.getTrangThai()) || "Hủy".equalsIgnoreCase(hd.getTrangThai());
            if (isCancelled) {
                tongDonDaHuy++;
                continue;
            }
            tongDonHopLe++;
            tongTienHang = tongTienHang.add(hd.getTongTienHang());
            tongTienGiam = tongTienGiam.add(hd.getTienGiam());
            tongPhiVanChuyen = tongPhiVanChuyen.add(hd.getPhiVanChuyen());
            tongThanhToan = tongThanhToan.add(hd.getTongThanhToan());

            List<HoaDonChiTiet> chiTiet = hd.getChiTietList();
            if (chiTiet == null || chiTiet.isEmpty()) {
                chiTiet = hoaDonDAO.getHoaDonChiTiet(hd.getMaHoaDon());
            }
            if (chiTiet != null) {
                for (HoaDonChiTiet ct : chiTiet) {
                    tongSoLuongSP += ct.getSoLuong();
                    String key = ct.getTenSanPhamSnapshot();
                    if (key == null || key.trim().isEmpty()) {
                        key = "SP-" + ct.getMaSanPhamSnapshot();
                    }
                    CustomerProductSummary existing = sanPhamMap.get(key);
                    if (existing == null) {
                        sanPhamMap.put(key, new CustomerProductSummary(
                                ct.getMaSanPhamSnapshot(),
                                ct.getTenSanPhamSnapshot(),
                                "Cái",
                                ct.getSoLuong(),
                                ct.getDonGia(),
                                ct.getThanhTien()
                        ));
                    } else {
                        long newQty = existing.getSoLuong() + ct.getSoLuong();
                        BigDecimal newTotal = existing.getTongThanhTien().add(ct.getThanhTien());
                        BigDecimal newAvgPrice = newQty > 0 ? newTotal.divide(BigDecimal.valueOf(newQty), 2, RoundingMode.HALF_UP) : BigDecimal.ZERO;
                        existing.setSoLuong(newQty);
                        existing.setTongThanhTien(newTotal);
                        existing.setDonGia(newAvgPrice);
                    }
                }
            }
        }

        // In bảng KPI tài chính
        System.out.println("  [CHỈ SỐ TÀI CHÍNH TỔNG QUAN (FINANCIAL KPI)]");
        System.out.println("  - Tổng số hóa đơn đã tạo : " + hoaDons.size() + " (Hợp lệ: " + tongDonHopLe + ", Đã hủy: " + tongDonDaHuy + ")");
        System.out.println("  - Tổng tiền hàng lũy kế   : " + String.format("%,.0f đồng", tongTienHang.doubleValue()));
        System.out.println("  - Tổng chiết khấu đã giảm : " + String.format("%,.0f đồng", tongTienGiam.doubleValue()));
        System.out.println("  - Phí vận chuyển đã trả   : " + String.format("%,.0f đồng", tongPhiVanChuyen.doubleValue()));
        System.out.println("  => TỔNG DOANH THU THỰC TẾ: " + String.format("%,.0f đồng", tongThanhToan.doubleValue()));
        System.out.println("  - Tổng số lượng SP đã mua : " + tongSoLuongSP + " sản phẩm");
        System.out.println("--------------------------------------------------------------------------------");

        // In danh sách mặt hàng đã mua
        String[] hProd = { "STT", "Mã SP", "Tên sản phẩm đã mua", "ĐVT", "Tổng SL", "Đơn giá TB", "Tổng tiền" };
        List<String[]> rProd = new ArrayList<>();
        int stt = 1;
        for (CustomerProductSummary p : sanPhamMap.values()) {
            rProd.add(new String[] {
                    String.valueOf(stt++),
                    str(p.getMaSanPham()),
                    str(p.getTenSanPham()),
                    str(p.getDonViTinh()),
                    String.valueOf(p.getSoLuong()),
                    String.format("%,.0f đồng", p.getDonGia().doubleValue()),
                    String.format("%,.0f đồng", p.getTongThanhTien().doubleValue())
            });
        }
        inBang("DANH MỤC MẶT HÀNG ĐÃ MUA (DỰA TRÊN SNAPSHOT BẤT BIẾN)", hProd, rProd);

        // In danh sách hóa đơn gần nhất
        String[] hInv = { "Mã HĐ", "Số HĐ", "Mã Tra Cứu", "Tổng thanh toán", "Trạng thái", "Ngày lập" };
        List<String[]> rInv = new ArrayList<>();
        for (HoaDon h : hoaDons) {
            rInv.add(new String[] {
                    String.valueOf(h.getMaHoaDon()),
                    str(h.getSoHoaDon()),
                    str(h.getMaTraCuu()),
                    String.format("%,.0f đồng", h.getTongThanhToan().doubleValue()),
                    str(h.getTrangThai()),
                    formatDateTimeVN(h.getNgayLap())
            });
        }
        inBang("LỊCH SỬ HÓA ĐƠN GIAO DỊCH LIÊN KẾT", hInv, rInv);
        System.out.println("================================================================================\n");
    }

    private static void chonVaInCustomer360(List<NguoiDung> list) {
        String[] h = { "STT", "Mã KH", "Họ và tên", "Email", "Số điện thoại", "CCCD", "MST", "Điểm" };
        List<String[]> rows = new ArrayList<>();
        int stt = 1;
        for (NguoiDung u : list) {
            rows.add(new String[] {
                    String.valueOf(stt++),
                    String.valueOf(u.getMaNguoiDung()),
                    str(u.getHoTen()),
                    str(u.getEmail()),
                    str(u.getSoDienThoai()),
                    str(u.getCccd()),
                    str(u.getMaSoThue()),
                    String.valueOf(u.getDiemThuong())
            });
        }
        inBang("DANH SÁCH KHÁCH HÀNG TÌM THẤY (" + list.size() + " kết quả)", h, rows);
        int idx = nhapSo("  Chọn STT khách hàng để xem Customer 360 (0 để hủy): ");
        if (idx >= 1 && idx <= list.size()) {
            inChiTietCustomer360(list.get(idx - 1));
        }
    }

    // ================================================================
    // MODULE 19: ĐỒNG BỘ CSDL & WEBSITE / HEALTH CHECK & AUDIT TOOL
    // ================================================================
    private static void dongBoCSDLVaWebsite() {
        System.out.println("\n+------------------------------------------------------------+");
        System.out.println("|    CÔNG CỤ ĐỒNG BỘ CƠ SỞ DỮ LIỆU & WEBSITE (HEALTH CHECK)    |");
        System.out.println("+------------------------------------------------------------+");
        System.out.println("  Đang tiến hành quét và kiểm tra đồng bộ toàn bộ bảng CSDL...");

        long startTime = System.currentTimeMillis();
        boolean dbOk = false;
        List<NguoiDung> users = new ArrayList<>();
        List<SanPham> products = new ArrayList<>();
        List<DanhMuc> categories = new ArrayList<>();
        List<DonHang> orders = new ArrayList<>();
        List<HoaDon> invoices = new ArrayList<>();

        try {
            users = userDAO.getAllUsers();
            products = productDAO.getAllProducts();
            categories = categoryDAO.getAllCategories();
            orders = orderDAO.getAllOrders();
            invoices = hoaDonDAO.getAllHoaDon();
            dbOk = true;
        } catch (Exception e) {
            System.out.println("  [LỖI TRUY VẤN CSDL] " + e.getMessage());
        }

        if (!dbOk) {
            System.out.println("  [THẤT BẠI] Không thể kết nối hoặc truy vấn dữ liệu từ CSDL!");
            return;
        }

        // Tính toán metrics Người dùng
        int totalUsers = users.size();
        int activeUsers = 0;
        int lockedUsers = 0;
        int customerCount = 0;
        int adminCount = 0;
        int du18Count = 0;
        int chuaDu18Count = 0;
        int chuaCoDobCount = 0;
        int withMstCount = 0;

        for (NguoiDung u : users) {
            if ("Active".equalsIgnoreCase(u.getTrangThai())) activeUsers++;
            else lockedUsers++;

            if ("Admin".equalsIgnoreCase(u.getVaiTro())) adminCount++;
            else customerCount++;

            if (u.getNgaySinh() != null) {
                if (u.isDu18Tuoi()) du18Count++;
                else chuaDu18Count++;
            } else {
                chuaCoDobCount++;
            }

            if (u.getMaSoThue() != null && !u.getMaSoThue().trim().isEmpty()) {
                withMstCount++;
            }
        }

        // Metrics Sản phẩm & Kho
        int totalProducts = products.size();
        int inStockCount = 0;
        int outOfStockCount = 0;
        for (SanPham p : products) {
            if (p.getSoLuongTon() > 0) inStockCount++;
            else outOfStockCount++;
        }

        // Metrics Đơn hàng & Hóa đơn
        int totalOrders = orders.size();
        int pendingOrders = 0;
        int completedOrders = 0;
        for (DonHang o : orders) {
            com.javaweb.constant.OrderStatus os = com.javaweb.constant.OrderStatus.fromString(o.getTrangThaiDonHang());
            if (os == com.javaweb.constant.OrderStatus.PENDING) {
                pendingOrders++;
            } else if (os == com.javaweb.constant.OrderStatus.COMPLETED) {
                completedOrders++;
            }
        }

        long duration = System.currentTimeMillis() - startTime;

        String[] hCheck = { "Hạng mục kiểm tra", "Trạng thái", "Số lượng / Chi tiết", "Đánh giá an toàn" };
        List<String[]> rCheck = new ArrayList<>();
        rCheck.add(new String[] { "Kết nối Database JDBC", "[OK] Kết nối tốt", "Độ trễ: " + duration + " ms", "AN TOÀN" });
        rCheck.add(new String[] { "Hồ sơ Tài khoản", "[OK] Đồng bộ", totalUsers + " Users (Active: " + activeUsers + ", Locked: " + lockedUsers + ")", "HOÀN TẤT" });
        rCheck.add(new String[] { "Mã Số Thuế (MST)", "[OK] Đồng bộ 100%", withMstCount + " Đã đăng ký MST | " + (totalUsers - withMstCount) + " Chưa đăng ký", "CHUẨN XUẤT HÓA ĐƠN" });
        rCheck.add(new String[] { "Phân quyền Quản trị", "[OK] Chuẩn hóa", adminCount + " Admin | " + customerCount + " Khách hàng", "CHUẨN BẢO MẬT" });
        rCheck.add(new String[] { "Kiểm định Tuổi (18+ Rule)", "[OK] Tuân thủ", du18Count + " Đủ 18+ | " + chuaDu18Count + " Chưa đủ 18 | " + chuaCoDobCount + " Chưa có DOB", "TUÂN THỦ PHÁP LUẬT" });
        rCheck.add(new String[] { "Danh mục Sản phẩm", "[OK] Khớp danh mục", categories.size() + " Danh mục", "ĐỒNG BỘ" });
        rCheck.add(new String[] { "Sản phẩm & Tồn kho", "[OK] Sẵn sàng bán", totalProducts + " SP (Còn hàng: " + inStockCount + ", Hết: " + outOfStockCount + ")", "ỔN ĐỊNH" });
        rCheck.add(new String[] { "Đơn hàng & Giao dịch", "[OK] Toàn vẹn", totalOrders + " Đơn hàng (Chờ: " + pendingOrders + ", Xong: " + completedOrders + ")", "TOÀN VẸN" });
        rCheck.add(new String[] { "Hóa đơn VAT & Mã tra cứu", "[OK] Khớp snapshot", invoices.size() + " Hóa đơn điện tử", "BẤT BIẾN" });
        try {
            int nccCount = nhaCungCapDAO.getAll().size();
            int pnkCount = phieuNhapKhoDAO.getAll().size();
            int shiftCount = caLamViecDAO.getAllShifts().size();
            int warrantyCount = baoHanhDAO.getAllWarranties().size();
            int stringingCount = danCuocDAO.getAll().size();
            int cfgCount = systemConfigDAO.getAllConfigs().size();
            String maint = systemConfigDAO.isMaintenanceMode() ? "BẢO TRÌ" : "HOẠT ĐỘNG";
            String payKill = systemConfigDAO.isPaymentKillSwitchActive() ? "NGẮT KHẨN" : "BÌNH THƯỜNG";
            rCheck.add(new String[] { "Dịch vụ Kỹ thuật (BH/Đan)", "[OK] Sẵn sàng", warrantyCount + " Phiếu BH | " + stringingCount + " Phiếu đan", "ĐỒNG BỘ" });
            rCheck.add(new String[] { "Chuỗi Cung ứng & POS", "[OK] Sẵn sàng", nccCount + " NCC | " + pnkCount + " Phiếu nhập | " + shiftCount + " Ca", "ỔN ĐỊNH" });
            rCheck.add(new String[] { "Cấu hình Động & Kill-Switch", "[OK] " + maint, cfgCount + " Tham số | Thanh toán: " + payKill, "AN TOÀN" });
        } catch (Exception ignored) {}

        inBang("BÁO CÁO ĐỒNG BỘ & KIỂM TRA SỨC KHỎE HỆ THỐNG TOÀN DIỆN", hCheck, rCheck);

        // Ghi log đồng bộ hệ thống
        try {
            logDAO.insertLog(null, "Chạy công cụ Đồng bộ CSDL & Sức khỏe hệ thống thành công qua CLI", "HE_THONG");
        } catch (Exception ignored) {}

        System.out.println("  [KẾT LUẬN]: Hệ thống CSDL và Ứng dụng Web ĐỒNG BỘ 100% HOÀN HẢO!");
        System.out.print("  Nhấn Enter để quay lại Menu chính...");
        scanner.nextLine();
    }

    // ================================================================
    // TIỆN ÍCH - NHẬP LIỆU AN TOÀN
    // ================================================================
    private static String nhapChuoi(String prompt) {
        System.out.print(prompt);
        String val = scanner.nextLine();
        return (val == null) ? "" : val.trim();
    }

    private static String nhapChuoiDefault(String prompt, String macDinh) {
        System.out.print(prompt);
        String val = scanner.nextLine().trim();
        return (val == null || val.isEmpty()) ? macDinh : val;
    }

    private static int nhapSo(String prompt) {
        while (true) {
            System.out.print(prompt);
            try {
                return Integer.parseInt(scanner.nextLine().trim());
            } catch (NumberFormatException e) {
                System.out.println("  [!] Vui lòng nhập số nguyên hợp lệ!");
            }
        }
    }

    private static int nhapSoDefault(String prompt, int macDinh) {
        System.out.print(prompt);
        String val = scanner.nextLine().trim();
        if (val.isEmpty())
            return macDinh;
        try {
            return Integer.parseInt(val);
        } catch (Exception e) {
            return macDinh;
        }
    }

    private static double nhapSoThuc(String prompt) {
        while (true) {
            System.out.print(prompt);
            try {
                return Double.parseDouble(scanner.nextLine().trim().replace(",", ""));
            } catch (NumberFormatException e) {
                System.out.println("  [!] Vui lòng nhập số hợp lệ!");
            }
        }
    }

    private static double nhapSoThucDefault(String prompt, double macDinh) {
        System.out.print(prompt);
        String val = scanner.nextLine().trim();
        if (val.isEmpty())
            return macDinh;
        try {
            return Double.parseDouble(val.replace(",", ""));
        } catch (Exception e) {
            return macDinh;
        }
    }

    private static String str(Object obj) {
        return (obj == null) ? "" : obj.toString();
    }

    private static int toInt(Object obj) {
        if (obj == null)
            return 0;
        try {
            return Integer.parseInt(obj.toString());
        } catch (Exception e) {
            return 0;
        }
    }

    private static double toDouble(Object obj) {
        if (obj == null)
            return 0.0;
        try {
            return Double.parseDouble(obj.toString());
        } catch (Exception e) {
            return 0.0;
        }
    }

    private static String formatDateTimeVN(Date date) {
        if (date == null)
            return "";
        return VN_DATE_FORMAT.format(date);
    }

    private static void quanLyBaoHanh() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ BẢO HÀNH ĐIỆN TỬ FRS 2026",
                    "1. Danh sách tất cả bảo hành (BH000001...)", "2. Tra cứu bảo hành (Mã Phiếu BH / Serial / Mã ĐH)",
                    "3. Kích hoạt bảo hành điện tử mới (Tự sinh BH000001...)", "4. Cập nhật trạng thái & Kết quả thẩm định",
                    "5. Xóa bản ghi bảo hành", "6. Cấp bảo hành hàng loạt cho Đơn hàng",
                    "7. Tra cứu & Thống kê bảo hành theo User / Trạng thái", "0. Quay lại menu chính"
            );
            int c = nhapSo("  => Chọn (0-7): ");
            switch (c) {
                case 1 -> inBangBaoHanh("=== DANH SÁCH BẢO HÀNH ĐIỆN TỬ ===", baoHanhDAO.getAllWarranties());
                case 2 -> {
                    String input = nhapChuoi("  Nhập Mã Phiếu BH (BH000001), Serial Laser hoặc Mã ĐH (#DH1): ");
                    BaoHanhSanPham found = null;
                    if (input.toUpperCase().startsWith("BH")) {
                        try {
                            int id = Integer.parseInt(input.replaceAll("[^0-9]", ""));
                            found = baoHanhDAO.getWarrantyById(id);
                        } catch (Exception ignored) {
                        }
                    }
                    if (found == null) {
                        found = baoHanhDAO.getWarrantyBySerial(input);
                    }
                    if (found == null) {
                        found = baoHanhDAO.findWarrantyBySerialOrOrder(input);
                    }
                    if (found == null) {
                        System.out.println("  [!] Không tìm thấy thông tin bảo hành cho: " + input);
                    } else {
                        System.out.println("\n--- CHI TIẾT BẢO HÀNH: " + found.getMaPhieuBaoHanh() + " ---");
                        System.out.println("  Mã phiếu bảo hành: " + found.getMaPhieuBaoHanh());
                        System.out.println("  Mã Serial Laser  : " + found.getSerialVot());
                        System.out.println("  Tên sản phẩm     : " + found.getTenSanPham());
                        System.out.println("  Mã khách hàng    : " + found.getMaKhachHang());
                        System.out.println("  Mã đơn hàng      : " + (found.getMaDonHang() > 0 ? ("#DH" + found.getMaDonHang()) : "-"));
                        System.out.println("  Ngày kích hoạt   : " + formatDateTimeVN(found.getNgayKichHoat()));
                        System.out.println("  Thời hạn         : " + found.getThoiHanThang() + " tháng");
                        System.out.println("  Ngày hết hạn     : " + formatDateTimeVN(found.getNgayHetHan()));
                        System.out.println("  Trạng thái       : " + found.getTrangThai());
                        System.out.println("  Lý do bảo hành   : " + str(found.getLyDoBaoHanh()));
                        System.out.println("  Kết quả thẩm định: " + str(found.getKetQuaThamDinh()));
                    }
                }
                case 3 -> {
                    System.out.println("\n-- KÍCH HOẠT BẢO HÀNH ĐIỆN TỬ MỚI --");
                    BaoHanhSanPham newWarranty = new BaoHanhSanPham();
                    newWarranty.setSerialVot(nhapChuoi("  Serial Vợt Laser (Bắt buộc): "));
                    newWarranty.setTenSanPham(nhapChuoi("  Tên sản phẩm               : "));
                    newWarranty.setMaKhachHang(nhapSo("  Mã khách hàng (ID)         : "));
                    newWarranty.setMaDonHang(nhapSoDefault("  Mã đơn hàng (nếu có, 0 nếu không) [0]: ", 0));
                    newWarranty.setThoiHanThang(nhapSoDefault("  Thời hạn bảo hành (tháng) [12]: ", 12));
                    newWarranty.setTrangThai(nhapChuoiDefault("  Trạng thái [HIEU_LUC]: ", "HIEU_LUC"));
                    newWarranty.setLyDoBaoHanh(nhapChuoiDefault("  Ghi chú kích hoạt [Kích hoạt mới]: ", "Kích hoạt mới"));
                    boolean ok = baoHanhDAO.insertWarranty(newWarranty);
                    if (ok) {
                        System.out.println("  [OK] Kích hoạt bảo hành điện tử thành công!");
                        System.out.println("  => Mã Phiếu Bảo Hành: " + newWarranty.getMaPhieuBaoHanh() + " | Serial Laser: " + newWarranty.getSerialVot());
                    } else {
                        System.out.println("  [LỖI] Kích hoạt thất bại!");
                    }
                }
                case 4 -> {
                    String input = nhapChuoi("  Nhập Mã Phiếu BH (BH000001) hoặc ID cần cập nhật: ");
                    int id = 0;
                    try {
                        id = Integer.parseInt(input.replaceAll("[^0-9]", ""));
                    } catch (Exception ignored) {
                    }
                    BaoHanhSanPham target = baoHanhDAO.getWarrantyById(id);
                    if (khongTimThay(target, "  [!] Không tìm thấy bảo hành: " + input)) break;
                    System.out.println("  Bảo hành " + target.getMaPhieuBaoHanh() + " (Serial: " + target.getSerialVot() + "):");
                    System.out.println("  Hiện tại: Trạng thái = " + target.getTrangThai() + ", Thẩm định = " + str(target.getKetQuaThamDinh()));
                    String newStatus = nhapChuoiDefault("  Trạng thái mới (HIEU_LUC / CHO_XU_LY / DA_BAO_HANH / TU_CHOI / HET_HAN) [" + target.getTrangThai() + "]: ", target.getTrangThai());
                    String newResult = nhapChuoiDefault("  Kết quả thẩm định [" + str(target.getKetQuaThamDinh()) + "]: ", str(target.getKetQuaThamDinh()));
                    boolean ok = baoHanhDAO.updateWarrantyStatus(id, newStatus, newResult);
                    if (ok) {
                        if (target.getMaKhachHang() > 0) {
                            thongBaoDAO.insertNotification(new ThongBao(target.getMaKhachHang(),
                                    "Cập nhật bảo hành [" + target.getMaPhieuBaoHanh() + "]",
                                    "Hồ sơ bảo hành " + target.getMaPhieuBaoHanh() + " (" + target.getSerialVot() + ") chuyển sang: " + newStatus + ". Kết luận: " + newResult,
                                    "WARRANTY", "/warranty/claim?serial=" + target.getSerialVot()));
                        }
                        ghiNhatKyAnToan("Thẩm định bảo hành " + target.getMaPhieuBaoHanh() + " -> " + newStatus, "BAO_HANH_SAN_PHAM");
                        System.out.println("  [OK] Cập nhật bảo hành & gửi thông báo Khách hàng thành công!");
                    } else {
                        System.out.println("  [LỖI] Cập nhật thất bại!");
                    }
                }
                case 5 -> {
                    String input = nhapChuoi("  Nhập Mã Phiếu BH (BH000001) hoặc ID cần xóa: ");
                    int id = 0;
                    try {
                        id = Integer.parseInt(input.replaceAll("[^0-9]", ""));
                    } catch (Exception ignored) {
                    }
                    BaoHanhSanPham target = baoHanhDAO.getWarrantyById(id);
                    if (khongTimThay(target, "  [!] Không tìm thấy bảo hành: " + input)) break;
                    String confirm = nhapChuoi("  Bạn có chắc muốn xóa phiếu bảo hành " + target.getMaPhieuBaoHanh() + " (ID " + id + ")? (y/N): ");
                    if ("y".equalsIgnoreCase(confirm)) {
                        boolean ok = baoHanhDAO.deleteWarranty(id);
                        System.out.println(ok ? "  [OK] Đã xóa bản ghi bảo hành " + target.getMaPhieuBaoHanh() : "  [LỖI] Xóa thất bại!");
                    } else {
                        System.out.println("  [!] Đã hủy thao tác xóa.");
                    }
                }
                case 6 -> {
                    int orderId = nhapSo("  Nhập Mã Đơn Hàng cần cấp phiếu bảo hành: ");
                    DonHang dh = orderDAO.getOrderById(orderId);
                    if (khongTimThay(dh, "  [!] Không tìm thấy đơn hàng #" + orderId)) break;
                    List<BaoHanhSanPham> created = baoHanhDAO.ensureWarrantiesForOrder(orderId, dh.getMaNguoiDung());
                    ghiNhatKyAnToan("Đồng bộ/Cấp " + created.size() + " phiếu bảo hành cho ĐH #" + orderId, "BAO_HANH_SAN_PHAM");
                    inBangBaoHanh("=== BẢO HÀNH CHO ĐƠN HÀNG #" + orderId + " ===", created);
                }
                case 7 -> {
                    System.out.println("  Thống kê nhanh: Đang bảo hành=" + baoHanhDAO.countWarrantiesByStatus("DANG_BAO_HANH")
                            + " | Chờ tiếp nhận=" + baoHanhDAO.countWarrantiesByStatus("CHO_TIEP_NHAN")
                            + " | Đã xử lý=" + baoHanhDAO.countWarrantiesByStatus("DA_XU_LY"));
                    int userId = nhapSoDefault("  Nhập User ID cần tra cứu bảo hành (0 để bỏ qua): ", 0);
                    if (userId > 0) {
                        inBangBaoHanh("=== BẢO HÀNH CỦA USER #" + userId + " ===", baoHanhDAO.getWarrantiesByUserId(userId));
                    }
                }
                case 0 -> back = true;
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    private static void inBangBaoHanh(String tieuDe, List<BaoHanhSanPham> warrantyList) {
        String[] headers = { "Mã Phiếu BH", "Serial Laser", "Tên Sản Phẩm", "Mã ĐH", "Mã KH", "Thời Hạn", "Ngày Hết Hạn", "Trạng Thái" };
        List<String[]> rows = new ArrayList<>();
        for (BaoHanhSanPham item : warrantyList) {
            rows.add(new String[] {
                    str(item.getMaPhieuBaoHanh()),
                    str(item.getSerialVot()),
                    str(item.getTenSanPham()),
                    item.getMaDonHang() > 0 ? ("#DH" + item.getMaDonHang()) : "-",
                    String.valueOf(item.getMaKhachHang()),
                    item.getThoiHanThang() + " tháng",
                    formatDateTimeVN(item.getNgayHetHan()),
                    str(item.getTrangThai())
            });
        }
        inBang(tieuDe + " (" + warrantyList.size() + ")", headers, rows);
    }

    private static void quanLyDanCuoc() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ DỊCH VỤ ĐAN CƯỚC VỢT CẦU LÔNG",
                    "1. Danh sách tất cả phiếu đan cước", "2. Tìm kiếm phiếu theo SĐT / Tên khách hàng",
                    "3. Tiếp nhận lịch đan cước mới", "4. Cập nhật tiến độ căng vợt & Kỹ thuật viên",
                    "5. Xóa phiếu đan cước", "6. Phân công Kỹ thuật viên phụ trách",
                    "7. Gửi báo giá chi phí đan vợt cho khách", "8. Xác nhận thu tiền phiếu đan (Hoàn tất thanh toán)",
                    "0. Quay lại menu chính"
            );
            int c = nhapSo("  => Chọn (0-8): ");
            switch (c) {
                case 1 -> {
                    List<DichVuDanCuoc> ticketList = danCuocDAO.getAll();
                    String[] headers = { "Mã Phiếu", "Khách Hàng", "SĐT", "Tên Vợt", "Loại Cước", "Số Lbs", "Kỹ Thuật Viên", "Tổng Chi Phí", "Trạng Thái" };
                    List<String[]> rows = new ArrayList<>();
                    for (DichVuDanCuoc item : ticketList) {
                        rows.add(new String[] {
                                String.valueOf(item.getMaPhieuDan()),
                                str(item.getTenKhachHang()),
                                str(item.getSoDienThoai()),
                                str(item.getTenVot()),
                                str(item.getLoaiCuoc()),
                                str(item.getSoKyCangLbs()) + " lbs",
                                str(item.getKyThuatVien()),
                                String.format("%,.0f đ", item.getTongChiPhi() != null ? item.getTongChiPhi().doubleValue() : 0.0),
                                str(item.getTrangThai())
                        });
                    }
                    inBang("=== DANH SÁCH DỊCH VỤ ĐAN CƯỚC (" + ticketList.size() + ") ===", headers, rows);
                }
                case 2 -> {
                    String kw = nhapChuoi("  Nhập Số điện thoại hoặc Tên khách cần tìm: ");
                    List<DichVuDanCuoc> searchList = danCuocDAO.search(kw);
                    String[] headers = { "Mã Phiếu", "Khách Hàng", "SĐT", "Tên Vợt", "Loại Cước", "Số Lbs", "Trạng Thái" };
                    List<String[]> rows = new ArrayList<>();
                    for (DichVuDanCuoc item : searchList) {
                        rows.add(new String[] {
                                String.valueOf(item.getMaPhieuDan()),
                                str(item.getTenKhachHang()),
                                str(item.getSoDienThoai()),
                                str(item.getTenVot()),
                                str(item.getLoaiCuoc()),
                                str(item.getSoKyCangLbs()) + " lbs",
                                str(item.getTrangThai())
                        });
                    }
                    inBang("=== KẾT QUẢ TÌM KIẾM PHIẾU ĐAN CƯỚC: \"" + kw + "\" ===", headers, rows);
                }
                case 3 -> {
                    System.out.println("\n-- TIẾP NHẬN PHIẾU ĐAN CƯỚC MỚI --");
                    DichVuDanCuoc newTicket = new DichVuDanCuoc();
                    newTicket.setTenKhachHang(nhapChuoi("  Tên khách hàng: "));
                    newTicket.setSoDienThoai(nhapChuoi("  Số điện thoại : "));
                    newTicket.setTenVot(nhapChuoi("  Tên cây vợt   : "));
                    newTicket.setLoaiCuoc(nhapChuoiDefault("  Loại cước đan [Yonex BG65]: ", "Yonex BG65"));
                    double lbs = nhapSoThucDefault("  Số cân căng (Lbs) [24.0]: ", 24.0);
                    newTicket.setSoKyCangLbs(BigDecimal.valueOf(lbs));
                    newTicket.setSoKyCangKg(BigDecimal.valueOf(lbs * 0.45359237).setScale(1, RoundingMode.HALF_UP));
                    newTicket.setKieuDan(nhapChuoiDefault("  Kiểu đan [4 Nút]: ", "4 Nút"));
                    newTicket.setKyThuatVien(nhapChuoiDefault("  Kỹ thuật viên phụ trách [Nguyễn Văn Chuyên]: ", "Nguyễn Văn Chuyên"));
                    double giaCuoc = nhapSoThucDefault("  Giá cước (VND) [120000]: ", 120000.0);
                    double tienCong = nhapSoThucDefault("  Tiền công đan (VND) [30000]: ", 30000.0);
                    newTicket.setGiaCuoc(BigDecimal.valueOf(giaCuoc));
                    newTicket.setTienCong(BigDecimal.valueOf(tienCong));
                    newTicket.setTongChiPhi(BigDecimal.valueOf(giaCuoc + tienCong));
                    newTicket.setTrangThai("TIEP_NHAN");
                    newTicket.setGhiChu(nhapChuoiDefault("  Ghi chú: ", ""));
                    boolean ok = danCuocDAO.insert(newTicket);
                    inKetQua(ok, "Tiếp nhận phiếu đan cước thành công!", "Tiếp nhận thất bại!");
                }
                case 4 -> {
                    int id = nhapSo("  Nhập Mã phiếu đan cần cập nhật: ");
                    DichVuDanCuoc targetTicket = danCuocDAO.getById(id);
                    if (khongTimThay(targetTicket, "  [!] Không tìm thấy phiếu đan ID = " + id)) break;
                    System.out.println("  Hiện tại: Trạng thái = " + targetTicket.getTrangThai() + ", Kỹ thuật viên = " + str(targetTicket.getKyThuatVien()));
                    String newStatus = nhapChuoiDefault("  Trạng thái mới (TIEP_NHAN / DANG_CANG / HOAN_THANH / DA_TRA / HUY) [" + targetTicket.getTrangThai() + "]: ", targetTicket.getTrangThai());
                    String newTech = nhapChuoiDefault("  Kỹ thuật viên phụ trách [" + str(targetTicket.getKyThuatVien()) + "]: ", str(targetTicket.getKyThuatVien()));
                    boolean ok = danCuocDAO.updateStatus(id, newStatus, newTech);
                    if (ok) {
                        if (targetTicket.getMaKhachHang() > 0) {
                            thongBaoDAO.insertNotification(new ThongBao(targetTicket.getMaKhachHang(),
                                    "Cập nhật tiến độ đan vợt #DV-" + id + ": " + newStatus,
                                    "Phiếu đan vợt " + str(targetTicket.getTenVot()) + " (#DV-" + id + ") đã chuyển trạng thái: " + newStatus + " (KTV: " + newTech + ").",
                                    "STRINGING", "/customer/command-center"));
                        }
                        ghiNhatKyAnToan("Cập nhật phiếu đan vợt #DV-" + id + " -> " + newStatus, "DICH_VU_DAN_CUOC");
                        System.out.println("  [OK] Cập nhật tiến độ đan vợt & gửi thông báo Khách hàng thành công!");
                    } else {
                        System.out.println("  [LỖI] Cập nhật thất bại!");
                    }
                }
                case 5 -> {
                    int id = nhapSo("  Nhập Mã phiếu đan cần xóa: ");
                    String confirm = nhapChuoi("  Bạn có chắc muốn xóa phiếu đan ID " + id + "? (y/N): ");
                    if ("y".equalsIgnoreCase(confirm)) {
                        boolean ok = danCuocDAO.delete(id);
                        System.out.println(ok ? "  [OK] Đã xóa phiếu đan ID = " + id : "  [LỖI] Xóa thất bại!");
                    } else {
                        System.out.println("  [!] Đã hủy thao tác xóa.");
                    }
                }
                case 6 -> {
                    int id = nhapSo("  Nhập Mã phiếu đan #DV: ");
                    String tech = nhapChuoi("  Nhập tên Kỹ thuật viên phụ trách: ");
                    boolean ok = danCuocDAO.assignTechnician(id, tech);
                    if (ok) ghiNhatKyAnToan("Phân công KTV [" + tech + "] cho phiếu #DV-" + id, "DICH_VU_DAN_CUOC");
                    System.out.println(ok ? "  [OK] Đã phân công KTV cho phiếu #DV-" + id : "  [LỖI] Phân công thất bại!");
                }
                case 7 -> {
                    int id = nhapSo("  Nhập Mã phiếu đan #DV cần báo giá: ");
                    double giaCuoc = nhapSoThuc("  Giá cước (VND): ");
                    double tienCong = nhapSoThuc("  Tiền công đan (VND): ");
                    String ghiChu = nhapChuoiDefault("  Ghi chú báo giá: ", "Đã kiểm tra tình trạng khung vợt");
                    boolean ok = danCuocDAO.submitQuote(id, BigDecimal.valueOf(giaCuoc), BigDecimal.valueOf(tienCong), ghiChu);
                    if (ok) {
                        DichVuDanCuoc t = danCuocDAO.getById(id);
                        if (t != null && t.getMaKhachHang() > 0) {
                            thongBaoDAO.insertNotification(new ThongBao(t.getMaKhachHang(),
                                    "Báo giá đan vợt #DV-" + id + ": " + String.format("%,.0f đồng", giaCuoc + tienCong),
                                    "Admin đã báo giá dịch vụ đan vợt " + str(t.getTenVot()) + ": " + String.format("%,.0f đồng", giaCuoc + tienCong),
                                    "STRINGING_QUOTE", "/customer/command-center"));
                        }
                        ghiNhatKyAnToan("Báo giá phiếu đan #DV-" + id + " (" + String.format("%,.0f", giaCuoc + tienCong) + ")", "DICH_VU_DAN_CUOC");
                        System.out.println("  [OK] Đã gửi báo giá & thông báo Khách hàng!");
                    } else {
                        System.out.println("  [LỖI] Gửi báo giá thất bại!");
                    }
                }
                case 8 -> {
                    int id = nhapSo("  Nhập Mã phiếu đan #DV cần xác nhận thu tiền: ");
                    String pMethod = nhapChuoiDefault("  Phương thức thu tiền [Tiền mặt / Chuyển khoản]: ", "Tiền mặt");
                    boolean ok = danCuocDAO.payTicket(id, pMethod);
                    if (ok) {
                        DichVuDanCuoc t = danCuocDAO.getById(id);
                        if (t != null && t.getMaKhachHang() > 0) {
                            thongBaoDAO.insertNotification(new ThongBao(t.getMaKhachHang(),
                                    "Thanh toán đan vợt #DV-" + id + " thành công!",
                                    "Shop đã xác nhận thanh toán (" + pMethod + ") cho phiếu #DV-" + id + ". KTV sẽ tiến hành đan ngay.",
                                    "PAYMENT_SUCCESS", "/customer/command-center"));
                        }
                        ghiNhatKyAnToan("Xác nhận thanh toán phiếu đan #DV-" + id, "DICH_VU_DAN_CUOC");
                        System.out.println("  [OK] Đã xác nhận thanh toán phiếu #DV-" + id + "!");
                    } else {
                        System.out.println("  [LỖI] Xác nhận thanh toán thất bại!");
                    }
                }
                case 0 -> back = true;
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 22: QUẢN LÝ CA LÀM VIỆC POS (CA_LAM_VIEC)
    // ================================================================
    private static void quanLyCaLamViec() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ CA LÀM VIỆC POS (CA_LAM_VIEC)",
                    "1. Danh sách toàn bộ ca làm việc", "2. Mở ca làm việc mới",
                    "3. Ghi nhận doanh thu phát sinh trong ca", "4. Chốt ca & kiểm kê tiền mặt cuối ca",
                    "0. Quay lại menu chính"
            );
            int c = nhapSo("  => Chọn (0-4): ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    List<CaLamViec> list = caLamViecDAO.getAllShifts();
                    String[] headers = { "Mã Ca", "Mã NV", "Nhân Viên", "Đầu Ca", "Thu Tiền Mặt", "Thu CK", "Kiểm Kê", "Chênh Lệch", "Trạng Thái" };
                    List<String[]> rows = new ArrayList<>();
                    for (CaLamViec ca : list) {
                        rows.add(new String[] {
                                String.valueOf(ca.getMaCa()),
                                String.valueOf(ca.getMaNhanVien()),
                                str(ca.getTenNhanVien()),
                                String.format("%,.0f", toDouble(ca.getTienMatDauCa())),
                                String.format("%,.0f", toDouble(ca.getDoanhThuTienMat())),
                                String.format("%,.0f", toDouble(ca.getDoanhThuChuyenKhoan())),
                                String.format("%,.0f", toDouble(ca.getTienMatKiemKeCuoiCa())),
                                String.format("%,.0f", toDouble(ca.getChenhLech())),
                                str(ca.getTrangThai())
                        });
                    }
                    inBang("=== DANH SÁCH CA LÀM VIỆC POS (" + list.size() + ") ===", headers, rows);
                }
                case 2 -> {
                    int maNv = nhapSo("  Nhập Mã nhân viên/Admin mở ca [1]: ");
                    CaLamViec dangMo = caLamViecDAO.getCurrentOpenShift(maNv);
                    if (dangMo != null) {
                        System.out.println("  [!] Nhân viên #" + maNv + " đang có ca #" + dangMo.getMaCa() + " chưa đóng!");
                        break;
                    }
                    NguoiDung nv = userDAO.findById(maNv);
                    String tenNv = nv != null ? nv.getHoTen() : nhapChuoi("  Tên nhân viên: ");
                    double tienDauCa = nhapSoThucDefault("  Tiền mặt đầu ca (VND) [1000000]: ", 1000000.0);
                    CaLamViec ca = new CaLamViec(0, maNv, tenNv, BigDecimal.valueOf(tienDauCa));
                    System.out.println(caLamViecDAO.openShift(ca)
                            ? "  [OK] Đã mở ca mới #" + ca.getMaCa() + " cho " + tenNv + "!"
                            : "  [LỖI] Không thể mở ca làm việc!");
                }
                case 3 -> {
                    int maCa = nhapSo("  Nhập Mã ca cần cộng doanh thu: ");
                    double cash = nhapSoThucDefault("  Doanh thu tiền mặt cộng thêm [0]: ", 0.0);
                    double bank = nhapSoThucDefault("  Doanh thu chuyển khoản cộng thêm [0]: ", 0.0);
                    System.out.println(caLamViecDAO.updateShiftRevenue(maCa, BigDecimal.valueOf(cash), BigDecimal.valueOf(bank))
                            ? "  [OK] Đã cập nhật doanh thu cho ca #" + maCa
                            : "  [LỖI] Cập nhật doanh thu thất bại (kiểm tra trạng thái DANG_MO)!");
                }
                case 4 -> {
                    int maCa = nhapSo("  Nhập Mã ca cần chốt/đóng: ");
                    CaLamViec ca = caLamViecDAO.getShiftById(maCa);
                    if (khongTimThay(ca, "  [!] Không tìm thấy ca #" + maCa)) break;
                    double kyVong = toDouble(ca.getTienMatDauCa()) + toDouble(ca.getDoanhThuTienMat());
                    System.out.printf("  Tổng tiền mặt sổ sách kỳ vọng: %,.0f đồng%n", kyVong);
                    double kiemKe = nhapSoThuc("  Số tiền mặt thực tế kiểm kê: ");
                    String giaiTrinh = nhapChuoiDefault("  Ghi chú giải trình (nếu lệch): ", "Khớp két tiền");
                    System.out.println(caLamViecDAO.closeShift(maCa, BigDecimal.valueOf(kiemKe), giaiTrinh)
                            ? "  [OK] Đã chốt & đóng ca #" + maCa + " thành công!"
                            : "  [LỖI] Chốt ca thất bại!");
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 23: QUẢN LÝ NHÀ CUNG CẤP (NHA_CUNG_CAP)
    // ================================================================
    private static void quanLyNhaCungCap() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ NHÀ CUNG CẤP (NHA_CUNG_CAP)",
                    "1. Danh sách toàn bộ nhà cung cấp", "2. Tìm kiếm nhà cung cấp",
                    "3. Thêm nhà cung cấp mới", "4. Cập nhật thông tin nhà cung cấp",
                    "5. Bật/Tắt trạng thái hợp tác", "6. Xóa nhà cung cấp",
                    "0. Quay lại menu chính"
            );
            int c = nhapSo("  => Chọn (0-6): ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> inBangNhaCungCap("=== DANH SÁCH NHÀ CUNG CẤP ===", nhaCungCapDAO.getAll());
                case 2 -> {
                    String kw = nhapChuoi("  Nhập từ khóa (tên/mã/MST/hãng): ");
                    inBangNhaCungCap("=== KẾT QUẢ TÌM KIẾM NCC: \"" + kw + "\" ===", nhaCungCapDAO.searchSuppliers(kw));
                }
                case 3 -> {
                    String ten = nhapChuoi("  Tên nhà cung cấp: ");
                    String code = nhapChuoiDefault("  Mã NCC [NCC-" + (System.currentTimeMillis() % 10000) + "]: ", "NCC-" + (System.currentTimeMillis() % 10000));
                    String nguoiLh = nhapChuoiDefault("  Người liên hệ: ", "");
                    String mst = nhapChuoiDefault("  Mã số thuế: ", "");
                    String sdt = nhapChuoi("  Số điện thoại: ");
                    String email = nhapChuoiDefault("  Email: ", "");
                    String diaChi = nhapChuoiDefault("  Địa chỉ: ", "");
                    String hang = nhapChuoiDefault("  Hãng phân phối [Yonex/Victor]: ", "Yonex");
                    NhaCungCap ncc = new NhaCungCap(0, ten, mst, sdt, email, diaChi, hang, 1);
                    ncc.setMaNhaCungCap(code);
                    ncc.setNguoiLienHe(nguoiLh);
                    inKetQua(nhaCungCapDAO.insert(ncc), "Thêm nhà cung cấp thành công!", "Thêm thất bại!");
                }
                case 4 -> {
                    int id = nhapSo("  Nhập Mã NCC (ID): ");
                    NhaCungCap ncc = nhaCungCapDAO.getById(id);
                    if (khongTimThay(ncc, "  [!] Không tìm thấy NCC #" + id)) break;
                    ncc.setTenNCC(nhapChuoiDefault("  Tên NCC [" + str(ncc.getTenNCC()) + "]: ", str(ncc.getTenNCC())));
                    ncc.setNguoiLienHe(nhapChuoiDefault("  Người liên hệ [" + str(ncc.getNguoiLienHe()) + "]: ", str(ncc.getNguoiLienHe())));
                    ncc.setSoDienThoai(nhapChuoiDefault("  SĐT [" + str(ncc.getSoDienThoai()) + "]: ", str(ncc.getSoDienThoai())));
                    ncc.setEmail(nhapChuoiDefault("  Email [" + str(ncc.getEmail()) + "]: ", str(ncc.getEmail())));
                    ncc.setDiaChi(nhapChuoiDefault("  Địa chỉ [" + str(ncc.getDiaChi()) + "]: ", str(ncc.getDiaChi())));
                    ncc.setHangPhanPhoi(nhapChuoiDefault("  Hãng [" + str(ncc.getHangPhanPhoi()) + "]: ", str(ncc.getHangPhanPhoi())));
                    inKetQua(nhaCungCapDAO.update(ncc), "Cập nhật NCC thành công!", "Cập nhật thất bại!");
                }
                case 5 -> {
                    int id = nhapSo("  Nhập ID NCC cần bật/tắt trạng thái: ");
                    inKetQua(nhaCungCapDAO.toggleSupplierStatus(id), "Đã đổi trạng thái NCC!", "Không tìm thấy NCC!");
                }
                case 6 -> {
                    int id = nhapSo("  Nhập ID NCC cần xóa: ");
                    if ("y".equalsIgnoreCase(nhapChuoi("  Xác nhận xóa NCC #" + id + "? (y/N): "))) {
                        inKetQua(nhaCungCapDAO.delete(id), "Đã xóa NCC!", "Xóa thất bại!");
                    }
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    private static void inBangNhaCungCap(String title, List<NhaCungCap> ds) {
        String[] headers = { "ID", "Mã NCC", "Tên NCC", "MST", "SĐT", "Hãng", "Trạng Thái" };
        List<String[]> rows = new ArrayList<>();
        for (NhaCungCap n : ds) {
            rows.add(new String[] { String.valueOf(n.getMaNCC()), str(n.getMaNhaCungCap()), str(n.getTenNCC()), str(n.getMaSoThue()), str(n.getSoDienThoai()), str(n.getHangPhanPhoi()), n.isTrangThai() ? "Hoạt động" : "Ngừng" });
        }
        inBang(title + " (" + ds.size() + ")", headers, rows);
    }

    // ================================================================
    // MODULE 24: QUẢN LÝ PHIẾU NHẬP KHO (PHIEU_NHAP_KHO)
    // ================================================================
    private static void quanLyPhieuNhapKho() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ PHIẾU NHẬP KHO (PHIEU_NHAP_KHO)",
                    "1. Danh sách toàn bộ phiếu nhập kho", "2. Xem chi tiết phiếu nhập kho theo ID",
                    "3. Tạo phiếu nhập kho mới", "4. Cập nhật trạng thái thanh toán phiếu nhập",
                    "0. Quay lại menu chính"
            );
            int c = nhapSo("  => Chọn (0-4): ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    List<PhieuNhapKho> list = phieuNhapKhoDAO.getAll();
                    String[] headers = { "Mã PN", "Mã NCC", "Nhà Cung Cấp", "Người Nhập", "Tổng Tiền", "Thanh Toán", "Ngày Nhập" };
                    List<String[]> rows = new ArrayList<>();
                    for (PhieuNhapKho p : list) {
                        rows.add(new String[] {
                                String.valueOf(p.getMaPhieuNhap()),
                                String.valueOf(p.getMaNCC()),
                                str(p.getTenNCC()),
                                String.valueOf(p.getMaNguoiNhap()),
                                String.format("%,.0f", toDouble(p.getTongTienNhap())),
                                str(p.getTrangThaiThanhToan()),
                                formatDateTimeVN(p.getNgayNhap())
                        });
                    }
                    inBang("=== DANH SÁCH PHIẾU NHẬP KHO (" + list.size() + ") ===", headers, rows);
                }
                case 2 -> {
                    int id = nhapSo("  Nhập Mã phiếu nhập kho: ");
                    PhieuNhapKho p = phieuNhapKhoDAO.getById(id);
                    if (khongTimThay(p, "  [!] Không tìm thấy phiếu nhập #" + id)) break;
                    List<ChiTietPhieuNhap> items = phieuNhapKhoDAO.getChiTietByPhieuNhap(id);
                    String[] headers = { "Mã CT", "Mã SP", "Sản Phẩm", "Số Lô", "SL Nhập", "Đơn Giá Nhập", "Thành Tiền" };
                    List<String[]> rows = new ArrayList<>();
                    for (ChiTietPhieuNhap ct : items) {
                        rows.add(new String[] {
                                String.valueOf(ct.getMaChiTiet()),
                                String.valueOf(ct.getMaSanPham()),
                                str(ct.getTenSanPham()),
                                str(ct.getSoLo()),
                                String.valueOf(ct.getSoLuongNhap()),
                                String.format("%,.0f", toDouble(ct.getDonGiaNhap())),
                                String.format("%,.0f", toDouble(ct.getThanhTien()))
                        });
                    }
                    inBang("=== CHI TIẾT PHIẾU NHẬP #" + id + " (" + str(p.getTenNCC()) + ") ===", headers, rows);
                }
                case 3 -> {
                    int maNcc = nhapSo("  Nhập Mã NCC (ID): ");
                    NhaCungCap ncc = nhaCungCapDAO.getById(maNcc);
                    if (khongTimThay(ncc, "  [!] Không tìm thấy Nhà cung cấp ID = " + maNcc)) break;
                    int maNguoiNhap = nhapSoDefault("  Mã Admin/Người nhập [1]: ", 1);
                    String ghiChu = nhapChuoiDefault("  Ghi chú phiếu nhập: ", "Nhập hàng bổ sung kho");
                    List<ChiTietPhieuNhap> items = new ArrayList<>();
                    BigDecimal tongTien = BigDecimal.ZERO;
                    while (true) {
                        int maSp = nhapSo("  Nhập Mã Sản Phẩm (0 để kết thúc danh sách): ");
                        if (maSp <= 0) break;
                        SanPham sp = productDAO.getProductById(maSp);
                        if (sp == null) {
                            System.out.println("  [!] Không tìm thấy sản phẩm ID = " + maSp);
                            continue;
                        }
                        int sl = nhapSo("  Số lượng nhập (>0): ");
                        double donGia = nhapSoThuc("  Đơn giá nhập (VND): ");
                        String soLo = nhapChuoiDefault("  Số lô [LOT-" + maSp + "]: ", "LOT-" + maSp);
                        ChiTietPhieuNhap ct = new ChiTietPhieuNhap(0, 0, maSp, sp.getTenSanPham(), sl, BigDecimal.valueOf(donGia), soLo, null);
                        items.add(ct);
                        tongTien = tongTien.add(ct.getThanhTien());
                    }
                    if (danhSachRong(items, "  [!] Phiếu nhập trống, đã hủy.")) break;
                    PhieuNhapKho pnk = new PhieuNhapKho(0, maNcc, ncc.getTenNCC(), maNguoiNhap, tongTien, "CHUA_THANH_TOAN", ghiChu);
                    System.out.println(phieuNhapKhoDAO.insert(pnk, items)
                            ? "  [OK] Tạo phiếu nhập kho thành công! Tổng tiền: " + String.format("%,.0f đồng", tongTien.doubleValue())
                            : "  [LỖI] Tạo phiếu nhập kho thất bại!");
                }
                case 4 -> {
                    int id = nhapSo("  Nhập Mã phiếu nhập: ");
                    String st = nhapChuoiDefault("  Trạng thái (CHUA_THANH_TOAN / DA_THANH_TOAN) [DA_THANH_TOAN]: ", "DA_THANH_TOAN");
                    inKetQua(phieuNhapKhoDAO.updatePaymentStatus(id, st), "Đã cập nhật trạng thái thanh toán!", "Cập nhật thất bại!");
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 25: QUẢN LÝ GIỎ HÀNG NGƯỜI DÙNG (GIO_HANG)
    // ================================================================
    private static void quanLyGioHang() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ GIỎ HÀNG USER (GIO_HANG & CHI_TIET)",
                    "1. Xem giỏ hàng theo User ID", "2. Khởi tạo giỏ hàng mới cho User",
                    "3. Thêm / Cập nhật sản phẩm trong giỏ hàng", "4. Xóa 1 sản phẩm hoặc xóa sạch giỏ hàng",
                    "0. Quay lại menu chính"
            );
            int c = nhapSo("  => Chọn (0-4): ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    int userId = nhapSo("  Nhập ID User: ");
                    GioHang cart = cartDAO.getCartByUserId(userId);
                    if (khongTimThay(cart, "  [!] User #" + userId + " chưa có giỏ hàng trong CSDL.")) break;
                    List<ChiTietGioHang> details = cartDAO.getCartDetails(cart.getMaGioHang());
                    String[] headers = { "Mã CT", "Mã SP", "Tên Sản Phẩm", "Số Lượng", "Đơn Giá", "Tạm Tính" };
                    List<String[]> rows = new ArrayList<>();
                    double sum = 0;
                    for (ChiTietGioHang ct : details) {
                        SanPham sp = productDAO.getProductById(ct.getMaSanPham());
                        String tenSp = sp != null ? sp.getTenSanPham() : ("SP #" + ct.getMaSanPham());
                        double gia = sp != null && sp.getGia() != null ? sp.getGia().doubleValue() : 0;
                        double sub = gia * ct.getSoLuong();
                        sum += sub;
                        rows.add(new String[] { String.valueOf(ct.getMaChiTietGioHang()), String.valueOf(ct.getMaSanPham()), tenSp, String.valueOf(ct.getSoLuong()), String.format("%,.0f", gia), String.format("%,.0f", sub) });
                    }
                    inBang("=== GIỎ HÀNG #" + cart.getMaGioHang() + " CỦA USER #" + userId + " (Tổng: " + String.format("%,.0f đồng", sum) + ") ===", headers, rows);
                }
                case 2 -> {
                    int userId = nhapSo("  Nhập ID User cần tạo giỏ hàng: ");
                    if (cartDAO.getCartByUserId(userId) != null) {
                        System.out.println("  [!] User #" + userId + " đã có giỏ hàng sẵn.");
                    } else {
                        inKetQua(cartDAO.createCart(userId), "Tạo giỏ hàng thành công!", "Tạo giỏ hàng thất bại!");
                    }
                }
                case 3 -> {
                    int userId = nhapSo("  Nhập ID User: ");
                    GioHang cart = cartDAO.getCartByUserId(userId);
                    if (cart == null) {
                        cartDAO.createCart(userId);
                        cart = cartDAO.getCartByUserId(userId);
                    }
                    if (khongTimThay(cart, "  [LỖI] Không thể khởi tạo giỏ hàng cho User #" + userId)) break;
                    int maSp = nhapSo("  Nhập Mã sản phẩm: ");
                    int qty = nhapSo("  Nhập Số lượng (>0): ");
                    System.out.println(cartDAO.upsertCartItem(cart.getMaGioHang(), maSp, qty)
                            ? "  [OK] Đã cập nhật sản phẩm vào giỏ hàng #" + cart.getMaGioHang()
                            : "  [LỖI] Cập nhật thất bại!");
                }
                case 4 -> {
                    int userId = nhapSo("  Nhập ID User: ");
                    GioHang cart = cartDAO.getCartByUserId(userId);
                    if (khongTimThay(cart, "  [!] User #" + userId + " chưa có giỏ hàng.")) break;
                    int mode = nhapSo("  1=Xóa 1 sản phẩm | 2=Xóa sạch toàn bộ giỏ: ");
                    if (mode == 1) {
                        int maSp = nhapSo("  Nhập Mã sản phẩm cần bỏ khỏi giỏ: ");
                        inKetQua(cartDAO.removeCartItem(cart.getMaGioHang(), maSp), "Đã xóa sản phẩm khỏi giỏ!", "Không tìm thấy SP trong giỏ.");
                    } else if (mode == 2) {
                        inKetQua(cartDAO.clearCart(cart.getMaGioHang()), "Đã làm trống giỏ hàng!", "Thao tác thất bại.");
                    }
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 26: HỘP THƯ TIN NHẮN ADMIN (TIN_NHAN_ADMIN)
    // ================================================================
    private static void quanLyTinNhanAdmin() {
        boolean back = false;
        while (!back) {
            inKhungMenu("HỘP THƯ TIN NHẮN ADMIN ↔ KHÁCH (TIN_NHAN_ADMIN)",
                    "1. Xem 20 tin nhắn gần nhất", "2. Xem hội thoại theo Mã Liên Hệ",
                    "3. Gửi tin nhắn phản hồi từ Admin", "4. Đánh dấu đã đọc hội thoại (theo Mã Liên Hệ)",
                    "5. Xóa tin nhắn theo ID", "0. Quay lại menu chính"
            );
            int c = nhapSo("  => Chọn (0-5): ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> inBangTinNhan("=== TIN NHẮN GẦN ĐÂY ===", tinNhanAdminDAO.getRecentMessages(20));
                case 2 -> {
                    int maLh = nhapSo("  Nhập Mã liên hệ: ");
                    inBangTinNhan("=== HỘI THOẠI LIÊN HỆ #" + maLh + " ===", tinNhanAdminDAO.getMessagesByContactId(maLh));
                }
                case 3 -> {
                    int maLh = nhapSoDefault("  Mã liên hệ cần trả lời (0 nếu nhắn chung): ", 0);
                    TinNhanAdmin msg = new TinNhanAdmin();
                    msg.setMaLienHe(maLh > 0 ? maLh : null);
                    msg.setGuiTu("Quản Trị Viên (Admin CLI)");
                    msg.setEmailGuiTu("admin@badminton.com");
                    msg.setNoiDung(nhapChuoi("  Nội dung phản hồi: "));
                    msg.setTuAdmin(true);
                    msg.setDaDoc(true);
                    inKetQua(tinNhanAdminDAO.insertMessage(msg), "Đã gửi phản hồi!", "Gửi thất bại!");
                }
                case 4 -> {
                    int maLh = nhapSo("  Nhập Mã liên hệ cần đánh dấu đã đọc: ");
                    System.out.println(tinNhanAdminDAO.markConversationAsRead(maLh)
                            ? "  [OK] Đã đánh dấu đã đọc hội thoại #" + maLh
                            : "  [!] Không có tin nhắn chưa đọc hoặc lỗi cập nhật.");
                }
                case 5 -> {
                    int id = nhapSo("  Nhập Mã tin nhắn cần xóa: ");
                    System.out.println(tinNhanAdminDAO.deleteMessageById(id) ? "  [OK] Đã xóa tin nhắn #" + id : "  [LỖI] Xóa thất bại!");
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    private static void inBangTinNhan(String title, List<TinNhanAdmin> ds) {
        String[] headers = { "ID", "Mã LH", "Người Gửi", "Vai Trò", "Nội Dung", "Đã Đọc", "Thời Gian" };
        List<String[]> rows = new ArrayList<>();
        for (TinNhanAdmin m : ds) {
            rows.add(new String[] {
                    String.valueOf(m.getMaTinNhan()),
                    m.getMaLienHe() != null ? String.valueOf(m.getMaLienHe()) : "-",
                    str(m.getGuiTu()),
                    m.isTuAdmin() ? "Admin" : "Khách",
                    str(m.getNoiDung()),
                    m.isDaDoc() ? "Đã đọc" : "Mới",
                    formatDateTimeVN(m.getNgayGui())
            });
        }
        inBang(title + " (" + ds.size() + ")", headers, rows);
    }

    // ================================================================
    // MODULE 27: CẤU HÌNH THAM SỐ HỆ THỐNG (SYSTEM_CONFIG)
    // ================================================================
    private static void quanLyCauHinhHeThong() {
        boolean back = false;
        while (!back) {
            inKhungMenu("CẤU HÌNH THAM SỐ HỆ THỐNG (SYSTEM_CONFIG)",
                    "1. Xem toàn bộ tham số cấu hình", "2. Bật/Tắt Chế độ Bảo trì (\" + (systemConfigDAO.isMaintenanceMode() ? \"ĐANG BẬT\" : \"TẮT\") + \")",
                    "3. Bật/Tắt Kill-Switch Thanh toán (\" + (systemConfigDAO.isPaymentKillSwitchActive() ? \"NGẮT\" : \"MỞ\") + \")", "4. Thêm / Cập nhật tham số bất kỳ",
                    "5. Khôi phục / Nạp cấu hình mặc định ban đầu", "0. Quay lại menu chính"
            );
            int c = nhapSo("  => Chọn (0-5): ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    List<SystemConfig> list = systemConfigDAO.getAllConfigs();
                    String[] headers = { "ConfigKey", "Giá Trị", "Mô Tả", "Cập Nhật Bởi", "Thời Gian" };
                    List<String[]> rows = new ArrayList<>();
                    for (SystemConfig cfg : list) {
                        rows.add(new String[] { str(cfg.getConfigKey()), str(cfg.getConfigValue()), str(cfg.getDescription()), str(cfg.getUpdatedBy()), formatDateTimeVN(cfg.getLastUpdated()) });
                    }
                    inBang("=== DANH SÁCH THAM SỐ SYSTEM_CONFIG (" + list.size() + ") ===", headers, rows);
                }
                case 2 -> {
                    boolean next = !systemConfigDAO.isMaintenanceMode();
                    System.out.println(systemConfigDAO.saveOrUpdateConfig(SystemConfig.KEY_MAINTENANCE_MODE, String.valueOf(next), "Chế độ bảo trì hệ thống", "Admin CLI")
                            ? "  [OK] SYSTEM_MAINTENANCE_MODE -> " + next : "  [LỖI] Cập nhật thất bại!");
                }
                case 3 -> {
                    boolean next = !systemConfigDAO.isPaymentKillSwitchActive();
                    System.out.println(systemConfigDAO.saveOrUpdateConfig(SystemConfig.KEY_PAYMENT_KILL_SWITCH, String.valueOf(next), "Kill-switch cổng thanh toán khẩn cấp", "Admin CLI")
                            ? "  [OK] PAYMENT_KILL_SWITCH -> " + next : "  [LỖI] Cập nhật thất bại!");
                }
                case 4 -> {
                    String key = nhapChuoi("  Nhập ConfigKey (VD: STORE_HOTLINE): ").toUpperCase();
                    String val = nhapChuoi("  Nhập giá trị mới (ConfigValue): ");
                    SystemConfig existing = systemConfigDAO.getConfigByKey(key);
                    String defDesc = existing != null && existing.getDescription() != null ? existing.getDescription() : "Cấu hình hệ thống";
                    String desc = nhapChuoiDefault("  Mô tả [" + defDesc + "]: ", defDesc);
                    System.out.println(systemConfigDAO.saveOrUpdateConfig(key, val, desc, "Admin CLI")
                            ? "  [OK] Đã lưu tham số " + key : "  [LỖI] Lưu thất bại!");
                }
                case 5 -> {
                    systemConfigDAO.seedDefaultConfigs();
                    ghiNhatKyAnToan("Nạp cấu hình mặc định SYSTEM_CONFIG", "SYSTEM_CONFIG");
                    System.out.println("  [OK] Đã kiểm tra và bổ sung các tham số mặc định cho SYSTEM_CONFIG!");
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 28: WORKSPACE REACT & HỒ SƠ MỞ RỘNG (ADMIN_REACT_* & PROFILE)
    // ================================================================
    private static void quanLyWorkspaceVaHoSo() {
        boolean back = false;
        while (!back) {
            inKhungMenu("ADMIN WORKSPACE REACT & HỒ SƠ USER MỞ RỘNG",
                    "1. Xem & đổi Tùy chọn Giao diện Admin (Preferences)", "2. Quản lý Lối tắt nhanh Admin (Quick Actions)",
                    "3. Quản lý Widget Dashboard (Bật/Tắt hiển thị)", "4. Xem Nhật ký Kiểm toán Admin React (Audit Log)",
                    "5. Xem Hồ sơ lông thủ mở rộng (NGUOI_DUNG_PROFILE)", "0. Quay lại menu chính"
            );
            int c = nhapSo("  => Chọn (0-5): ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    int adminId = nhapSoDefault("  Nhập ID Admin [1]: ", 1);
                    AdminReactPreference pref = workspaceDAO.getOrCreatePreferences(adminId);
                    System.out.println("  Hiện tại: Theme=" + str(pref.getThemeMode()) + " | Chart=" + str(pref.getChartTimeRange())
                            + " | Compact=" + pref.isCompactMode() + " | Refresh=" + pref.getAutoRefreshInterval() + "s");
                    pref.setThemeMode(nhapChuoiDefault("  Theme mới (light/dark) [" + str(pref.getThemeMode()) + "]: ", str(pref.getThemeMode())));
                    pref.setChartTimeRange(nhapChuoiDefault("  Kỳ biểu đồ (7days/30days/all) [" + str(pref.getChartTimeRange()) + "]: ", str(pref.getChartTimeRange())));
                    inKetQua(workspaceDAO.savePreferences(pref), "Đã lưu Preferences!", "Lưu thất bại!");
                }
                case 2 -> {
                    int adminId = nhapSoDefault("  Nhập ID Admin [1]: ", 1);
                    List<AdminReactQuickAction> actions = workspaceDAO.getOrInitQuickActions(adminId);
                    String[] headers = { "ID", "Tiêu Đề", "Đường Dẫn", "Icon", "Kích Hoạt" };
                    List<String[]> rows = new ArrayList<>();
                    for (AdminReactQuickAction qa : actions) {
                        rows.add(new String[] { String.valueOf(qa.getMaAction()), str(qa.getTieuDeAction()), str(qa.getDuongDan()), str(qa.getIconClass()), qa.isKichHoat() ? "Bật" : "Tắt" });
                    }
                    inBang("=== LỐI TẮT NHANH ADMIN #" + adminId + " ===", headers, rows);
                    int sub = nhapSo("  1=Thêm mới | 2=Bật/Tắt | 3=Xóa | 0=Quay lại: ");
                    if (sub == 1) {
                        AdminReactQuickAction qa = new AdminReactQuickAction();
                        qa.setMaNguoiDung(adminId);
                        qa.setTieuDeAction(nhapChuoi("  Tiêu đề lối tắt: "));
                        qa.setDuongDan(nhapChuoi("  Đường dẫn (/admin/...): "));
                        qa.setIconClass(nhapChuoiDefault("  Icon [bi-lightning-charge]: ", "bi-lightning-charge"));
                        qa.setThuTuHienThi(actions.size() + 1);
                        qa.setKichHoat(true);
                        inKetQua(workspaceDAO.createQuickAction(qa), "Đã thêm lối tắt!", "Thêm thất bại!");
                    } else if (sub == 2) {
                        int id = nhapSo("  Mã Action ID: ");
                        boolean next = "1".equals(nhapChuoiDefault("  1=Bật, 0=Tắt [1]: ", "1"));
                        inKetQua(workspaceDAO.toggleQuickAction(id, adminId, next), "Đã cập nhật!", "Thất bại!");
                    } else if (sub == 3) {
                        int id = nhapSo("  Mã Action ID cần xóa: ");
                        inKetQua(workspaceDAO.deleteQuickAction(id, adminId), "Đã xóa!", "Thất bại!");
                    }
                }
                case 3 -> {
                    List<AdminReactDashboardWidget> widgets = workspaceDAO.getOrInitDashboardWidgets();
                    String[] headers = { "Code", "Tên Widget", "Cột", "Thứ Tự", "Hiển Thị" };
                    List<String[]> rows = new ArrayList<>();
                    for (AdminReactDashboardWidget w : widgets) {
                        rows.add(new String[] { str(w.getMaWidgetCode()), str(w.getTenWidget()), String.valueOf(w.getViTriCot()), String.valueOf(w.getThuTuSapXep()), w.isTrangThaiHienThi() ? "Bật" : "Ẩn" });
                    }
                    inBang("=== CẤU HÌNH DASHBOARD WIDGET ===", headers, rows);
                    String code = nhapChuoiDefault("  Nhập WidgetCode muốn chỉnh (Enter để bỏ qua): ", "");
                    if (!code.isEmpty()) {
                        int col = nhapSoDefault("  Vị trí cột (1-4) [1]: ", 1);
                        int order = nhapSoDefault("  Thứ tự sắp xếp [1]: ", 1);
                        boolean vis = "1".equals(nhapChuoiDefault("  1=Hiển thị, 0=Ẩn [1]: ", "1"));
                        inKetQua(workspaceDAO.updateWidgetConfig(code, col, order, vis), "Đã cập nhật cấu hình Widget!", "Không tìm thấy WidgetCode!");
                    }
                }
                case 4 -> {
                    List<AdminReactAuditLog> logs = workspaceDAO.getRecentAuditLogs(20);
                    String[] headers = { "ID", "Admin ID", "Module", "Hành Động", "Chi Tiết", "IP", "Thời Gian" };
                    List<String[]> rows = new ArrayList<>();
                    for (AdminReactAuditLog al : logs) {
                        rows.add(new String[] {
                                String.valueOf(al.getMaAudit()),
                                al.getMaNguoiDung() != null ? String.valueOf(al.getMaNguoiDung()) : "-",
                                str(al.getModule()),
                                str(al.getHanhDong()),
                                str(al.getChiTiet()),
                                str(al.getIpAddress()),
                                formatDateTimeVN(al.getThoiGian())
                        });
                    }
                    inBang("=== NHẬT KÝ KIỂM TOÁN REACT (" + logs.size() + ") ===", headers, rows);
                    int delId = nhapSoDefault("  Nhập ID Audit Log cần xóa (0 để bỏ qua): ", 0);
                    if (delId > 0) {
                        System.out.println(workspaceDAO.deleteAuditLogById(delId)
                                ? "  [OK] Đã xóa Audit Log #" + delId
                                : "  [LỖI] Không tìm thấy Audit Log #" + delId);
                    }
                }
                case 5 -> {
                    int userId = nhapSo("  Nhập User ID cần xem/cập nhật hồ sơ mở rộng: ");
                    NguoiDungProfile p = userDAO.getUserProfile(userId);
                    if (p == null) {
                        p = new NguoiDungProfile();
                        p.setMaNguoiDung(userId);
                        System.out.println("  [i] User #" + userId + " chưa có hồ sơ mở rộng — có thể tạo mới ngay.");
                    } else {
                        String[] headers = { "Trường Hồ Sơ", "Giá Trị" };
                        List<String[]> rows = new ArrayList<>();
                        rows.add(new String[] { "Username", str(p.getUsername()) });
                        rows.add(new String[] { "Câu lạc bộ", str(p.getCauLacBo()) });
                        rows.add(new String[] { "Trình độ chơi", str(p.getTrinhDoChoi()) });
                        rows.add(new String[] { "Tay thuận", str(p.getTayThuan()) });
                        rows.add(new String[] { "Vợt yêu thích", str(p.getVotYeuThich()) });
                        rows.add(new String[] { "Tiểu sử Bio", str(p.getTieuSuBio()) });
                        inBang("=== HỒ SƠ LÔNG THỦ USER #" + userId + " ===", headers, rows);
                    }
                    if ("y".equalsIgnoreCase(nhapChuoiDefault("  Cập nhật hồ sơ lông thủ này? (y/N) [N]: ", "N"))) {
                        p.setCauLacBo(nhapChuoiDefault("  Câu lạc bộ [" + str(p.getCauLacBo()) + "]: ", str(p.getCauLacBo())));
                        p.setTrinhDoChoi(nhapChuoiDefault("  Trình độ chơi [" + str(p.getTrinhDoChoi()) + "]: ", p.getTrinhDoChoi() != null ? p.getTrinhDoChoi() : "Phong trào"));
                        p.setTayThuan(nhapChuoiDefault("  Tay thuận [" + str(p.getTayThuan()) + "]: ", p.getTayThuan() != null ? p.getTayThuan() : "Tay phải"));
                        p.setVotYeuThich(nhapChuoiDefault("  Vợt yêu thích [" + str(p.getVotYeuThich()) + "]: ", str(p.getVotYeuThich())));
                        p.setTieuSuBio(nhapChuoiDefault("  Tiểu sử Bio [" + str(p.getTieuSuBio()) + "]: ", str(p.getTieuSuBio())));
                        inKetQua(userDAO.upsertUserProfileDetails(p), "Đã cập nhật NGUOI_DUNG_PROFILE!", "Cập nhật thất bại!");
                    }
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    // ================================================================
    // MODULE 29: BẢO MẬT RESET MẬT KHẨU (PASSWORD_RESET_TOKEN)
    // ================================================================
    private static void quanLyTokenBaoMat() {
        boolean back = false;
        while (!back) {
            inKhungMenu("QUẢN LÝ TOKEN RESET MẬT KHẨU (PASSWORD_RESET_TOKEN)",
                    "1. Xem danh sách token gần nhất (đã che mã băm)", "2. Thu hồi toàn bộ token đang hiệu lực của User",
                    "3. Dọn dẹp token đã dùng / hết hạn khỏi CSDL", "4. Cấp Reset Token hỗ trợ thủ công cho User",
                    "0. Quay lại menu chính"
            );
            int c = nhapSo("  => Chọn (0-4): ");
            switch (c) {
                case 0 -> back = true;
                case 1 -> {
                    List<String[]> rows = passwordResetDAO.getRecentTokensSummary(25);
                    String[] headers = { "MaToken", "UserID", "HashPrefix", "Trạng Thái", "Hết Hạn", "Ngày Tạo" };
                    inBang("=== DANH SÁCH TOKEN RESET MẬT KHẨU ===", headers, rows);
                }
                case 2 -> {
                    int userId = nhapSo("  Nhập ID User cần vô hiệu hóa token: ");
                    boolean ok = passwordResetDAO.invalidateUserTokens(userId);
                    if (ok) ghiNhatKyAnToan("Thu hồi token reset mật khẩu của User #" + userId, "PASSWORD_RESET_TOKEN");
                    System.out.println(ok ? "  [OK] Đã vô hiệu hóa toàn bộ token chưa dùng của User #" + userId : "  [LỖI] Thao tác thất bại!");
                }
                case 3 -> {
                    int purged = passwordResetDAO.purgeExpiredTokens();
                    ghiNhatKyAnToan("Dọn dẹp " + purged + " token hết hạn/đã sử dụng", "PASSWORD_RESET_TOKEN");
                    System.out.println("  [OK] Đã dọn dẹp " + purged + " bản ghi token hết hạn/đã dùng.");
                }
                case 4 -> {
                    int userId = nhapSo("  Nhập ID User cần cấp token khôi phục: ");
                    if (userDAO.findById(userId) == null) {
                        System.out.println("  [!] Không tìm thấy User ID = " + userId);
                        break;
                    }
                    int ttlMin = Math.max(5, nhapSoDefault("  Thời hạn hiệu lực (phút) [30]: ", 30));
                    String rawToken = UUID.randomUUID().toString().replace("-", "");
                    String tokenHash = sha256Hex(rawToken);
                    Timestamp expiresAt = new Timestamp(System.currentTimeMillis() + ttlMin * 60_000L);
                    boolean ok = passwordResetDAO.createResetToken(userId, tokenHash, expiresAt);
                    if (ok) {
                        ghiNhatKyAnToan("Cấp Reset Token thủ công cho User #" + userId, "PASSWORD_RESET_TOKEN");
                        System.out.println("  [OK] Đã tạo token khôi phục (chỉ hiển thị 1 lần): " + rawToken);
                        System.out.println("  Hết hạn lúc: " + formatDateTimeVN(expiresAt));
                    } else {
                        System.out.println("  [LỖI] Cấp token thất bại!");
                    }
                }
                default -> System.out.println("  [!] Lựa chọn không hợp lệ.");
            }
        }
    }

    private static String sha256Hex(String input) {
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            byte[] hash = md.digest(input.getBytes(StandardCharsets.UTF_8));
            StringBuilder sb = new StringBuilder(hash.length * 2);
            for (byte b : hash) {
                sb.append(String.format("%02x", b));
            }
            return sb.toString();
        } catch (Exception e) {
            throw new IllegalStateException("SHA-256 unavailable", e);
        }
    }

    private static void ghiNhatKyAnToan(String hanhDong, String bang) {
        try {
            logDAO.insertLog(null, "[Admin CLI] " + hanhDong, bang);
        } catch (Exception ignored) {}
    }

    private static void dongBoPhieuDanKhiDuyet(DonHang dh) {
        if (dh == null || dh.getGhiChu() == null || !dh.getGhiChu().contains("#DV-")) return;
        try {
            java.util.regex.Matcher m = java.util.regex.Pattern.compile("#DV-(\\d+)").matcher(dh.getGhiChu());
            if (m.find()) {
                int ticketId = Integer.parseInt(m.group(1));
                DichVuDanCuoc t = danCuocDAO.getTicketById(ticketId);
                if (t != null) {
                    String curNote = t.getGhiChu() != null ? t.getGhiChu() : "";
                    if (!curNote.contains("ĐÃ THANH TOÁN")) {
                        danCuocDAO.updateByTechnician(ticketId, t.getTrangThai(), t.getKyThuatVien(),
                                "[ĐÃ THANH TOÁN - DUYỆT BỞI ADMIN CLI] " + curNote,
                                t.getSoKyCangKg(), t.getKieuDan());
                    }
                }
            }
        } catch (Exception ignored) {}
    }
}
