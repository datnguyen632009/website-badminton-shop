package com.javaweb.ai.registry;

import java.util.*;

/**
 * PageRegistry - Lập chỉ mục toàn bộ các trang thực tế của website
 * Tuyệt đối không suy đoán - Chỉ chứa các trang có mã nguồn thật
 */
public class PageRegistry {
    private static final PageRegistry INSTANCE = new PageRegistry();
    private final Map<String, PageInfo> pagesByPath = new LinkedHashMap<>();

    private PageRegistry() {
        initPages();
    }

    public static PageRegistry getInstance() {
        return INSTANCE;
    }

    private void initPages() {
        // 1. Trang Chủ
        PageInfo home = new PageInfo("/home", "Trang Chủ", "Cửa ngõ chính của website SMASH Badminton, hiển thị banner ưu đãi, vợt cầu lông chính hãng, Flash Sale và tin tức mới nhất.");
        home.setAllowedRoles(Arrays.asList("All"));
        home.setFeatures(Arrays.asList("Xem banner ưu đãi", "Xem vợt bán chạy", "Lối tắt thương hiệu (Yonex, Victor, Li-Ning, Mizuno, Apacs)", "Truy cập tin tức"));
        home.setRelatedEntities(Arrays.asList("SanPham", "DanhMuc", "TinTuc"));
        home.setAllowedActions(Arrays.asList("NAVIGATE", "SEARCH"));
        home.setNavigablePages(Arrays.asList("/products", "/search", "/cart", "/login", "/register", "/news", "/contact"));
        register(home);
        pagesByPath.put("/", home);

        // 2. Danh Sách Sản Phẩm
        PageInfo products = new PageInfo("/products", "Danh Sách Sản Phẩm", "Duyệt tìm và lọc toàn bộ vợt cầu lông chính hãng (Yonex, Victor, Li-Ning, Mizuno, Apacs) theo thương hiệu, lối đánh (Thiên công, Thiên thủ, Cân bằng), danh mục và mức giá.");
        products.setAllowedRoles(Arrays.asList("All"));
        products.setFeatures(Arrays.asList("Lọc theo thương hiệu (Yonex, Victor, Li-Ning, Mizuno, Apacs)", "Lọc theo lối đánh (Thiên công, Thiên thủ, Cân bằng)", "Lọc theo mức giá", "Phân trang và sắp xếp"));
        products.setRelatedEntities(Arrays.asList("SanPham", "DanhMuc"));
        products.setAllowedActions(Arrays.asList("NAVIGATE", "SEARCH", "FILTER"));
        products.setNavigablePages(Arrays.asList("/product/detail", "/search", "/cart", "/compare"));
        register(products);

        PageInfo search = new PageInfo("/search", "Tìm Kiếm Sản Phẩm", "Tìm kiếm nhanh các mẫu vợt cầu lông chính hãng trong kho theo tên sản phẩm hoặc thương hiệu (`?q=...`).");
        search.setAllowedRoles(Arrays.asList("All"));
        search.setFeatures(Arrays.asList("Tìm kiếm theo từ khóa (?q=...)", "Xem danh sách vợt khớp tên", "Mở nhanh chi tiết vợt"));
        search.setRelatedEntities(Arrays.asList("SanPham"));
        search.setAllowedActions(Arrays.asList("SEARCH", "NAVIGATE"));
        search.setNavigablePages(Arrays.asList("/product/detail", "/products"));
        register(search);

        // 3. Chi Tiết Sản Phẩm
        PageInfo productDetail = new PageInfo("/product/detail", "Chi Tiết Sản Phẩm", "Xem đầy đủ thông số kỹ thuật (trọng lượng, điểm cân bằng, độ cứng, mức căng tối đa), giá niêm yết, tồn kho và đánh giá review.");
        productDetail.setAllowedRoles(Arrays.asList("All"));
        productDetail.setFeatures(Arrays.asList("Xem hình ảnh sản phẩm", "Kiểm tra số lượng tồn kho", "Chọn số lượng mua", "Thêm vào giỏ hàng", "Thêm vào yêu thích", "Thêm vào so sánh", "Viết đánh giá"));
        productDetail.setRelatedEntities(Arrays.asList("SanPham", "DanhGia", "GioHang", "SanPhamYeuThich"));
        productDetail.setAllowedActions(Arrays.asList("ADD_TO_CART", "ADD_TO_WISHLIST", "CHECK_STOCK", "SUBMIT_REVIEW"));
        productDetail.setNavigablePages(Arrays.asList("/cart", "/checkout", "/products", "/compare"));
        Map<String, String> pdUi = new HashMap<>();
        pdUi.put("Nút Thêm Giỏ", "Nút 'Thêm vào giỏ hàng' màu xanh lục đậm");
        pdUi.put("Nút Mua Ngay", "Nút 'Mua ngay' chuyển thẳng tới thanh toán");
        pdUi.put("Bộ chọn số lượng", "Khung nhập số lượng sản phẩm cần mua");
        productDetail.setKeyUiElements(pdUi);
        register(productDetail);
        pagesByPath.put("/product-detail", productDetail);

        // 4. Giỏ Hàng
        PageInfo cart = new PageInfo("/cart", "Giỏ Hàng", "Xem lại các sản phẩm đã chọn, điều chỉnh số lượng mua, nhập mã giảm giá coupon và chuyển sang thanh toán.");
        cart.setAllowedRoles(Arrays.asList("All"));
        cart.setFeatures(Arrays.asList("Xem danh sách món hàng", "Tăng/giảm số lượng", "Xóa sản phẩm khỏi giỏ", "Nhập mã khuyến mãi Voucher", "Tính tổng tiền giỏ hàng"));
        cart.setRelatedEntities(Arrays.asList("GioHang", "SanPham", "MaGiamGia"));
        cart.setAllowedActions(Arrays.asList("UPDATE_CART", "REMOVE_FROM_CART", "APPLY_COUPON", "NAVIGATE_CHECKOUT"));
        cart.setNavigablePages(Arrays.asList("/checkout", "/products", "/home"));
        Map<String, String> cartUi = new HashMap<>();
        cartUi.put("Nút Thanh Toán", "Nút 'Tiến hành thanh toán' ở góc dưới bên phải bảng tính tiền");
        cartUi.put("Ô Nhập Voucher", "Khung 'Nhập mã giảm giá' kèm nút Áp dụng");
        cart.setKeyUiElements(cartUi);
        register(cart);

        // 5. Thanh Toán Đơn Hàng
        PageInfo checkout = new PageInfo("/checkout", "Thanh Toán Đơn Hàng", "Điền thông tin người nhận hàng với bộ chọn địa giới hành chính 3 cấp Tỉnh/Huyện/Xã, chọn phương thức thanh toán và hoàn tất đặt hàng.");
        checkout.setAllowedRoles(Arrays.asList("All"));
        checkout.setFeatures(Arrays.asList("Chọn Tỉnh/Thành phố", "Chọn Quận/Huyện", "Chọn Phường/Xã", "Chọn phương thức COD hoặc Chuyển khoản QR", "Đặt hàng với Idempotency Token"));
        checkout.setRelatedEntities(Arrays.asList("DonHang", "ChiTietDonHang", "ThanhToan"));
        checkout.setAllowedActions(Arrays.asList("SUBMIT_ORDER", "CALCULATE_SHIPPING"));
        checkout.setNavigablePages(Arrays.asList("/order-history", "/cart", "/home"));
        Map<String, String> checkoutUi = new HashMap<>();
        checkoutUi.put("Nút Đặt Hàng", "Nút 'Xác nhận đặt hàng' lớn nổi bật ở cuối trang");
        checkoutUi.put("Bộ chọn địa chỉ", "3 menu thả xuống Tỉnh/Thành phố -> Quận/Huyện -> Phường/Xã");
        checkout.setKeyUiElements(checkoutUi);
        register(checkout);

        // 6. Lịch Sử Đơn Hàng
        PageInfo orderHistory = new PageInfo("/order-history", "Lịch Sử Đơn Hàng", "Xem toàn bộ danh sách đơn hàng đã đặt của tài khoản, trạng thái xử lý đơn, ngày đặt và tổng thanh toán.");
        orderHistory.setAllowedRoles(Arrays.asList("Customer", "Admin"));
        orderHistory.setFeatures(Arrays.asList("Liệt kê đơn hàng", "Lọc theo trạng thái đơn", "Xem mã vận đơn", "Chuyển tới trang chi tiết đơn"));
        orderHistory.setRelatedEntities(Arrays.asList("DonHang", "NguoiDung"));
        orderHistory.setAllowedActions(Arrays.asList("VIEW_ORDER_DETAIL", "FILTER_ORDERS"));
        orderHistory.setNavigablePages(Arrays.asList("/order/detail", "/home"));
        register(orderHistory);

        // 7. Chi Tiết Đơn Hàng
        PageInfo orderDetail = new PageInfo("/order/detail", "Chi Tiết Đơn Hàng", "Xem thông tin chi tiết từng sản phẩm trong đơn, địa chỉ giao hàng, phương thức thanh toán, nút mua lại đơn hàng và đánh giá sản phẩm.");
        orderDetail.setAllowedRoles(Arrays.asList("Customer", "Admin"));
        orderDetail.setFeatures(Arrays.asList("Xem lộ trình vận chuyển", "Nút Mua lại đơn hàng (/cart/reorder)", "Xem hóa đơn điện tử", "Đánh giá sản phẩm sau khi giao"));
        orderDetail.setRelatedEntities(Arrays.asList("DonHang", "ChiTietDonHang", "ThanhToan"));
        orderDetail.setAllowedActions(Arrays.asList("REORDER", "VIEW_INVOICE", "WRITE_REVIEW"));
        orderDetail.setNavigablePages(Arrays.asList("/order/invoice", "/order-history", "/cart"));
        register(orderDetail);
        pagesByPath.put("/order-detail", orderDetail);

        // 8. Hóa Đơn Điện Tử
        PageInfo orderInvoice = new PageInfo("/order/invoice", "Hóa Đơn Điện Tử", "Xem và xuất hóa đơn bán hàng điện tử có mã tra cứu, dấu ký điện tử, hỗ trợ In/Xuất PDF chuẩn A4 và tải file Microsoft Word (.doc).");
        orderInvoice.setAllowedRoles(Arrays.asList("Customer", "Admin"));
        orderInvoice.setFeatures(Arrays.asList("In hóa đơn PDF A4", "Tải file Word (.doc)", "Xem mã số thuế người mua và người bán", "Xem tổng tiền bằng chữ"));
        orderInvoice.setRelatedEntities(Arrays.asList("DonHang", "HoaDon"));
        orderInvoice.setAllowedActions(Arrays.asList("PRINT_PDF", "DOWNLOAD_WORD"));
        orderInvoice.setNavigablePages(Arrays.asList("/order/detail", "/invoice/lookup"));
        register(orderInvoice);

        // 9. Cổng Tra Cứu Hóa Đơn & Mã Số Thuế (MST)
        PageInfo invoiceLookup = new PageInfo("/invoice/lookup", "Tra Cứu Hóa Đơn & MST", "Cổng tra cứu công khai cho khách hàng và doanh nghiệp tra cứu lịch sử mua hàng, hóa đơn điện tử theo Mã Đơn hoặc Mã Số Thuế cá nhân/doanh nghiệp.");
        invoiceLookup.setAllowedRoles(Arrays.asList("All"));
        invoiceLookup.setFeatures(Arrays.asList("Tra cứu theo Mã đơn", "Tra cứu theo Mã Số Thuế (MST)", "Mở hóa đơn điện tử chi tiết", "Tải file Word hóa đơn"));
        invoiceLookup.setRelatedEntities(Arrays.asList("DonHang", "HoaDon"));
        invoiceLookup.setAllowedActions(Arrays.asList("SEARCH_INVOICE", "DOWNLOAD_WORD"));
        invoiceLookup.setNavigablePages(Arrays.asList("/order/invoice", "/home"));
        register(invoiceLookup);

        // 10. Danh Sách Yêu Thích (Wishlist)
        PageInfo wishlist = new PageInfo("/wishlist", "Sản Phẩm Yêu Thích", "Bộ sưu tập các mẫu vợt cầu lông mà người dùng đã lưu lại để theo dõi giá và đặt mua sau.");
        wishlist.setAllowedRoles(Arrays.asList("Customer", "Admin"));
        wishlist.setFeatures(Arrays.asList("Xem danh sách yêu thích", "Xóa khỏi yêu thích", "Chuyển nhanh sản phẩm vào giỏ hàng"));
        wishlist.setRelatedEntities(Arrays.asList("SanPhamYeuThich", "SanPham"));
        wishlist.setAllowedActions(Arrays.asList("REMOVE_WISHLIST", "MOVE_TO_CART"));
        wishlist.setNavigablePages(Arrays.asList("/product/detail", "/cart", "/home"));
        register(wishlist);

        // 11. So Sánh Vợt (Compare)
        PageInfo compare = new PageInfo("/compare", "So Sánh Vợt Cầu Lông", "So sánh trực quan tối đa 4 mẫu vợt theo từng thông số kỹ thuật: trọng lượng, điểm cân bằng, độ cứng đũa, mức căng tối đa và giá niêm yết.");
        compare.setAllowedRoles(Arrays.asList("All"));
        compare.setFeatures(Arrays.asList("So sánh song song tối đa 4 vợt", "Đối chiếu thông số kỹ thuật", "Thêm nhanh vào giỏ hàng"));
        compare.setRelatedEntities(Arrays.asList("SanPham"));
        compare.setAllowedActions(Arrays.asList("COMPARE_PRODUCTS", "ADD_TO_CART"));
        compare.setNavigablePages(Arrays.asList("/products", "/product/detail", "/cart"));
        register(compare);

        // 12. Tin Tức & Kiến Thức Cầu Lông
        PageInfo news = new PageInfo("/news", "Tin Tức & Kiến Thức", "Bài viết chuyên sâu về kỹ thuật cầu lông, mẹo chọn vợt, hướng dẫn số kg căng cước và tin tức giải đấu quốc tế.");
        news.setAllowedRoles(Arrays.asList("All"));
        news.setFeatures(Arrays.asList("Đọc bài viết kiến thức", "Bộ đếm lượt xem tự động", "Xem các bài viết liên quan"));
        news.setRelatedEntities(Arrays.asList("TinTuc"));
        news.setAllowedActions(Arrays.asList("READ_ARTICLE"));
        news.setNavigablePages(Arrays.asList("/home", "/products"));
        register(news);

        // 13. Hồ Sơ Cá Nhân (Profile)
        PageInfo profile = new PageInfo("/profile", "Hồ Sơ Cá Nhân", "Quản lý thông tin tài khoản, cập nhật họ tên, số điện thoại, chọn địa chỉ cư trú chuẩn 3 cấp và đổi mật khẩu an toàn.");
        profile.setAllowedRoles(Arrays.asList("Customer", "Admin"));
        profile.setFeatures(Arrays.asList("Cập nhật thông tin cá nhân", "Chọn địa chỉ Tỉnh/Huyện/Xã", "Đổi mật khẩu tài khoản"));
        profile.setRelatedEntities(Arrays.asList("NguoiDung"));
        profile.setAllowedActions(Arrays.asList("UPDATE_PROFILE", "CHANGE_PASSWORD"));
        profile.setNavigablePages(Arrays.asList("/order-history", "/home"));
        register(profile);

        // 14. Các trang Thông Tin, Dịch Vụ & Tài Khoản
        PageInfo contact = new PageInfo("/contact", "Liên Hệ & Hệ Thống Showroom", "Thông tin liên hệ trụ sở 498/6 Nguyễn Tri Phương, Phường Hòa Cường, Quận Hải Châu, Thành phố Đà Nẵng, Hotline 0914 340 309, email datnguyen632009@gmail.com và bản đồ tương tác.");
        contact.setAllowedRoles(Arrays.asList("All"));
        contact.setFeatures(Arrays.asList("Xem địa chỉ Showroom 498/6 Nguyễn Tri Phương", "Gọi hotline 0914 340 309 (8:00 - 22:00 T2 - CN)", "Xem bản đồ tương tác", "Gửi tin nhắn liên hệ"));
        contact.setAllowedActions(Arrays.asList("SEND_CONTACT_MESSAGE", "OPEN_MAP"));
        contact.setNavigablePages(Arrays.asList("/home", "/products"));
        register(contact);
        pagesByPath.put("/info?page=contact", contact);

        PageInfo warranty = new PageInfo("/warranty", "Chính Sách Bảo Hành", "Bảo hành chính hãng Yonex/Li-Ning/Mizuno 90 ngày, Victor/Apacs 60 ngày, căng cước 3 ngày, đổi mới 7 ngày nếu có lỗi nhà sản xuất.");
        warranty.setAllowedRoles(Arrays.asList("All"));
        warranty.setFeatures(Arrays.asList("Xem thời hạn bảo hành theo thương hiệu", "Xem điều kiện đổi trả 7 ngày", "Chuyển sang tra cứu Serial bảo hành"));
        warranty.setNavigablePages(Arrays.asList("/warranty/lookup", "/warranty/claim"));
        register(warranty);
        pagesByPath.put("/info?page=warranty", warranty);

        PageInfo warrantyLookup = new PageInfo("/warranty/lookup", "Tra Cứu Bảo Hành Laser FRS", "Tra cứu tình trạng bảo hành điện tử bằng Số Serial Laser, Mã Phiếu Bảo Hành hoặc Mã Đơn Hàng.");
        warrantyLookup.setAllowedRoles(Arrays.asList("All"));
        warrantyLookup.setFeatures(Arrays.asList("Tra cứu theo Serial Laser / Mã Phiếu / Mã Đơn", "Kiểm tra thời hạn hiệu lực bảo hành", "Gửi yêu cầu bảo hành khi có sự cố"));
        warrantyLookup.setNavigablePages(Arrays.asList("/warranty/claim", "/warranty"));
        register(warrantyLookup);
        pagesByPath.put("/baohanh", warrantyLookup);

        PageInfo warrantyClaim = new PageInfo("/warranty/claim", "Yêu Cầu Bảo Hành Điện Tử", "Tạo yêu cầu bảo hành sản phẩm và theo dõi tiến độ thẩm định kỹ thuật viên.");
        warrantyClaim.setAllowedRoles(Arrays.asList("Customer", "Admin"));
        warrantyClaim.setFeatures(Arrays.asList("Gửi yêu cầu bảo hành kèm mô tả lỗi", "Theo dõi tiến độ thẩm định", "Liên kết tra cứu Serial"));
        warrantyClaim.setNavigablePages(Arrays.asList("/warranty/lookup", "/customer/dashboard"));
        register(warrantyClaim);

        PageInfo stringing = new PageInfo("/stringing/booking", "Đặt Lịch Căng Cước Điện Tử BWF", "Đặt lịch căng cước vợt chuẩn thi đấu (8.0kg - 14.0kg), chọn loại dây cước (từ 120.000 đồng BG65 đến 200.000 đồng Aerosonic, công thợ 30.000 đồng).");
        stringing.setAllowedRoles(Arrays.asList("All"));
        stringing.setFeatures(Arrays.asList("Chọn loại dây cước và mức căng 8.0kg - 14.0kg", "Ước tính chi phí công thợ 30.000 đồng + dây cước", "Theo dõi trạng thái phiếu căng vợt"));
        stringing.setNavigablePages(Arrays.asList("/customer/dashboard", "/products"));
        register(stringing);
        pagesByPath.put("/stringing", stringing);
        pagesByPath.put("/dancuoc", stringing);

        PageInfo customerDashboard = new PageInfo("/customer/dashboard", "Trung Tâm Điều Hành Khách Hàng", "Tổng quan đơn hàng, điểm thưởng VIP, lịch sử căng cước, bảo hành và công nợ của khách hàng.");
        customerDashboard.setAllowedRoles(Arrays.asList("Customer", "Admin"));
        customerDashboard.setFeatures(Arrays.asList("Theo dõi đơn hàng gần nhất", "Xem hạng thành viên và điểm tích lũy", "Quản lý phiếu căng cước & bảo hành"));
        customerDashboard.setNavigablePages(Arrays.asList("/order-history", "/customer/debt", "/stringing/booking", "/warranty/lookup"));
        register(customerDashboard);
        pagesByPath.put("/customer/command-center", customerDashboard);
        pagesByPath.put("/customer/hub", customerDashboard);

        PageInfo customerDebt = new PageInfo("/customer/debt", "Quản Lý Công Nợ & Thanh Toán", "Theo dõi các đơn hàng chưa thanh toán, tổng dư nợ và thanh toán nhanh qua VietQR.");
        customerDebt.setAllowedRoles(Arrays.asList("Customer", "Admin"));
        customerDebt.setFeatures(Arrays.asList("Xem danh sách đơn chưa thanh toán", "Tính tổng dư nợ hiện tại", "Thanh toán VietQR trực tuyến"));
        customerDebt.setNavigablePages(Arrays.asList("/payment-history", "/order-history", "/customer/dashboard"));
        register(customerDebt);
        pagesByPath.put("/debt", customerDebt);

        PageInfo paymentHistory = new PageInfo("/payment-history", "Lịch Sử Thanh Toán", "Tra cứu các giao dịch chuyển khoản QR, COD và lịch sử thanh toán đơn hàng.");
        paymentHistory.setAllowedRoles(Arrays.asList("Customer", "Admin"));
        paymentHistory.setFeatures(Arrays.asList("Xem lịch sử thanh toán", "Kiểm tra trạng thái duyệt giao dịch"));
        register(paymentHistory);
        pagesByPath.put("/customer/payments", paymentHistory);
        pagesByPath.put("/customer/payment-history", paymentHistory);

        PageInfo support = new PageInfo("/support", "Trung Tâm Hỗ Trợ", "Hướng dẫn đặt hàng, quy trình đổi trả, phương thức thanh toán và các câu hỏi thường gặp.");
        support.setAllowedRoles(Arrays.asList("All"));
        register(support);
        pagesByPath.put("/info?page=support", support);

        PageInfo about = new PageInfo("/about", "Giới Thiệu SMASH Badminton", "Thông tin giới thiệu CÔNG TY TNHH THƯƠNG MẠI & THỂ THAO BADMINTON SHOP PRO (MST: 048209002281).");
        about.setAllowedRoles(Arrays.asList("All"));
        register(about);
        pagesByPath.put("/info?page=about", about);

        PageInfo privacy = new PageInfo("/privacy", "Chính Sách Bảo Mật", "Cam kết bảo mật dữ liệu khách hàng, mã hóa mật khẩu BCrypt và giao dịch an toàn tại SMASH Badminton.");
        privacy.setAllowedRoles(Arrays.asList("All"));
        register(privacy);
        pagesByPath.put("/info?page=privacy", privacy);

        PageInfo terms = new PageInfo("/terms", "Điều Khoản Sử Dụng", "Quy định sử dụng dịch vụ, đặt hàng, thanh toán và bảo hành tại SMASH Badminton.");
        terms.setAllowedRoles(Arrays.asList("All"));
        register(terms);
        pagesByPath.put("/info?page=terms", terms);

        PageInfo loginPage = new PageInfo("/login", "Đăng Nhập Tài Khoản", "Đăng nhập bằng Tên đăng nhập hoặc Email để mua sắm, theo dõi đơn hàng và tích điểm VIP.");
        loginPage.setAllowedRoles(Arrays.asList("All"));
        loginPage.setFeatures(Arrays.asList("Đăng nhập bằng Username hoặc Email", "Liên kết Quên mật khẩu (/forgot-password)", "Liên kết Đăng ký tài khoản mới (/register)"));
        loginPage.setNavigablePages(Arrays.asList("/register", "/forgot-password", "/home"));
        register(loginPage);

        PageInfo registerPage = new PageInfo("/register", "Đăng Ký Tài Khoản", "Tạo tài khoản thành viên mới tại SMASH Badminton.");
        registerPage.setAllowedRoles(Arrays.asList("All"));
        registerPage.setFeatures(Arrays.asList("Đăng ký Họ tên, Tên đăng nhập, Email, SĐT và Mật khẩu", "Tự động kích hoạt tích điểm VIP sau khi đăng nhập"));
        registerPage.setNavigablePages(Arrays.asList("/login", "/home"));
        register(registerPage);

        PageInfo forgotPage = new PageInfo("/forgot-password", "Quên Mật Khẩu", "Khôi phục mật khẩu bằng mã xác thực gửi qua Email đã đăng ký.");
        forgotPage.setAllowedRoles(Arrays.asList("All"));
        forgotPage.setFeatures(Arrays.asList("Nhập Email đã đăng ký", "Nhận mã xác thực khôi phục mật khẩu", "Chuyển sang trang Đặt lại mật khẩu (/reset-password)"));
        forgotPage.setNavigablePages(Arrays.asList("/reset-password", "/login"));
        register(forgotPage);

        PageInfo changePwd = new PageInfo("/change-password", "Đổi Mật Khẩu", "Thay đổi mật khẩu bảo mật tài khoản cho người dùng đang đăng nhập.");
        changePwd.setAllowedRoles(Arrays.asList("Customer", "Admin", "Technician"));
        changePwd.setFeatures(Arrays.asList("Nhập mật khẩu hiện tại", "Thiết lập mật khẩu mới an toàn"));
        register(changePwd);

        PageInfo resetPwd = new PageInfo("/reset-password", "Đặt Lại Mật Khẩu", "Thiết lập mật khẩu mới sau khi xác nhận mã khôi phục từ Quên mật khẩu.");
        resetPwd.setAllowedRoles(Arrays.asList("All"));
        register(resetPwd);

        PageInfo notifications = new PageInfo("/notifications", "Thông Báo Hệ Thống", "Xem thông báo cập nhật đơn hàng, khuyến mãi và phiếu dịch vụ.");
        notifications.setAllowedRoles(Arrays.asList("Customer", "Admin"));
        notifications.setFeatures(Arrays.asList("Xem danh sách thông báo", "Đánh dấu đã đọc từng mục hoặc tất cả"));
        register(notifications);

        // Aliases thực tế từ Servlets & Controllers
        pagesByPath.put("/wishlists", wishlist);
        pagesByPath.put("/orders", orderHistory);
        pagesByPath.put("/customer/orders", orderHistory);
        pagesByPath.put("/order/history", orderHistory);
        pagesByPath.put("/invoices/lookup", invoiceLookup);
        pagesByPath.put("/tracuuhoadon", invoiceLookup);
        pagesByPath.put("/baohanh/claim", warrantyClaim);
        pagesByPath.put("/command-center", customerDashboard);
        pagesByPath.put("/warranty-policy", warranty);
        pagesByPath.put("/chinh-sach-bao-hanh", warranty);
        pagesByPath.put("/store-system", contact);
        pagesByPath.put("/he-thong-cua-hang", contact);
        pagesByPath.put("/gioi-thieu", about);
        pagesByPath.put("/ho-tro", support);
        pagesByPath.put("/chinh-sach-bao-mat", privacy);
        pagesByPath.put("/dieu-khoan", terms);
        pagesByPath.put("/dieu-khoan-su-dung", terms);

        // 15. Quản Trị Viên & Kỹ Thuật Viên
        PageInfo adminDashboard = new PageInfo("/admin/dashboard", "Bảng Điều Khiển Apex Admin", "Trung tâm quản trị tổng thể hệ thống: doanh thu thực tế, số lượng đơn hàng, tồn kho sản phẩm và thành viên.");
        adminDashboard.setAllowedRoles(Arrays.asList("Admin"));
        adminDashboard.setFeatures(Arrays.asList("Thống kê doanh thu theo thời gian", "Cảnh báo hết hàng trong kho", "Thống kê đơn hàng mới", "Biểu đồ trực quan"));
        adminDashboard.setRelatedEntities(Arrays.asList("DonHang", "SanPham", "NguoiDung", "DoanhThu"));
        adminDashboard.setAllowedActions(Arrays.asList("VIEW_ANALYTICS", "EXPORT_REPORT"));
        adminDashboard.setNavigablePages(Arrays.asList("/admin/orders", "/admin/inventory", "/admin/users", "/admin/products", "/admin/financial-pnl"));
        register(adminDashboard);
        pagesByPath.put("/admin", adminDashboard);

        PageInfo adminOrders = new PageInfo("/admin/orders", "Quản Lý Đơn Hàng Admin", "Duyệt đơn hàng, kiểm tra chi tiết thanh toán, cập nhật trạng thái đơn (Chờ xác nhận -> Đang xử lý -> Đang giao hàng -> Hoàn thành) và hủy đơn.");
        adminOrders.setAllowedRoles(Arrays.asList("Admin"));
        adminOrders.setFeatures(Arrays.asList("Lọc đơn theo trạng thái", "Cập nhật trạng thái đơn theo State Machine", "Xem chi tiết người nhận"));
        adminOrders.setRelatedEntities(Arrays.asList("DonHang", "ThanhToan"));
        adminOrders.setAllowedActions(Arrays.asList("UPDATE_ORDER_STATUS", "CANCEL_ORDER"));
        adminOrders.setNavigablePages(Arrays.asList("/admin/dashboard", "/admin/inventory"));
        register(adminOrders);

        PageInfo adminInventory = new PageInfo("/admin/inventory", "Quản Lý Tồn Kho Admin", "Kiểm soát số lượng tồn kho từng mẫu vợt cầu lông, cập nhật nhanh số lượng tồn và cảnh báo sản phẩm sắp hết hàng.");
        adminInventory.setAllowedRoles(Arrays.asList("Admin"));
        adminInventory.setFeatures(Arrays.asList("Xem tồn kho thực tế", "Cập nhật nhanh số lượng tồn", "Lọc sản phẩm dưới ngưỡng an toàn"));
        adminInventory.setRelatedEntities(Arrays.asList("SanPham"));
        adminInventory.setAllowedActions(Arrays.asList("QUICK_UPDATE_STOCK"));
        adminInventory.setNavigablePages(Arrays.asList("/admin/dashboard", "/admin/products"));
        register(adminInventory);

        PageInfo adminUsers = new PageInfo("/admin/users", "Quản Lý Người Dùng Admin", "Danh sách toàn bộ tài khoản thành viên, phân quyền vai trò Admin/Customer, cập nhật thông tin và khóa tài khoản.");
        adminUsers.setAllowedRoles(Arrays.asList("Admin"));
        adminUsers.setFeatures(Arrays.asList("Tìm kiếm thành viên", "Phân quyền quản trị", "Cập nhật địa chỉ 3 cấp của user"));
        adminUsers.setRelatedEntities(Arrays.asList("NguoiDung"));
        adminUsers.setAllowedActions(Arrays.asList("UPDATE_USER_ROLE", "LOCK_USER"));
        adminUsers.setNavigablePages(Arrays.asList("/admin/dashboard"));
        register(adminUsers);

        PageInfo adminProducts = new PageInfo("/admin/products", "Quản Lý Sản Phẩm Admin", "Thêm, sửa, xóa sản phẩm vợt cầu lông, quản lý giá bán, tồn kho và thông số kỹ thuật.");
        adminProducts.setAllowedRoles(Arrays.asList("Admin"));
        adminProducts.setFeatures(Arrays.asList("Lọc sản phẩm theo danh mục & trạng thái", "Thêm/Sửa vợt kèm upload ảnh sản phẩm", "Kích hoạt/Ẩn và xuất danh sách sản phẩm"));
        adminProducts.setNavigablePages(Arrays.asList("/admin/inventory", "/admin/categories", "/admin/dashboard"));
        register(adminProducts);

        PageInfo adminPayments = new PageInfo("/admin/payments", "Quản Lý Thanh Toán Admin", "Đối soát và duyệt các giao dịch thanh toán của khách hàng.");
        adminPayments.setAllowedRoles(Arrays.asList("Admin"));
        adminPayments.setFeatures(Arrays.asList("Xem danh sách giao dịch COD & VietQR", "Xác nhận thanh toán hoặc từ chối giao dịch"));
        adminPayments.setNavigablePages(Arrays.asList("/admin/orders", "/admin/invoices", "/admin/dashboard"));
        register(adminPayments);

        PageInfo adminStringing = new PageInfo("/admin/stringing", "Quản Lý Phiếu Căng Cước Admin", "Điều phối kỹ thuật viên và cập nhật tiến độ các phiếu căng vợt.");
        adminStringing.setAllowedRoles(Arrays.asList("Admin"));
        adminStringing.setFeatures(Arrays.asList("Lọc phiếu theo trạng thái chờ báo giá/đang đan/hoàn thành", "Báo giá dây cước + công thợ & phân công KTV", "Cập nhật tiến độ căng cước"));
        adminStringing.setNavigablePages(Arrays.asList("/admin/dashboard", "/technician"));
        register(adminStringing);
        pagesByPath.put("/admin/dancuoc", adminStringing);

        PageInfo adminWarranty = new PageInfo("/admin/warranty", "Quản Lý Bảo Hành Admin", "Thẩm định và cập nhật trạng thái hồ sơ bảo hành Laser FRS.");
        adminWarranty.setAllowedRoles(Arrays.asList("Admin"));
        adminWarranty.setFeatures(Arrays.asList("Tìm kiếm theo Serial hoặc Mã phiếu BH", "Cấp bảo hành mới & cập nhật kết quả thẩm định", "Ghi nhận ngày hẹn trả"));
        adminWarranty.setNavigablePages(Arrays.asList("/admin/dashboard", "/admin/orders"));
        register(adminWarranty);
        pagesByPath.put("/admin/baohanh", adminWarranty);

        PageInfo adminDiscounts = new PageInfo("/admin/discounts", "Quản Lý Mã Giảm Giá Admin", "Tạo, chỉnh sửa và xóa mã voucher khuyến mãi, Flash Sale hệ thống.");
        adminDiscounts.setAllowedRoles(Arrays.asList("Admin"));
        adminDiscounts.setFeatures(Arrays.asList("Tạo mã giảm giá theo % hoặc số tiền", "Thiết lập đơn tối thiểu, số lượng và thời gian Flash Sale"));
        adminDiscounts.setNavigablePages(Arrays.asList("/admin/dashboard", "/admin/orders"));
        register(adminDiscounts);

        PageInfo adminCategories = new PageInfo("/admin/categories", "Quản Lý Danh Mục Admin", "Quản lý danh mục thương hiệu vợt cầu lông chính hãng.");
        adminCategories.setAllowedRoles(Arrays.asList("Admin"));
        adminCategories.setFeatures(Arrays.asList("Thêm/Sửa/Xóa danh mục thương hiệu", "Liên kết nhanh sản phẩm thuộc danh mục"));
        register(adminCategories);

        PageInfo adminCustomer360 = new PageInfo("/admin/customer360", "Khách Hàng 360° Admin", "Tra cứu hồ sơ khách hàng toàn diện theo MST, Mã KH hoặc từ khóa kèm tổng hợp sản phẩm đã mua.");
        adminCustomer360.setAllowedRoles(Arrays.asList("Admin"));
        adminCustomer360.setFeatures(Arrays.asList("Tra cứu theo MST/ID/Từ khóa", "Xem chi tiết hóa đơn & đóng góp khách hàng"));
        adminCustomer360.setNavigablePages(Arrays.asList("/admin/users", "/admin/invoices", "/admin/dashboard"));
        register(adminCustomer360);
        pagesByPath.put("/admin/customer-360", adminCustomer360);

        PageInfo adminFinancialPnl = new PageInfo("/admin/financial-pnl", "Báo Cáo Tài Chính P&L Admin", "Tổng hợp doanh thu bán vợt, doanh thu dịch vụ căng cước và phân tích lợi nhuận (P&L).");
        adminFinancialPnl.setAllowedRoles(Arrays.asList("Admin"));
        adminFinancialPnl.setFeatures(Arrays.asList("Tổng hợp doanh thu vợt & căng cước", "Phân tích chi phí và lợi nhuận"));
        adminFinancialPnl.setNavigablePages(Arrays.asList("/admin/dashboard", "/admin/export"));
        register(adminFinancialPnl);
        pagesByPath.put("/admin/financial", adminFinancialPnl);
        pagesByPath.put("/admin/pnl", adminFinancialPnl);

        PageInfo adminInvoices = new PageInfo("/admin/invoices", "Quản Lý Hóa Đơn Admin", "Tra cứu, lọc trạng thái và xem chi tiết snapshot hóa đơn điện tử VAT toàn hệ thống.");
        adminInvoices.setAllowedRoles(Arrays.asList("Admin"));
        adminInvoices.setFeatures(Arrays.asList("Tìm kiếm theo mã đơn, MST hoặc khách hàng", "Xuất PDF/Word hóa đơn VAT"));
        register(adminInvoices);

        PageInfo adminRewards = new PageInfo("/admin/rewards", "Quản Lý Điểm Thưởng VIP Admin", "Xem, đồng bộ và cập nhật điểm thưởng thành viên cho từng khách hàng.");
        adminRewards.setAllowedRoles(Arrays.asList("Admin"));
        adminRewards.setFeatures(Arrays.asList("Đồng bộ điểm thưởng tự động theo chi tiêu", "Điều chỉnh điểm thưởng thành viên"));
        register(adminRewards);

        PageInfo adminBanners = new PageInfo("/admin/banners", "Quản Lý Banner Admin", "Thêm, sửa, xóa banner quảng cáo trang chủ.");
        adminBanners.setAllowedRoles(Arrays.asList("Admin"));
        adminBanners.setFeatures(Arrays.asList("Thêm/Sửa/Xóa banner trang chủ", "Bật/Tắt hiển thị banner"));
        register(adminBanners);

        PageInfo adminNews = new PageInfo("/admin/news", "Quản Lý Tin Tức Admin", "Quản lý bài viết tin tức và kiến thức cầu lông.");
        adminNews.setAllowedRoles(Arrays.asList("Admin"));
        adminNews.setFeatures(Arrays.asList("Đăng bài viết mới, chỉnh sửa nội dung & hình ảnh"));
        register(adminNews);

        PageInfo adminReviews = new PageInfo("/admin/reviews", "Quản Lý Đánh Giá Admin", "Kiểm duyệt các đánh giá và bình luận sản phẩm của khách hàng.");
        adminReviews.setAllowedRoles(Arrays.asList("Admin"));
        adminReviews.setFeatures(Arrays.asList("Xem và kiểm duyệt đánh giá 1-5 sao của khách hàng"));
        register(adminReviews);

        PageInfo adminContacts = new PageInfo("/admin/contacts", "Quản Lý Liên Hệ Admin", "Tiếp nhận và phản hồi tin nhắn liên hệ từ khách hàng.");
        adminContacts.setAllowedRoles(Arrays.asList("Admin"));
        adminContacts.setFeatures(Arrays.asList("Theo dõi tin nhắn liên hệ & đánh dấu đã xử lý"));
        register(adminContacts);

        PageInfo adminWishlists = new PageInfo("/admin/wishlists", "Thống Kê Yêu Thích Admin", "Theo dõi sản phẩm được khách hàng lưu yêu thích nhiều nhất.");
        adminWishlists.setAllowedRoles(Arrays.asList("Admin"));
        adminWishlists.setFeatures(Arrays.asList("Xem bảng thống kê sản phẩm được lưu yêu thích"));
        register(adminWishlists);

        PageInfo adminLogs = new PageInfo("/admin/logs", "Nhật Ký Hệ Thống (Audit Logs)", "Theo dõi toàn bộ thao tác thay đổi dữ liệu và xuất file CSV theo bảng/ngày.");
        adminLogs.setAllowedRoles(Arrays.asList("Admin"));
        adminLogs.setFeatures(Arrays.asList("Lọc theo bảng/từ khóa/ngày", "Xuất file CSV (?action=export)"));
        register(adminLogs);

        PageInfo adminExport = new PageInfo("/admin/export", "Xuất Dữ Liệu CSV Admin", "Xuất báo cáo đơn hàng (?type=orders), người dùng (?type=users) và doanh thu (?type=revenue) định dạng CSV.");
        adminExport.setAllowedRoles(Arrays.asList("Admin"));
        adminExport.setFeatures(Arrays.asList("Xuất CSV đơn hàng, thành viên hoặc doanh thu"));
        register(adminExport);

        PageInfo technician = new PageInfo("/technician", "Bàn Làm Việc Kỹ Thuật Viên", "Quản lý phiếu căng cước BWF (tiếp nhận, đang đan, hoàn thành, trả khách) và thẩm định bảo hành được phân công.");
        technician.setAllowedRoles(Arrays.asList("Admin", "Technician"));
        technician.setFeatures(Arrays.asList("Cập nhật trạng thái & kiểu đan 2/4 nút/Haribito", "Cập nhật số kg căng thực tế", "Thẩm định hồ sơ bảo hành & ngày hẹn trả"));
        register(technician);
        pagesByPath.put("/technician/workbench", technician);
        pagesByPath.put("/technician/tasks", technician);
    }

    public void register(PageInfo page) {
        if (page != null && page.getUrl() != null) {
            pagesByPath.put(page.getUrl(), page);
        }
    }

    public PageInfo getPage(String path) {
        return getPage(path, null);
    }

    public PageInfo getPage(String path, String contextPath) {
        if (path == null) return null;
        String cleanPath = path.trim();
        if (cleanPath.isEmpty()) return null;

        if (contextPath != null && !contextPath.trim().isEmpty()) {
            String normalizedCtx = contextPath.trim();
            if (cleanPath.startsWith(normalizedCtx + "/") || cleanPath.equals(normalizedCtx)) {
                cleanPath = cleanPath.substring(normalizedCtx.length());
            }
        }
        // Xóa prefix phổ biến hoặc phiên bản nếu có
        if (cleanPath.startsWith("/shop/") || cleanPath.equals("/shop")) {
            cleanPath = cleanPath.substring(5);
        } else if (cleanPath.startsWith("/v1/") || cleanPath.startsWith("/v2/")) {
            cleanPath = cleanPath.substring(3);
        } else if (cleanPath.equals("/v1") || cleanPath.equals("/v2")) {
            cleanPath = "/home";
        }
        if (cleanPath.isEmpty()) {
            cleanPath = "/";
        }
        if (cleanPath.length() > 1 && cleanPath.endsWith("/")) {
            cleanPath = cleanPath.substring(0, cleanPath.length() - 1);
        }

        PageInfo direct = resolveCleanPath(cleanPath);
        if (direct != null) {
            return direct;
        }

        // Hỗ trợ ứng dụng deploy dưới bất kỳ contextPath nào (VD: /Java_web_mvc/checkout -> /checkout)
        int secondSlash = cleanPath.indexOf('/', 1);
        if (secondSlash > 0) {
            String strippedPrefix = cleanPath.substring(secondSlash);
            PageInfo fallback = resolveCleanPath(strippedPrefix);
            if (fallback != null) {
                return fallback;
            }
        }
        return null;
    }

    private PageInfo resolveCleanPath(String cleanPath) {
        if (cleanPath.startsWith("/info")) {
            if (cleanPath.contains("page=contact")) return pagesByPath.get("/info?page=contact");
            if (cleanPath.contains("page=warranty")) return pagesByPath.get("/info?page=warranty");
            if (cleanPath.contains("page=support")) return pagesByPath.get("/info?page=support");
            if (cleanPath.contains("page=about")) return pagesByPath.get("/info?page=about");
            if (cleanPath.contains("page=privacy")) return pagesByPath.get("/info?page=privacy");
            if (cleanPath.contains("page=terms")) return pagesByPath.get("/info?page=terms");
        }
        int queryIdx = cleanPath.indexOf('?');
        String basePath = queryIdx > 0 ? cleanPath.substring(0, queryIdx) : cleanPath;
        if (basePath.length() > 1 && basePath.endsWith("/")) {
            basePath = basePath.substring(0, basePath.length() - 1);
        }
        return pagesByPath.get(basePath);
    }

    public Collection<PageInfo> getAllPages() {
        return Collections.unmodifiableCollection(pagesByPath.values());
    }

    public boolean pageExists(String path) {
        return getPage(path) != null;
    }
}
