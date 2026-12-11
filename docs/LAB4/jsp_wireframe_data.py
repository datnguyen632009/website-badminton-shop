# -*- coding: utf-8 -*-
"""
Dữ liệu Đặc tả Chi tiết Giao diện & Bản vẽ ASCII Wireframe
Quét và trích xuất chính xác 100% từ các tệp JSP thực tế trong src/main/webapp/
Phục vụ cho Lab4.docx (Bài 5) và Báo Cáo JAVA1.docx (Chương II Mục 3).
"""

SCREENS_DATA = [
    {
        "id": "5.1",
        "title": "Trang chủ & Khám phá AI Matchmaker",
        "jsp_rel": "src/main/webapp/views/client/home_v2.jsp",
        "url_servlet": "GET /home (com.javaweb.controller.HomeController / HomeServlet)",
        "actor": "Khách vãng lai (Guest), Khách hàng (Customer), Quản trị viên (Admin)",
        "ui_style": "Bootstrap 5.3, Dark Cyberpunk Theme (V2) & Light Corporate (V1) qua ViewResolver, nền đen xám than (#0F172A), viền xanh navy (#1B365D), cam neon (#FF6B00), card sản phẩm kính mờ (glassmorphism).",
        "layout_zones": (
            "1. Vùng Header & Topbar: Logo 'SMASH VIP 2026', hotline, nút chuyển đổi giao diện V1/V2, giỏ hàng, đăng nhập/đăng ký.\n"
            "2. Vùng Navbar: Menu chính (Trang chủ, Sản phẩm, Tra cứu đơn, Hóa đơn, Bảo hành, Liên hệ showroom).\n"
            "3. Vùng Hero Banner Carousel: Slider banner quảng cáo từ CSDL (${banners}) kèm nút 'BẮT ĐẦU TRẮC NGHIỆM AI NGAY'.\n"
            "4. Vùng Bộ lọc Thương hiệu nhanh: Dải tab lọc theo hãng (.king-filter-tab: All, Yonex, Victor, Li-Ning, Mizuno, Apacs).\n"
            "5. Vùng Lưới Sản phẩm Nổi bật: Grid 4 cột (.row > .col-lg-3 .col-md-6) duyệt qua ${featuredProducts}.\n"
            "6. Vùng Footer: 4 cột thông tin liên hệ, giấy phép kinh doanh, chính sách bảo hành và đăng ký nhận bản tin."
        ),
        "ascii_wireframe": (
            "┌─────────────────────────────────────────────────────────────────────────────────────────┐\n"
            "│ [1] LOGO SMASH VIP 2026   │ [2] [Input Search: Tim kiem vot...] [Btn] │ [3] Gio hang (${cnt})  [Dang nhap] │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [4] MENU: [Trang chu]  [San pham]  [Vot Yonex]  [Vot Victor]  [Vot Li-Ning]  [Bao hanh Laser]  [Lien he] │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [5] HERO BANNER CAROUSEL (${banners})                                                   │\n"
            "│     \"YONEX ASTROX 100ZZ KURENAI - UY LUC SAM SET TRONG TUNG CU DAP\"                     │\n"
            "│     [6] [Button: BAT DAU TRAC NGHIEM AI 30s]      [Button: XEM BO SUU TAP HOT]          │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [7] BO LOC HANG: [Tat ca]  [Yonex Pro]  [Victor Speed]  [Li-Ning Attack]  [Mizuno]  [Apacs] │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [8] LUOI SAN PHAM NOI BAT (Grid .row > .col-lg-3):                                      │\n"
            "│ ┌────────────────────┐ ┌────────────────────┐ ┌────────────────────┐ ┌────────────────────┐ │\n"
            "│ │ [Card Vot Yonex]   │ │ [Card Vot Victor]  │ │ [Card Vot Li-Ning] │ │ [Card Vot Mizuno]  │ │\n"
            "│ │ Anh: ${p.anhChinh} │ │ Anh: ${p.anhChinh} │ │ Anh: ${p.anhChinh} │ │ Anh: ${p.anhChinh} │ │\n"
            "│ │ Gia: 4.150.000d    │ │ Gia: 3.890.000d    │ │ Gia: 3.450.000d    │ │ Gia: 2.990.000d    │ │\n"
            "│ │ [Btn: Them Gio] [9]│ │ [Btn: Them Gio] [9]│ │ [Btn: Them Gio] [9]│ │ [Btn: Them Gio] [9]│ │\n"
            "│ └────────────────────┘ └────────────────────┘ └────────────────────┘ └────────────────────┘ │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [10] FOOTER: Showroom TP.HCM │ Hotline 0914.340.309 │ Giay phep KD │ Chinh sach Doi tra │\n"
            "└─────────────────────────────────────────────────────────────────────────────────────────┘"
        ),
        "elements": [
            ("[1]", "Logo thương hiệu SMASH VIP", "Link / Image", "href='${pageContext.request.contextPath}/home'", "Hiển thị cố định tại Header", "Chuyển hướng về trang chủ hệ thống"),
            ("[2]", "Ô tìm kiếm nhanh sản phẩm", "Textbox + Submit", "id='searchKeyword', name='keyword', action='/products'", "placeholder='Tìm kiếm vợt...'", "Gửi GET /products?keyword=... để lọc danh sách sản phẩm"),
            ("[3]", "Nút Giỏ hàng & Badge số lượng", "Link + Badge", "href='${pageContext.request.contextPath}/cart', ${fn:length(cart)}", "Hiển thị số lượng mặt hàng trong session", "Chuyển đến màn hình giỏ hàng /cart"),
            ("[4]", "Thanh Menu điều hướng chính", "Nav Link Component", "class='nav-link', href='/products?brand=...'", "Bao gồm 7 mục điều hướng chuẩn", "Lọc sản phẩm theo thương hiệu hoặc mở trang tiện ích"),
            ("[5]", "Slider Banner quảng cáo", "Carousel Component", "id='heroBannerCarousel', data-bs-ride='carousel'", "Lặp qua danh sách ${banners}", "Tự động trượt banner sau 5 giây hoặc click prev/next"),
            ("[6]", "Nút Trắc nghiệm AI Matchmaker", "Button Modal", "data-bs-toggle='modal', data-bs-target='#aiMatchmakerModal'", "Nút metallic button viền vàng neon", "Mở popup trắc nghiệm AI chọn vợt phù hợp lực cổ tay"),
            ("[7]", "Bộ lọc Thương hiệu nhanh", "Filter Tab Button", "class='king-filter-tab', onclick='filterHomeProducts(brand)'", "Các giá trị: all, Yonex, Victor, Li-Ning...", "Gọi hàm JavaScript filterHomeProducts() lọc DOM tức thì"),
            ("[8]", "Lưới thẻ sản phẩm nổi bật", "Card Grid Component", "class='product-card', c:forEach items='${featuredProducts}'", "Hiển thị ảnh, tên, giá bán và nhãn HOT", "Click vào thẻ để chuyển tới /product/detail?id=${p.maSanPham}"),
            ("[9]", "Nút Thêm vào giỏ hàng nhanh", "Form Button (POST)", "form action='/cart', name='action' value='add', productId='${p.id}'", "Kèm csrfToken, quantity mặc định là 1", "Gửi AJAX/POST cập nhật giỏ hàng và tăng badge giỏ"),
            ("[10]", "Chân trang Footer 4 cột", "Footer Layout Component", "<footer>, class='site-footer-v2'", "Chứa bản quyền, chính sách và liên kết", "Điều hướng đến các trang chính sách bảo hành, đổi trả")
        ]
    },
    {
        "id": "5.2",
        "title": "Cổng Đăng nhập người dùng & Khóa Brute-force",
        "jsp_rel": "src/main/webapp/views/client/login_v2.jsp",
        "url_servlet": "GET /login (Hiển thị form) & POST /login (AuthServlet.java)",
        "actor": "Khách vãng lai, Khách hàng, Quản trị viên, Kỹ thuật viên",
        "ui_style": "Khung đăng nhập Card căn giữa (Centered Box), viền ánh sáng xanh cyan neon, biểu tượng mắt ẩn hiện mật khẩu, banner cảnh báo lỗi đỏ gradient.",
        "layout_zones": (
            "1. Vùng Tiêu đề & Thông báo: Logo SMASH VIP, tiêu đề 'ĐĂNG NHẬP HỆ THỐNG' và khối alert lỗi (${error}).\n"
            "2. Vùng Biểu mẫu Form: Ô nhập Email/Username, ô nhập Mật khẩu kèm nút ẩn hiện, checkbox Ghi nhớ đăng nhập.\n"
            "3. Vùng Hành động: Nút 'ĐĂNG NHẬP NGAY' (type=submit) và liên kết 'Quên mật khẩu?'.\n"
            "4. Vùng Chuyển hướng: Liên kết 'Chưa có tài khoản? Đăng ký ngay' (/register)."
        ),
        "ascii_wireframe": (
            "┌─────────────────────────────────────────────────────────────────┐\n"
            "│                      CỔNG ĐĂNG NHẬP HỆ THỐNG                    │\n"
            "├─────────────────────────────────────────────────────────────────┤\n"
            "│  [1] THÔNG BÁO LỖI: ${not empty error ? error : ''}              │\n"
            "│                                                                 │\n"
            "│  [2] Ô NHẬP TÀI KHOẢN:                                          │\n"
            "│  [Input: Email hoặc Tên đăng nhập ...........................]  │\n"
            "│                                                                 │\n"
            "│  [3] Ô NHẬP MẬT KHẨU:                                           │\n"
            "│  [Input: Mật khẩu bảo mật ............................] [Ẩn/Hiện]│\n"
            "│                                                                 │\n"
            "│  [4] [X] Ghi nhớ đăng nhập 7 ngày       [5] [Quên mật khẩu?]    │\n"
            "│                                                                 │\n"
            "│  [6] [BUTTON: ĐĂNG NHẬP NGAY (POST /login)]                     │\n"
            "│                                                                 │\n"
            "│  [7] LIÊN KẾT: Chưa có tài khoản? [Đăng ký thành viên mới ngay] │\n"
            "└─────────────────────────────────────────────────────────────────┘"
        ),
        "elements": [
            ("[1]", "Thông báo lỗi / Khóa Brute-force", "Alert Banner", "class='alert alert-danger', c:if test='${not empty error}'", "Tự động ẩn nếu không có lỗi", "Hiển thị thông báo sai mật khẩu hoặc cảnh báo khóa tài khoản"),
            ("[2]", "Ô nhập Email / Tên đăng nhập", "Textbox", "id='email', name='email', type='text'", "required, placeholder='Email hoặc Tên đăng nhập'", "Nhận diện người dùng theo Email RFC hoặc Username"),
            ("[3]", "Ô nhập Mật khẩu tài khoản", "Password Textbox", "id='password', name='password', type='password'", "required, placeholder='Mật khẩu bảo mật'", "Tiếp nhận mật khẩu để băm PBKDF2 đối soát CSDL"),
            ("[4]", "Hộp chọn Ghi nhớ Đăng nhập", "Checkbox", "id='rememberMe', name='rememberMe', type='checkbox'", "Mặc định không chọn (unchecked)", "Nếu chọn, lưu HttpOnly Cookie thời hạn 7 ngày"),
            ("[5]", "Liên kết Quên mật khẩu", "Link", "href='${pageContext.request.contextPath}/forgot-password'", "Văn bản màu xanh neon", "Chuyển tới quy trình cấp lại mật khẩu qua OTP email"),
            ("[6]", "Nút Đăng nhập hệ thống", "Submit Button", "type='submit', class='btn btn-cyber-primary w-100'", "Disabled khi đang xử lý submit", "Gửi POST /login; nếu hợp lệ chuyển tới /home hoặc /admin"),
            ("[7]", "Liên kết Đăng ký tài khoản", "Link", "href='${pageContext.request.contextPath}/register'", "Văn bản nổi bật cuối form", "Chuyển sang màn hình tạo tài khoản khách hàng mới")
        ]
    },
    {
        "id": "5.3",
        "title": "Biểu mẫu Đăng ký tài khoản (Độ tuổi >= 18 & Đồng bộ MST/CCCD)",
        "jsp_rel": "src/main/webapp/views/client/register_v2.jsp",
        "url_servlet": "GET /register (Mở form) & POST /register (RegisterServlet.java)",
        "actor": "Khách vãng lai (Guest)",
        "ui_style": "Form đa trường 2 cột (.row > .col-md-6), xác thực realtime phía client bằng JavaScript Enterprise Validator, tích hợp dropdown địa giới 34 Tỉnh/3.321 Xã.",
        "layout_zones": (
            "1. Vùng Tiêu đề & Cảnh báo pháp lý: Header 'ĐĂNG KÝ THÀNH VIÊN' và ghi chú yêu cầu đủ 18 tuổi.\n"
            "2. Vùng Thông tin Định danh: Họ tên, Số điện thoại (kiểm tra trùng CSDL), Email đăng nhập.\n"
            "3. Vùng Xác thực Thuế & CCCD: Số CCCD (9-12 số), nút 'Đồng bộ sang MST', ô Mã số thuế.\n"
            "4. Vùng Ngày sinh & Mật khẩu: Ngày sinh (type=date kiểm tra >= 18 tuổi), Mật khẩu, Xác nhận mật khẩu.\n"
            "5. Vùng Địa chỉ 2 Cấp: Tỉnh/Thành phố (34 đơn vị), Quận/Huyện/Phường xã (3.321 đơn vị), Địa chỉ chi tiết.\n"
            "6. Vùng Nút Đăng ký: Checkbox đồng ý điều khoản và nút submit 'HOÀN TẤT ĐĂNG KÝ TÀI KHOẢN'."
        ),
        "ascii_wireframe": (
            "┌─────────────────────────────────────────────────────────────────────────────────────────┐\n"
            "│                            BIỂU MẪU ĐĂNG KÝ THÀNH VIÊN                                  │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│  [1] Họ và tên: [Input: Họ tên đầy đủ...]    │ [2] Số điện thoại: [Input: 09xxxxxxxx...]│\n"
            "│  [3] Email: [Input: email@domain.com...]     │ [4] CCCD: [Input: 12 số...] [Btn Đồng bộ]│\n"
            "│  [5] Mã số thuế: [Input: MST cá nhân/DN...]  │ [6] Ngày sinh: [Date: YYYY-MM-DD (>=18T)]│\n"
            "│  [7] Mật khẩu: [Input: Mật khẩu >= 8 ký tự.] │ [8] Nhập lại MK: [Input: Khớp mật khẩu..]│\n"
            "│  [9] Tỉnh/Thành phố: [Select: 34 Tỉnh/TP...] │ [10] Phường/Xã: [Select: 3.321 Xã/Phường]│\n"
            "│  [11] Địa chỉ chi tiết: [Input: Số nhà, ngõ, tên đường cụ thể..........................]│\n"
            "│  [12] [X] Tôi đồng ý với Điều khoản sử dụng và Chính sách bảo mật thông tin             │\n"
            "│  [13] [BUTTON: HOÀN TẤT ĐĂNG KÝ TÀI KHOẢN (POST /register)]                             │\n"
            "└─────────────────────────────────────────────────────────────────────────────────────────┘"
        ),
        "elements": [
            ("[1]", "Họ và tên khách hàng", "Textbox", "name='fullName', class='form-control-enterprise'", "required, placeholder='Vui lòng nhập họ và tên'", "Lưu trường HoTen trong bảng NGUOI_DUNG"),
            ("[2]", "Số điện thoại di động", "Tel Textbox", "name='phone', pattern='^0\\d{9,10}$'", "required, placeholder='09xxxxxxxx'", "Kiểm tra định dạng và chống trùng lặp trong CSDL"),
            ("[3]", "Địa chỉ Email", "Email Textbox", "name='email', type='email'", "required, kiểm tra định dạng RFC", "Tên đăng nhập chính thức của tài khoản"),
            ("[4]", "Số Căn cước công dân (CCCD)", "Textbox", "name='cccd', id='cccdInput'", "Độ dài 9 đến 12 ký tự số", "Định danh khách hàng điện tử"),
            ("[5]", "Mã số thuế & Nút Đồng bộ", "Textbox + Button", "name='maSoThue', id='mstInput', id='btnSyncMst'", "Tự động điền khi bấm 'Đồng bộ theo CCCD'", "Phục vụ xuất hóa đơn điện tử VAT"),
            ("[6]", "Ngày sinh (Xác minh 18+)", "Date Picker", "name='dob', type='date', id='dobInput'", "required, tính toán tuổi hiện tại >= 18", "Chặn người dùng dưới 18 tuổi tạo tài khoản"),
            ("[7]", "Mật khẩu bảo mật", "Password Textbox", "name='password', minlength='8'", "required, gồm chữ hoa, số và ký tự đặc biệt", "Băm bảo mật PBKDF2WithHmacSHA256 (210.000 vòng)"),
            ("[8]", "Xác nhận mật khẩu", "Password Textbox", "name='confirmPassword'", "required, phải trùng khớp với trường mật khẩu", "Báo lỗi trực quan nếu hai mật khẩu không khớp"),
            ("[9]", "Tỉnh / Thành phố", "Select Box", "id='provinceSelect', name='province'", "required, nạp danh mục 34 Tỉnh chuẩn 2025", "Kích hoạt sự kiện onchange tải danh sách Phường/Xã"),
            ("[10]", "Phường / Xã", "Select Box", "id='wardSelect', name='ward'", "required, tự động lọc theo Tỉnh đã chọn", "Đồng bộ mã địa giới hành chính"),
            ("[11]", "Địa chỉ nhà chi tiết", "Textbox", "name='detailAddress'", "required, placeholder='Số nhà, tên đường...'", "Ghi nhận địa chỉ nhận hàng mặc định"),
            ("[12]", "Đồng ý điều khoản", "Checkbox", "id='agreeTerms', name='agreeTerms'", "required (phải tick mới cho đăng ký)", "Xác nhận cam kết người dùng"),
            ("[13]", "Nút Hoàn tất Đăng ký", "Submit Button", "type='submit', class='btn-register-submit'", "Gửi POST /register", "Tạo tài khoản và tự động đăng nhập chuyển về /home")
        ]
    },
    {
        "id": "5.4",
        "title": "Chi tiết Sản phẩm & Phòng đan cước kỹ thuật Yonex",
        "jsp_rel": "src/main/webapp/views/client/product_detail_v2.jsp",
        "url_servlet": "GET /product/detail?id=... (ProductDetailServlet.java)",
        "actor": "Khách vãng lai, Khách hàng",
        "ui_style": "Khung thư viện ảnh Lightbox đa chiều bên trái (col-lg-6), khối thông số kỹ thuật và phòng chọn lực căng cước Yonex bên phải (col-lg-6).",
        "layout_zones": (
            "1. Vùng Thư viện ảnh (Gallery): Ảnh phóng to độ nét cao, dải thumbnail góc chụp khung/đũa/cán vợt.\n"
            "2. Vùng Thông số Kỹ thuật: Tên vợt, thương hiệu, giá niêm yết, tình trạng tồn kho, bảng thông số (3U/4U, độ cứng, điểm cân bằng).\n"
            "3. Vùng Phòng Đan Cước: 4 nút chọn nhanh mức căng (24, 26, 28, 30 lbs) và chọn loại dây cước.\n"
            "4. Vùng Hành động Mua hàng: Ô chọn số lượng, nút 'THÊM VÀO GIỎ HÀNG' và nút 'SO SÁNH THÔNG SỐ'.\n"
            "5. Vùng Đánh giá Khách hàng: Form gửi bình luận đánh giá sao và danh sách bình luận đã duyệt."
        ),
        "ascii_wireframe": (
            "┌─────────────────────────────────────────────────────────────────────────────────────────┐\n"
            "│ [1] ANH PHONG TO SAN PHAM (${product.anhChinh}) │ [3] TEN VOT: ${product.tenSanPham}    │\n"
            "│     ┌─────────────────────────────────────────┐ │ [4] GIA BAN: ${product.gia} VNĐ       │\n"
            "│     │                                         │ │ [5] TON KHO: ${product.soLuongTon} Cay│\n"
            "│     │          HINH ANH CHI TIET              │ ├───────────────────────────────────────┤\n"
            "│     │                                         │ │ [6] THONG SO KY THUAT:                │\n"
            "│     └─────────────────────────────────────────┘ │ - Trong luong: 4U (83g) │ Chu vi: G5  │\n"
            "│ [2] THUMBNAIL: [Anh 1] [Anh 2] [Anh 3] [Btn Zoom] │ - Do cung: Cung (Stiff) │ Diem CB: 305mm│\n"
            "├─────────────────────────────────────────────────┼───────────────────────────────────────┤\n"
            "│                                                 │ [7] PHONG DAN CUOC DIEN TU YONEX:     │\n"
            "│                                                 │ [Btn: 24 lbs] [Btn: 26 lbs]           │\n"
            "│                                                 │ [Btn: 28 lbs] [Btn: 30 lbs]           │\n"
            "│                                                 │ [8] Loai cuoc: [Select: BG65 / BG80..]│\n"
            "│                                                 │ [9] So luong: [ - ] [ 1 ] [ + ]       │\n"
            "│                                                 │ [10] [BUTTON: THEM VAO GIO HANG]      │\n"
            "│                                                 │ [11] [BUTTON: SO SANH THONG SO VOT]   │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [12] KHU VUC DANH GIA & BINH LUAN KHACH HANG (${reviews})                                │\n"
            "└─────────────────────────────────────────────────────────────────────────────────────────┘"
        ),
        "elements": [
            ("[1]", "Ảnh đại diện lớn phóng to", "Image Viewer", "id='mainProductImg', src='${product.anhChinh}'", "Ảnh độ phân giải cao", "Click mở lightbox xem toàn màn hình"),
            ("[2]", "Dải ảnh thu nhỏ đa góc chụp", "Thumbnail Strip", "class='thumb-img', onclick='switchImage(this)'", "Chứa từ 2 đến 5 ảnh chi tiết", "Thay thế ảnh chính hiển thị khi click chuột"),
            ("[3]", "Tên vợt & Mã sản phẩm", "Heading / Label", "${product.tenSanPham}, mã #${product.maSanPham}", "Font chữ lớn, in đậm nổi bật", "Hiển thị tên đầy đủ của dòng vợt chính hãng"),
            ("[4]", "Đơn giá bán niêm yết", "Price Badge", "${product.giaFormatted} VNĐ", "Định dạng số theo chuẩn VNĐ", "Tự động cộng tiền cước nếu chọn thêm dịch vụ đan"),
            ("[5]", "Tình trạng tồn kho thực tế", "Stock Badge", "${product.soLuongTon > 0 ? 'Còn hàng' : 'Tạm hết'}", "Màu xanh lá cây nếu còn tồn kho", "Chặn nút mua hàng nếu sản phẩm hết tồn kho"),
            ("[6]", "Bảng đặc tính kỹ thuật vợt", "Specification Table", "Điểm cân bằng, trọng lượng, chất liệu khung", "Lấy từ bảng SAN_PHAM", "Cung cấp căn cứ kỹ thuật cho người chơi chọn vợt"),
            ("[7]", "Cụm nút chọn sức căng lbs", "Pill Buttons", "name='stringTension', value='24'..'30'", "4 mức khuyến nghị chuẩn thi đấu", "Lưu thông số yêu cầu đan vào giỏ hàng"),
            ("[8]", "Lựa chọn loại dây cước", "Select Box", "name='stringType', id='stringSelect'", "Bao gồm Yonex BG65, BG80 Power, Nanogy 98", "Cộng tiền dây cước vào tổng chi phí"),
            ("[9]", "Ô điều chỉnh số lượng mua", "Quantity Input", "id='qtyInput', name='quantity', min='1', max='${tonKho}'", "Mặc định là 1", "Tăng giảm số lượng sản phẩm dự kiến mua"),
            ("[10]", "Nút Thêm vào giỏ hàng", "Submit Button", "form id='addCartForm', action='/cart', method='POST'", "Kèm csrfToken và thông số đan cước", "Thêm sản phẩm vào giỏ và kích hoạt modal thông báo"),
            ("[11]", "Nút So sánh thông số vợt", "Form Button", "form action='/compare', method='POST', name='action' value='add'", "Lưu ID vợt vào danh sách so sánh", "Chuyển hướng người dùng sang trang so sánh /compare"),
            ("[12]", "Khu vực đánh giá & Sao", "Review Component", "form action='/review', method='POST', rating 1-5 sao", "Yêu cầu đã đăng nhập để gửi bình luận", "Lưu nhận xét thực tế từ người mua hàng")
        ]
    },
    {
        "id": "5.5",
        "title": "Giỏ hàng đồng bộ CSDL 1-1",
        "jsp_rel": "src/main/webapp/views/client/cart_v2.jsp",
        "url_servlet": "GET /cart (Xem giỏ) & POST /cart (Cập nhật, xóa dòng, xóa toàn bộ)",
        "actor": "Khách hàng (Customer), Khách vãng lai (lưu tạm Session)",
        "ui_style": "Bảng dữ liệu giỏ hàng full-width bên trái, cột tổng tiền thanh toán và mã giảm giá bên phải (.col-lg-8 và .col-lg-4).",
        "layout_zones": (
            "1. Vùng Bảng Giỏ hàng: Bảng liệt kê chi tiết các món hàng (ảnh, tên, đơn giá, ô +/- số lượng, thành tiền, nút xóa).\n"
            "2. Vùng Hành động Giỏ: Nút 'Tiếp tục mua sắm' và nút 'Xóa sạch giỏ hàng' (action=clear).\n"
            "3. Vùng Tóm tắt Đơn hàng: Tạm tính, phí vận chuyển (miễn phí), giảm giá voucher, tổng thanh toán.\n"
            "4. Vùng Nút Đặt hàng: Nút 'TIẾN HÀNH THANH TOÁN' chuyển sang /checkout."
        ),
        "ascii_wireframe": (
            "┌─────────────────────────────────────────────────────────────────────────────────────────┐\n"
            "│                                    GIỎ HÀNG CỦA BẠN                                     │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [1] BẢNG CHI TIẾT SẢN PHẨM TRONG GIỎ HÀNG:                                              │\n"
            "│ ┌────────────────────────────────────┬───────────┬──────────────┬───────────┬────────┐ │\n"
            "│ │ SẢN PHẨM & THÔNG SỐ                │ ĐƠN GIÁ   │ SỐ LƯỢNG     │ THÀNH TIỀN│ XÓA    │ │\n"
            "│ ├────────────────────────────────────┼───────────┼──────────────┼───────────┼────────┤ │\n"
            "│ │ [Ảnh] Yonex Astrox 100ZZ (Cước 28) │ 4.150.000d│ [2] [-] 1 [+]│ 4.150.000d│ [X] [3]│ │\n"
            "│ │ [Ảnh] Vợt Victor Thruster K Falcon │ 3.890.000d│ [2] [-] 2 [+]│ 7.780.000d│ [X] [3]│ │\n"
            "│ └────────────────────────────────────┴───────────┴──────────────┴───────────┴────────┘ │\n"
            "│ [4] [Button: Tiếp tục mua hàng]                 [5] [Button: Làm sạch giỏ hàng (Clear)] │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [6] KHỐI TỔNG THANH TOÁN:                                                               │\n"
            "│ - Tạm tính: 11.930.000 VNĐ                                                              │\n"
            "│ - Phí vận chuyển: MIỄN PHÍ (Đơn > 1.000.000 VNĐ)                                        │\n"
            "│ - TỔNG CỘNG THANH TOÁN: 11.930.000 VNĐ                                                  │\n"
            "│ [7] [BUTTON: TIẾN HÀNH THANH TOÁN CHUYỂN KHOẢN / COD (/checkout)]                       │\n"
            "└─────────────────────────────────────────────────────────────────────────────────────────┘"
        ),
        "elements": [
            ("[1]", "Bảng sản phẩm trong giỏ hàng", "Table Component", "class='cart-table', c:forEach items='${cart}'", "Tự động đồng bộ CSDL nếu đã đăng nhập", "Hiển thị danh sách đầy đủ các mặt hàng đã chọn"),
            ("[2]", "Bộ điều khiển tăng/giảm số lượng", "Input Group (+ / -)", "class='qty-input', onchange='updateCart(id, qty)'", "Số nguyên dương, tự động kiểm tra tồn kho", "Gửi AJAX/POST cập nhật lại số lượng và tổng tiền"),
            ("[3]", "Nút Xóa từng dòng sản phẩm", "Form Button (X)", "form action='/cart', name='action' value='remove', id='${sp.id}'", "Kèm csrfToken", "Loại bỏ mặt hàng cụ thể ra khỏi giỏ hàng"),
            ("[4]", "Nút Tiếp tục mua sắm", "Link Button", "href='${pageContext.request.contextPath}/products'", "Văn bản màu xám bạc", "Quay lại danh mục sản phẩm để chọn thêm đồ"),
            ("[5]", "Nút Làm sạch giỏ hàng", "Form Button", "form action='/cart', name='action' value='clear'", "Có hộp thoại confirm xác nhận", "Xóa toàn bộ các sản phẩm đang có trong giỏ"),
            ("[6]", "Bảng tóm tắt tài chính", "Summary Card", "Tạm tính, Phí ship, Giảm giá voucher", "Tính toán tự động theo thời gian thực", "Hiển thị tổng số tiền khách phải chi trả"),
            ("[7]", "Nút Tiến hành Thanh toán", "Link Button", "href='${pageContext.request.contextPath}/checkout'", "Nút màu vàng kim nổi bật", "Chuyển tiếp sang màn hình đặt hàng và thanh toán")
        ]
    },
    {
        "id": "5.6",
        "title": "Thanh toán VietQR Napas & Chống trùng đơn (Idempotency)",
        "jsp_rel": "src/main/webapp/views/client/checkout_v2.jsp",
        "url_servlet": "GET /checkout (Form thanh toán) & POST /checkout (CheckoutServlet.java)",
        "actor": "Khách hàng đã đăng nhập (Customer)",
        "ui_style": "Biểu mẫu 2 cột: Cột trái nhập thông tin nhận hàng 34 Tỉnh/3.321 Xã & MST; Cột phải mã VietQR Napas động và nút đặt hàng bảo vệ Idempotency Token.",
        "layout_zones": (
            "1. Vùng Thông tin Nhận hàng: Họ tên, Số điện thoại, Địa chỉ chi tiết, Tỉnh/Thành phố, Phường/Xã.\n"
            "2. Vùng Xuất hóa đơn VAT: Mã số thuế doanh nghiệp, Tên công ty, Email nhận hóa đơn điện tử .DOCX.\n"
            "3. Vùng Phương thức Thanh toán: 2 tùy chọn radio (Thanh toán khi nhận hàng COD, Chuyển khoản VietQR 24/7).\n"
            "4. Vùng Mã VietQR Tự động: Hiển thị mã QR ngân hàng kèm số tài khoản, số tiền và nội dung đơn tự động.\n"
            "5. Vùng Mã giảm giá & Đặt hàng: Ô nhập voucher, nút 'Áp dụng' và nút submit 'XÁC NHẬN ĐẶT HÀNG VIP'."
        ),
        "ascii_wireframe": (
            "┌─────────────────────────────────────────────────────────────────────────────────────────┐\n"
            "│                            THANH TOÁN ĐƠN HÀNG & VIETQR NAPAS                           │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [1] THÔNG TIN NHẬN HÀNG:                        │ [6] TÓM TẮT ĐƠN HÀNG & PHIẾU GIẢM GIÁ:│\n"
            "│ - Họ và tên: [Input: ${user.hoTen}...........]  │ - Tổng giá trị hàng: 11.930.000 VNĐ   │\n"
            "│ - Số điện thoại: [Input: ${user.soDienThoai}.]  │ - [7] Mã giảm giá: [Input: VOUCHER..] │\n"
            "│ - Tỉnh/TP: [Select: 34 Tỉnh/TP...............]  │       [Button: Áp Dụng]               │\n"
            "│ - Phường/Xã: [Select: 3.321 Phường/Xã........]  │ - Phí vận chuyển: 0 VNĐ (Freeship)    │\n"
            "│ - Địa chỉ: [Input: Số nhà, tên đường.........]  │ - TỔNG THANH TOÁN: 11.930.000 VNĐ     │\n"
            "├─────────────────────────────────────────────────┼───────────────────────────────────────┤\n"
            "│ [2] THÔNG TIN XUẤT HÓA ĐƠN VAT:                 │ [8] PHƯƠNG THỨC THANH TOÁN:           │\n"
            "│ - Mã số thuế: [Input: ${user.maSoThue}.......]  │ ( ) Thanh toán khi nhận hàng (COD)    │\n"
            "│ - Ghi chú đơn: [Textarea: Ghi chú giao hàng..]  │ (*) Chuyển khoản VietQR Napas 24/7    │\n"
            "├─────────────────────────────────────────────────┼───────────────────────────────────────┤\n"
            "│ [3] THẺ ẨN BẢO MẬT:                             │ [9] MÃ VIETQR THANH TOÁN TỰ ĐỘNG:     │\n"
            "│ - csrfToken: ${csrfToken}                       │     ┌───────────────────────────┐     │\n"
            "│ - checkoutToken: ${checkoutToken} (Idempotency) │     │   [MA VIETQR DONG 24/7]   │     │\n"
            "│ - idempotencyKey: UUID random một lần           │     └───────────────────────────┘     │\n"
            "│                                                 │     STK: 0914340309 - MB Bank         │\n"
            "│                                                 │ [10] [BUTTON: XÁC NHẬN ĐẶT HÀNG VIP]  │\n"
            "└─────────────────────────────────────────────────────────────────────────────────────────┘"
        ),
        "elements": [
            ("[1]", "Thông tin người nhận hàng", "Input Group", "name='fullName', name='phone', name='address'", "Tự động điền từ tài khoản đăng nhập", "Lưu thông tin giao nhận vào bảng DON_HANG"),
            ("[2]", "Thông tin xuất hóa đơn VAT", "Textbox + Textarea", "name='maSoThue', name='note'", "Hỗ trợ xuất file hóa đơn điện tử .DOCX", "Lưu mã số thuế để hạch toán thuế VAT"),
            ("[3]", "Khóa chống trùng lặp Idempotency", "Hidden Input", "name='checkoutToken', name='idempotencyKey'", "Sinh mã UUID ngẫu nhiên một lần", "Ngăn chặn khách nhấn đúp tạo 2 đơn hàng trùng"),
            ("[4]", "Token bảo mật chống CSRF", "Hidden Input", "name='csrfToken', value='${sessionScope.csrfToken}'", "Chuỗi token phiên bảo mật", "Bảo vệ giao dịch chống tấn công giả mạo"),
            ("[5]", "Dropdown 34 Tỉnh & 3.321 Xã", "Select Box Group", "id='provinceSelect', id='wardSelect'", "Chuẩn hóa địa giới hành chính", "Đảm bảo shipper giao đúng tuyến phường xã"),
            ("[6]", "Bảng tóm tắt tài chính", "Financial Summary", "Hiển thị tổng tiền, chiết khấu, VAT", "Cập nhật realtime", "Hiển thị số tiền chuẩn xác trước khi thanh toán"),
            ("[7]", "Ô nhập mã giảm giá & Nút áp dụng", "Textbox + Button", "name='couponCode', id='btnApplyCoupon'", "Kiểm tra hạn sử dụng và đơn tối thiểu", "Trừ trực tiếp tiền chiết khấu nếu mã hợp lệ"),
            ("[8]", "Chọn phương thức thanh toán", "Radio Group", "name='paymentMethod', value='COD' hoặc 'VIETQR'", "Mặc định chọn VietQR Napas", "Chuyển đổi giao diện hiển thị mã QR"),
            ("[9]", "Khung hiển thị mã VietQR động", "QR Canvas / Image", "Sinh theo chuẩn Napas247 VietQR", "Mã hóa số tiền và mã đơn hàng", "Khách quét app ngân hàng thanh toán tức thì"),
            ("[10]", "Nút Xác nhận Đặt hàng VIP", "Submit Button", "type='submit', id='btnSubmitCheckout'", "Kiểm tra validate đầy đủ trước khi gửi", "Thực thi giao dịch ACID lưu đơn và trừ kho")
        ]
    },
    {
        "id": "5.7",
        "title": "Quản trị Sản phẩm & Biểu mẫu Thêm/Sửa (Admin CRUD)",
        "jsp_rel": "src/main/webapp/views/admin/manage_product_v2.jsp & product_form_v2.jsp",
        "url_servlet": "GET /admin/products, POST /admin/products (action=insert/update/delete)",
        "actor": "Quản trị viên (Admin), Quản lý kho (Manager)",
        "ui_style": "Bảng dữ liệu DataTables chuyên nghiệp, thanh công cụ tìm kiếm lọc theo danh mục, nút chuyển đổi trạng thái Switch toggle, form upload ảnh Multipart Part an toàn.",
        "layout_zones": (
            "1. Vùng Thanh công cụ: Nút '+ Thêm Sản Phẩm Mới', ô tìm kiếm từ khóa, dropdown lọc danh mục và trạng thái.\n"
            "2. Vùng Bảng Quản trị: Cột ID, Ảnh đại diện, Tên sản phẩm, Thương hiệu, Giá bán, Tồn kho, Trạng thái (Active/Hidden), Thao tác (Sửa/Xóa).\n"
            "3. Vùng Biểu mẫu Form (product_form_v2.jsp): Nhập tên vợt, giá tiền, số lượng tồn kho, chọn danh mục, tải tệp ảnh đại diện, mô tả chi tiết.\n"
            "4. Vùng Nút Lưu: Nút 'Lưu Thông Tin Sản Phẩm' và nút 'Hủy / Quay lại'."
        ),
        "ascii_wireframe": (
            "┌─────────────────────────────────────────────────────────────────────────────────────────┐\n"
            "│                            QUẢN TRỊ DANH MỤC VỢT CẦU LÔNG                               │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [1] [BUTTON: + THÊM SẢN PHẨM MỚI] │ [2] [Input: Tìm theo tên, ID...] [3] [Lọc Danh mục]│\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [4] BẢNG QUẢN LÝ SẢN PHẨM (TABLE PRODUCT CRUD):                                         │\n"
            "│ ┌────┬─────────────────────────┬────────────┬───────────┬───────┬────────────┬────────┐ │\n"
            "│ │ ID │ SẢN PHẨM                │ THƯƠNG HIỆU│ GIÁ BÁN   │ TỒN   │ TRẠNG THÁI │THAO TÁC│ │\n"
            "│ ├────┼─────────────────────────┼────────────┼───────────┼───────┼────────────┼────────┤ │\n"
            "│ │ #1 │ [Ảnh] Yonex Astrox 100ZZ│ Yonex      │ 4.150.000d│ 45    │ [Active]   │[Sửa][Xóa│\n"
            "│ │ #2 │ [Ảnh] Victor TK-Falcon  │ Victor     │ 3.890.000d│ 12    │ [Active]   │[Sửa][Xóa│\n"
            "│ │ #3 │ [Ảnh] Li-Ning Axforce 80│ Li-Ning    │ 3.450.000d│ 0     │ [Hết hàng] │[Sửa][Xóa│\n"
            "│ └────┴─────────────────────────┴────────────┴───────────┴───────┴────────────┴────────┘ │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [5] BIỂU MẪU THÊM / CẬP NHẬT SẢN PHẨM (product_form_v2.jsp):                            │\n"
            "│ - Tên sản phẩm: [Input: Tên vợt chi tiết...........................................]    │\n"
            "│ - Đơn giá (VNĐ): [Input: 4150000........] │ - Số lượng tồn kho: [Input: 50.........]    │\n"
            "│ - Thương hiệu: [Input: Yonex............] │ - Danh mục: [Select: Vợt Cầu Lông......]    │\n"
            "│ - Tải ảnh đại diện: [Input File: Browse image (FileUtil)] [Ảnh xem trước Preview]       │\n"
            "│ - Đặc tính: [Input: Cân bằng 305mm, Thân cứng, Lối chơi Tấn công chuyên nghiệp.....]    │\n"
            "│ [6] [BUTTON: LƯU THÔNG TIN SẢN PHẨM]                    [BUTTON: HỦY / QUAY LẠI]        │\n"
            "└─────────────────────────────────────────────────────────────────────────────────────────┘"
        ),
        "elements": [
            ("[1]", "Nút Thêm sản phẩm mới", "Button Link", "href='${pageContext.request.contextPath}/admin/products?action=add'", "Nút màu xanh lá cây", "Mở biểu mẫu nhập liệu sản phẩm mới"),
            ("[2]", "Ô tìm kiếm sản phẩm", "Textbox", "id='searchProductKeyword', placeholder='Tìm kiếm theo Tên...'", "Lọc tức thì bằng JS hoặc submit", "Tìm kiếm nhanh theo mã hoặc tên vợt"),
            ("[3]", "Bộ lọc Danh mục & Trạng thái", "Select Box", "id='filterCategory', name='category'", "Nạp từ bảng DANH_MUC", "Lọc các sản phẩm thuộc thương hiệu chỉ định"),
            ("[4]", "Bảng dữ liệu sản phẩm CRUD", "Table Component", "class='table-admin-products', items='${products}'", "Hiển thị 7 cột thông tin chi tiết", "Xem danh sách và thực hiện các thao tác quản trị"),
            ("[5]", "Biểu mẫu nhập liệu sản phẩm", "Form Multipart", "form action='/admin/products', enctype='multipart/form-data'", "Có kiểm tra validate đầy đủ", "Nhập thông số kỹ thuật, giá bán và tồn kho"),
            ("[6]", "Ô tải tệp tin hình ảnh vợt", "File Input", "id='hinhAnh', name='hinhAnh', accept='image/*'", "Kiểm tra đuôi ảnh qua FileUtil", "Tải ảnh đại diện vợt lên thư mục uploads an toàn"),
            ("[7]", "Nút Lưu thông tin sản phẩm", "Submit Button", "type='submit', class='btn-save-product'", "Gửi POST /admin/products", "Thực thi insert hoặc update vào bảng SAN_PHAM"),
            ("[8]", "Nút Xóa sản phẩm an toàn", "Form Button", "form action='/admin/products', name='action' value='delete'", "Có popup xác nhận trước khi xóa", "Xóa sản phẩm hoặc chuyển trạng thái ẩn")
        ]
    },
    {
        "id": "5.8",
        "title": "Quản trị Đơn hàng & Cập nhật Trạng thái (Admin)",
        "jsp_rel": "src/main/webapp/views/admin/manage_order_v2.jsp",
        "url_servlet": "GET /admin/orders, POST /admin/orders (action=updateStatus)",
        "actor": "Quản trị viên (Admin), Điều phối viên giao hàng",
        "ui_style": "Giao diện quản lý quy trình đơn hàng FSM (Finite State Machine) với badge trạng thái màu sắc riêng biệt, modal xem chi tiết sản phẩm và nút xuất file Excel.",
        "layout_zones": (
            "1. Vùng Thống kê nhanh: 4 thẻ số lượng đơn (Chờ xác nhận, Đang xử lý/đan cước, Đang giao hàng, Đã hoàn tất).\n"
            "2. Vùng Thanh công cụ: Ô tìm kiếm mã đơn/SĐT khách, bộ lọc trạng thái đơn hàng, nút 'Xuất File Excel'.\n"
            "3. Vùng Bảng Đơn hàng: Mã đơn, Tên khách hàng, Ngày đặt, Tổng tiền, Trạng thái đơn, Dropdown chuyển trạng thái và nút Lưu.\n"
            "4. Vùng Modal Chi tiết Đơn: Bảng danh sách các sản phẩm trong đơn, thông số đan cước, địa chỉ giao hàng và mã số thuế."
        ),
        "ascii_wireframe": (
            "┌─────────────────────────────────────────────────────────────────────────────────────────┐\n"
            "│                            QUẢN TRỊ ĐƠN HÀNG & GIAO VẬN                                 │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [1] THỐNG KÊ: [Chờ duyệt: 8]  │  [Đang đan cước: 5]  │  [Đang giao: 12]  │  [Hoàn tất: 140] │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [2] [Input: Tìm mã đơn, SĐT khách...] │ [3] [Lọc Trạng Thái: Tất cả] │ [4] [Btn Xuất Excel]│\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [5] BẢNG QUẢN LÝ ĐƠN HÀNG (TABLE ORDER STATUS FSM):                                     │\n"
            "│ ┌──────┬─────────────────────┬────────────┬───────────┬───────────────┬─────────────────┐ │\n"
            "│ │ MÃ   │ KHÁCH HÀNG          │ NGÀY ĐẶT   │ TỔNG TIỀN │ TRẠNG THÁI    │CHUYỂN TRẠNG THÁI│ │\n"
            "│ ├──────┼─────────────────────┼────────────┼───────────┼───────────────┼─────────────────┤ │\n"
            "│ │ #101 │ Nguyễn Tiến Đạt     │ 14/11/2026 │ 4.150.000d│ [Chờ duyệt]   │ [Select] [Lưu]  │ │\n"
            "│ │ #102 │ Nguyễn Tấn Hưng     │ 14/11/2026 │ 7.780.000d│ [Đang đan dây]│ [Select] [Lưu]  │ │\n"
            "│ │ #103 │ Nguyễn Văn Phong    │ 13/11/2026 │ 3.450.000d│ [Đang giao]   │ [Select] [Lưu]  │ │\n"
            "│ └──────┴─────────────────────┴────────────┴───────────┴───────────────┴─────────────────┘ │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [6] MODAL XEM CHI TIẾT ĐƠN HÀNG (#101):                                                 │\n"
            "│ - Khách hàng: Nguyễn Tiến Đạt - SĐT: 0914.340.309 - MST: 0318291029                     │\n"
            "│ - Địa chỉ giao: Số 25 Hoàng Đạo Thúy, Phường Trung Hòa, Cầu Giấy, Hà Nội               │\n"
            "│ - Sản phẩm: Vợt Yonex Astrox 100ZZ (x1) - Yêu cầu đan cước BG65 28 lbs                  │\n"
            "└─────────────────────────────────────────────────────────────────────────────────────────┘"
        ),
        "elements": [
            ("[1]", "Các thẻ thống kê trạng thái đơn", "Badge Counter Cards", "Số lượng đơn theo 4 trạng thái", "Cập nhật realtime từ CSDL", "Hiển thị nhanh tải lượng công việc cần xử lý"),
            ("[2]", "Ô tìm kiếm nhanh đơn hàng", "Textbox", "id='searchOrder', placeholder='Tìm kiếm nhanh...'", "Tìm theo mã số đơn, tên khách hoặc SĐT", "Lọc các đơn hàng phù hợp"),
            ("[3]", "Bộ lọc Trạng thái đơn hàng", "Select Box", "id='filterStatus', name='status'", "Bao gồm các trạng thái: PENDING, SHIPPING...", "Lọc danh sách hiển thị trên bảng"),
            ("[4]", "Nút Xuất dữ liệu Excel", "Action Button", "href='/admin/orders/export-excel'", "Tạo file bảng tính báo cáo", "Tải tệp Excel tổng hợp đơn hàng về máy tính"),
            ("[5]", "Bảng danh sách đơn hàng", "Table Component", "class='table-orders', items='${orders}'", "Hiển thị 6 cột thông tin", "Theo dõi dòng tiền và tiến độ giao vận"),
            ("[6]", "Dropdown chuyển đổi trạng thái", "Select Box", "name='trangThai', class='form-select-sm'", "Tuân thủ máy trạng thái FSM", "Chọn trạng thái tiếp theo cho đơn hàng"),
            ("[7]", "Nút Lưu cập nhật trạng thái", "Submit Button", "form action='/admin/orders', name='action' value='updateStatus'", "Kèm id đơn hàng và csrfToken", "Cập nhật trạng thái và tự động gửi email/SMS thông báo"),
            ("[8]", "Modal xem chi tiết đơn hàng", "Modal Popup", "id='orderDetailModal_${o.maDonHang}'", "Hiển thị danh sách sản phẩm và cước", "Kiểm tra chi tiết đơn trước khi đóng gói gửi đi")
        ]
    },
    {
        "id": "5.9",
        "title": "Bàn làm việc Kỹ thuật viên Căng cước (Technician Workbench)",
        "jsp_rel": "src/main/webapp/views/technician/workbench_v2.jsp",
        "url_servlet": "GET /technician & POST /technician (WorkbenchServlet.java)",
        "actor": "Kỹ thuật viên căng cước (Technician), Quản trị viên (Admin)",
        "ui_style": "Bàn điều khiển kỹ thuật Cyber dark với 2 Tab nghiệp vụ chuyên sâu: Xưởng căng cước điện tử và Trạm thẩm định bảo hành Laser.",
        "layout_zones": (
            "1. Vùng Tab nghiệp vụ: 2 tab chuyển đổi ('Xưởng Căng Cước Vợt' và 'Trạm Thẩm Định Bảo Hành Laser').\n"
            "2. Vùng Bảng Hàng đợi Căng cước: Mã phiếu, Khách hàng, Cây vợt/Cước, Sức căng (Kg/Lbs), KTV phụ trách, Trạng thái, Thao tác.\n"
            "3. Vùng Nút Nhận đan: Nút 'Nhận đan ngay' (assignSelf) và nút 'Lên Máy Đan' (chuyển trạng thái DANG_DAN).\n"
            "4. Vùng Modal Cập nhật & Hoàn tất: Modal điều chỉnh số ký căng thực tế, kiểu xỏ dây (2 nút / 4 nút) và nút 'Hoàn tất & Bàn giao'."
        ),
        "ascii_wireframe": (
            "┌─────────────────────────────────────────────────────────────────────────────────────────┐\n"
            "│                     BÀN LÀM VIỆC KỸ THUẬT VIÊN CĂNG CƯỚC & BẢO HÀNH                     │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [1] TAB NGHIỆP VỤ: [(*) XƯỞNG CĂNG CƯỚC VỢT (5)]   │   [( ) TRẠM BẢO HÀNH SERIAL LASER] │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [2] HÀNG ĐỢI PHIẾU CĂNG CƯỚC MÁY ĐIỆN TỬ YONEX PROTECH:                                 │\n"
            "│ ┌───────┬────────────────────┬───────────────────────┬────────────┬───────────┬─────────┐ │\n"
            "│ │ MÃ    │ KHÁCH HÀNG         │ VỢT & LOẠI DÂY CƯỚC   │ SỨC CĂNG   │KTV PHỤ TR │THAO TÁC │ │\n"
            "│ ├───────┼────────────────────┼───────────────────────┼────────────┼───────────┼─────────┤ │\n"
            "│ │ #PD01 │ Nguyễn Tiến Đạt    │ Yonex 100ZZ + BG80    │ 28.0 lbs   │ Đạt KTV   │[Đang đan│ │\n"
            "│ │ #PD02 │ Nguyễn Tấn Hưng    │ Victor Falcon + BG65  │ 26.5 lbs   │ [Chưa nhận│[Nhận][3]│ │\n"
            "│ └───────┴────────────────────┴───────────────────────┴────────────┴───────────┴─────────┘ │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [4] MODAL CẬP NHẬT THÔNG SỐ CĂNG THỰC TẾ & BÀN GIAO (#PD01):                            │\n"
            "│ - Số ký căng thực tế: [Input: 11.5 kg (25.5 lbs)..] │ - Kiểu xỏ: [Select: 4 nút thi đấu]│\n"
            "│ - Tình trạng khung vợt: [Textarea: Khung mới 100%, gen còn tốt không lún nứt..........] │\n"
            "│ [5] [BUTTON: HOÀN TẤT CĂNG CƯỚC & GỬI THÔNG BÁO CHO KHÁCH (POST /technician)]            │\n"
            "└─────────────────────────────────────────────────────────────────────────────────────────┘"
        ),
        "elements": [
            ("[1]", "Thanh tab chuyển đổi nghiệp vụ", "Tab Navigation", "id='stringing-tab', id='warranty-tab'", "Chuyển giữa Xưởng đan và Trạm bảo hành", "Thay đổi view hiển thị bảng công việc"),
            ("[2]", "Bảng hàng đợi phiếu đan cước", "Table Component", "class='table-tech-queue', items='${stringingList}'", "Hiển thị 8 cột thông tin kỹ thuật", "Quản lý tiến độ từng cây vợt đang căng trên máy"),
            ("[3]", "Nút Nhận đan cây vợt này", "Form Button", "form action='/technician', name='action' value='assignSelf'", "Gán mã KTV hiện tại vào phiếu", "Chuyển trạng thái phiếu sang TIẾP NHẬN"),
            ("[4]", "Modal cập nhật thông số căng", "Modal Form", "id='modalEditSpecs_${t.maPhieuDan}'", "Nhập số ký căng thực tế và kiểu đan", "Ghi nhật ký thông số kỹ thuật chuẩn hóa"),
            ("[5]", "Nút Hoàn tất & Bàn giao", "Submit Button", "form action='/technician', name='action' value='updateStringing'", "Chuyển trạng thái sang HOAN_TAT", "Kích hoạt gửi thông báo SMS/Email mời khách nhận vợt")
        ]
    },
    {
        "id": "5.10",
        "title": "Quản lý Danh mục hàng hóa (Admin Category CRUD)",
        "jsp_rel": "src/main/webapp/views/admin/manage_category_v2.jsp",
        "url_servlet": "GET /admin/categories & POST /admin/categories (AdminCategoryServlet.java)",
        "actor": "Quản trị viên (Admin), Quản lý hàng hóa (Manager)",
        "ui_style": "Bảng dữ liệu danh mục hiện đại, tích hợp bộ lọc tìm kiếm tức thì bằng JavaScript (onkeyup='filterTable()'), nút thêm mới danh mục và modal sửa/xóa.",
        "layout_zones": (
            "1. Vùng Tiêu đề & Công cụ: Nút '+ Thêm Danh Mục Mới', ô tìm kiếm 'Tìm kiếm danh mục theo tên hoặc mô tả...'.\n"
            "2. Vùng Bảng Danh mục CRUD: 5 cột: Mã DM, Tên Danh Mục Ngành Hàng, Mô Tả Giới Thiệu, Trạng Thái, Thao Tác.\n"
            "3. Vùng Modal Thêm/Sửa: Biểu mẫu nhập Tên danh mục, Mô tả chi tiết, Tải ảnh đại diện và nút Lưu."
        ),
        "ascii_wireframe": (
            "┌─────────────────────────────────────────────────────────────────────────────────────────┐\n"
            "│                            QUẢN TRỊ DANH MỤC HÀNG HÓA                                   │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [1] [BUTTON: + THÊM DANH MỤC MỚI] │ [2] [Input: Tìm danh mục theo tên hoặc mô tả...]    │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [3] BẢNG QUẢN LÝ DANH MỤC (TABLE CATEGORY CRUD):                                        │\n"
            "│ ┌───────┬──────────────────────────┬───────────────────────────┬────────────┬─────────┐ │\n"
            "│ │ MÃ DM │ TÊN DANH MỤC NGÀNH HÀNG  │ MÔ TẢ GIỚI THIỆU          │ TRẠNG THÁI │THAO TÁC │ │\n"
            "│ ├───────┼──────────────────────────┼───────────────────────────┼────────────┼─────────┤ │\n"
            "│ │ #1    │ Vợt Cầu Lông Yonex Pro   │ Dòng vợt thi đấu đỉnh cao │ [Hoạt động]│[Sửa][Xóa│ │\n"
            "│ │ #2    │ Vợt Cầu Lông Victor Speed│ Dòng vợt tốc độ phản tạt  │ [Hoạt động]│[Sửa][Xóa│ │\n"
            "│ │ #3    │ Cước Đan Vợt Cầu Lông    │ Dây cước chính hãng Yonex │ [Hoạt động]│[Sửa][Xóa│ │\n"
            "│ └───────┴──────────────────────────┴───────────────────────────┴────────────┴─────────┘ │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [4] MODAL THÊM / SỬA DANH MỤC:                                                          │\n"
            "│ - Tên danh mục: [Input: Nhập tên danh mục ngành hàng...............................]    │\n"
            "│ - Mô tả: [Textarea: Mô tả đặc tính các sản phẩm thuộc danh mục này.................]    │\n"
            "│ [5] [BUTTON: LƯU DANH MỤC]                              [BUTTON: HỦY BỎ]                │\n"
            "└─────────────────────────────────────────────────────────────────────────────────────────┘"
        ),
        "elements": [
            ("[1]", "Nút Thêm Danh mục mới", "Button Modal", "data-bs-toggle='modal', data-bs-target='#addCategoryModal'", "Nút màu xanh navy viền sáng", "Mở modal nhập thông tin danh mục mới"),
            ("[2]", "Ô tìm kiếm nhanh danh mục", "Textbox", "id='searchInput', onkeyup='filterTable()'", "placeholder='Tìm kiếm danh mục theo tên...'", "Lọc dòng bảng tức thì qua JavaScript"),
            ("[3]", "Bảng dữ liệu danh mục CRUD", "Table Component", "class='table-categories', items='${categories}'", "5 cột chuẩn hóa CSDL", "Xem và quản lý các nhóm hàng hóa"),
            ("[4]", "Biểu mẫu nhập tên danh mục", "Modal Form", "form action='/admin/categories', method='POST'", "Kèm csrfToken, required tên danh mục", "Thực thi thêm mới hoặc cập nhật bản ghi"),
            ("[5]", "Nút Xóa danh mục an toàn", "Form Button (POST)", "form action='/admin/categories', name='action' value='delete'", "Có confirm cảnh báo xóa vĩnh viễn", "Xóa danh mục khỏi CSDL SQL Server")
        ]
    },
    {
        "id": "5.11",
        "title": "Cửa hàng & Danh sách sản phẩm lọc đa tiêu chí",
        "jsp_rel": "src/main/webapp/views/client/product_list_v2.jsp",
        "url_servlet": "GET /products (ProductListServlet.java)",
        "actor": "Khách vãng lai, Khách hàng, Quản trị viên",
        "ui_style": "Giao diện 2 cột kinh điển: Cột bên trái (col-lg-3) chứa thanh trượt giá Cyber Slider và radio filter; Cột bên phải (col-lg-9) hiển thị lưới card sản phẩm phân trang.",
        "layout_zones": (
            "1. Vùng Bộ lọc bên trái (Sidebar Filter): Bộ lọc danh mục, bộ lọc hãng (brand), thanh kéo khoảng giá Cyber Slider (200k - 6tr VNĐ), nút 'Áp Dụng Bộ Lọc' và 'Đặt lại'.\n"
            "2. Vùng Điều khiển trên cùng: Ô chọn sắp xếp (Giá tăng dần, Giá giảm dần, Mới nhất, Bán chạy) và nút chuyển đổi chế độ xem Lưới (Grid) / Danh sách (List).\n"
            "3. Vùng Lưới Thẻ Sản phẩm: Duyệt qua danh sách ${products}, hiển thị ảnh, tên, giá, nút mua hàng.\n"
            "4. Vùng Phân trang: Thanh phân trang số (Page 1..N) bảo toàn toàn bộ tham số tìm kiếm trên URL."
        ),
        "ascii_wireframe": (
            "┌─────────────────────────────────────────────────────────────────────────────────────────┐\n"
            "│                         CỬA HÀNG VỢT CẦU LÔNG CHÍNH HÃNG                                │\n"
            "├─────────────────────────────────────────────────┬───────────────────────────────────────┤\n"
            "│ [1] BỘ LỌC ĐA TIÊU CHÍ (SIDEBAR):               │ [5] SẮP XẾP & ĐIỀU KHIỂN:             │\n"
            "│ - Danh mục: ( ) Tất cả  (*) Vợt  ( ) Cước đan   │ Sắp xếp: [Select: Giá tăng dần.......]│\n"
            "│ - Thương hiệu: (*) Yonex  ( ) Victor  ( ) Lining│ Chế độ xem: [Btn: Lưới] [Btn: DS]     │\n"
            "│ - [2] Thanh trượt giá: [===O==========] 6.000k  ├───────────────────────────────────────┤\n"
            "│       Giá từ 200.000đ đến 4.500.000đ            │ [6] LƯỚI SẢN PHẨM (${products}):      │\n"
            "│ - [3] [BUTTON: ÁP DỤNG BỘ LỌC]                  │ ┌────────────────┐ ┌────────────────┐ │\n"
            "│ - [4] [BUTTON: ĐẶT LẠI BỘ LỌC]                  │ │ [Card Vợt #1]  │ │ [Card Vợt #2]  │ │\n"
            "│                                                 │ │ Astrox 100ZZ   │ │ TK-Falcon      │ │\n"
            "│                                                 │ │ 4.150.000đ     │ │ 3.890.000đ     │ │\n"
            "│                                                 │ │ [Btn: Mua Ngay]│ │ [Btn: Mua Ngay]│ │\n"
            "│                                                 │ └────────────────┘ └────────────────┘ │\n"
            "│                                                 ├───────────────────────────────────────┤\n"
            "│                                                 │ [7] PHÂN TRANG: [<] [1] [2] [3] [>]   │\n"
            "└─────────────────────────────────────────────────┴───────────────────────────────────────┘"
        ),
        "elements": [
            ("[1]", "Bộ lọc Thương hiệu & Danh mục", "Radio Group", "name='brand', name='category'", "Tự động checked theo URL query param", "Gửi form lọc theo hãng sản xuất"),
            ("[2]", "Thanh trượt khoảng giá Cyber Slider", "Range Slider Input", "id='cyberPriceRangeSlider', min='200000', max='6000000'", "Step 200.000 VNĐ", "Kéo điều chỉnh giá tối đa tức thì"),
            ("[3]", "Nút Áp dụng Bộ lọc", "Submit Button", "type='submit', form='filterForm'", "Nút màu xanh neon nổi bật", "Tải lại danh sách sản phẩm theo tiêu chí"),
            ("[4]", "Nút Đặt lại Bộ lọc", "Reset Button", "id='btnResetPriceSlider', onclick='resetPriceFilter()'", "Xóa toàn bộ query param", "Khôi phục hiển thị toàn bộ kho sản phẩm"),
            ("[5]", "Dropdown sắp xếp giá / mới nhất", "Select Box", "id='sortSelect', onchange='location.href=this.value'", "Bao gồm: price_asc, price_desc, newest", "Sắp xếp lại thứ tự hiển thị"),
            ("[6]", "Lưới thẻ sản phẩm", "Product Card Grid", "class='catalog-product-card', items='${products}'", "Hiển thị ảnh, giá, huy hiệu giảm giá", "Click để xem chi tiết sản phẩm"),
            ("[7]", "Thanh phân trang chuẩn URL", "Pagination Component", "class='pagination-v2', href='?page=${i}&...'", "Bảo tồn các param filter", "Chuyển trang dữ liệu mượt mà")
        ]
    },
    {
        "id": "5.12",
        "title": "So sánh đối đầu thông số vợt & Biểu đồ Radar",
        "jsp_rel": "src/main/webapp/views/client/compare_v2.jsp",
        "url_servlet": "GET /compare & POST /compare (CompareServlet.java)",
        "actor": "Khách vãng lai, Khách hàng",
        "ui_style": "Bảng đối chiếu song song tối đa 4 cột sản phẩm, tích hợp Canvas vẽ biểu đồ Radar năng lực vợt trực quan (sức tấn công, tốc độ, phòng thủ, độ cứng).",
        "layout_zones": (
            "1. Vùng Công cụ So sánh: Nút '+ Thêm Vợt So Sánh' mở modal chọn sản phẩm và nút 'Xóa tất cả' (action=clear).\n"
            "2. Vùng Biểu đồ Radar: Khung đồ thị đa giác Canvas thể hiện chỉ số 4 góc của các cây vợt đang đối đầu.\n"
            "3. Vùng Bảng Đối chiếu 8 tiêu chí: Hàng so sánh: Tên sản phẩm, Đánh giá, Thương hiệu, Lối chơi, Độ cứng, Trọng lượng, Chất liệu, Tình trạng kho, Nút Mua ngay."
        ),
        "ascii_wireframe": (
            "┌─────────────────────────────────────────────────────────────────────────────────────────┐\n"
            "│                        SO SÁNH ĐỐI ĐẦU THÔNG SỐ VỢT CẦU LÔNG                            │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [1] [BUTTON: + THÊM VỢT SO SÁNH]                    [2] [BUTTON: XÓA TẤT CẢ DANH SÁCH]  │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [3] BIỂU ĐỒ RADAR NĂNG LỰC THỰC CHIẾN (CANVAS RADAR CHART):                             │\n"
            "│                 Tấn công (Smash Power)                                                  │\n"
            "│                         /\\                                                              │\n"
            "│    Kiểm soát (Control) <  > Tốc độ vung (Swing Speed)                                   │\n"
            "│                         \\/                                                              │\n"
            "│                 Độ cứng đũa (Stiffness)                                                 │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [4] BẢNG ĐỐI CHIẾU 8 TIÊU CHÍ KỸ THUẬT:                                                 │\n"
            "│ ┌──────────────────────┬────────────────────────────┬─────────────────────────────────┐ │\n"
            "│ │ TIÊU CHÍ KỸ THUẬT    │ VỢT 1: YONEX ASTROX 100ZZ  │ VỢT 2: VICTOR THRUSTER K FALCON │ │\n"
            "│ ├──────────────────────┼────────────────────────────┼─────────────────────────────────┤ │\n"
            "│ │ Thương hiệu          │ Yonex (Nhật Bản)           │ Victor (Đài Loan)               │ │\n"
            "│ │ Điểm cân bằng        │ 305 mm (Nặng đầu / Chuyên) │ 300 mm (Hơi nặng đầu / Tốc độ)  │ │\n"
            "│ │ Độ cứng thân vợt     │ Cứng (Extra Stiff)         │ Trung bình cứng                 │ │\n"
            "│ │ Trọng lượng / Cán    │ 4U (83g) / G5              │ 4U (84g) / G5                   │ │\n"
            "│ │ Mức căng tối đa      │ 28 lbs (12.7 kg)           │ 31 lbs (14.0 kg)                │ │\n"
            "│ │ Giá bán niêm yết     │ 4.150.000 VNĐ              │ 3.890.000 VNĐ                   │ │\n"
            "│ │ [5] Nút hành động    │ [Btn: Thêm Giỏ Hàng]       │ [Btn: Thêm Giỏ Hàng]            │ │\n"
            "│ └──────────────────────┴────────────────────────────┴─────────────────────────────────┘ │\n"
            "└─────────────────────────────────────────────────────────────────────────────────────────┘"
        ),
        "elements": [
            ("[1]", "Nút Thêm vợt vào so sánh", "Button Modal", "data-bs-toggle='modal', data-bs-target='#addCompareModal'", "Tối đa 4 sản phẩm cùng lúc", "Mở danh sách để chọn thêm cây vợt so găng"),
            ("[2]", "Nút Xóa sạch bảng so sánh", "Form Button (POST)", "form action='/compare', name='action' value='clear'", "Làm trống Session so sánh", "Xóa toàn bộ cây vợt đang so sánh"),
            ("[3]", "Biểu đồ Radar đa giác", "Canvas Element", "id='compareRadarChart'", "Vẽ 4 trục năng lực vợt", "Trực quan hóa phong cách thi đấu của từng dòng vợt"),
            ("[4]", "Bảng đối chiếu 8 tiêu chí", "Comparison Table", "class='compare-table', 8 hàng tiêu chuẩn", "Lấy từ bảng SAN_PHAM", "Cho phép đối chiếu thông số từng milimet"),
            ("[5]", "Nút Thêm giỏ hàng trực tiếp", "Form Button (POST)", "form action='/cart', name='action' value='add'", "Kèm id sản phẩm chiến thắng", "Đưa cây vợt đã chọn vào giỏ hàng ngay")
        ]
    },
    {
        "id": "5.13",
        "title": "Bàn làm việc Quản trị viên (Admin Dashboard & KPI)",
        "jsp_rel": "src/main/webapp/views/admin/dashboard_v2.jsp",
        "url_servlet": "GET /admin/dashboard/V2 (AdminDashboardServlet.java)",
        "actor": "Quản trị viên (Admin), Giám đốc kinh doanh",
        "ui_style": "Executive Cockpit công nghệ cao: Khối lọc ngày tháng tùy chọn, 4 thẻ KPI chỉ số kinh doanh, biểu đồ doanh thu Chart.js và 3 bảng nghiệp vụ mới nhất.",
        "layout_zones": (
            "1. Vùng Bộ lọc Ngày tháng: Input Date 'Từ ngày' và 'Đến ngày', nút 'Lọc Doanh Thu' và nút 'Xuất Báo Cáo P&L'.\n"
            "2. Vùng 4 Thẻ KPI: Tổng doanh thu (VNĐ), Đơn hàng hoàn tất, Số lượt căng cước thành công, Tồn kho cảnh báo.\n"
            "3. Vùng Biểu đồ Phân tích: Biểu đồ doanh thu 7 ngày gần nhất và Biểu đồ tròn cơ cấu danh mục hàng hóa.\n"
            "4. Vùng 3 Bảng Nghiệp vụ: Top 5 sản phẩm bán chạy nhất, Top sản phẩm sắp hết hàng, 10 Đơn hàng mới nhất cần duyệt."
        ),
        "ascii_wireframe": (
            "┌─────────────────────────────────────────────────────────────────────────────────────────┐\n"
            "│                     BÀN LÀM VIỆC QUẢN TRỊ VIÊN (ADMIN DASHBOARD & KPI)                  │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [1] BỘ LỌC NGÀY: [Date: Từ ngày] [Date: Đến ngày] [Btn: Lọc] │ [2] [Btn: Xuất Báo Cáo PnL]│\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [3] 4 THẺ CHỈ SỐ KINH DOANH VẬN HÀNH (KPI CARDS):                                       │\n"
            "│ ┌──────────────────┐ ┌──────────────────┐ ┌──────────────────┐ ┌──────────────────┐    │\n"
            "│ │ DOANH THU THÁNG  │ │ ĐƠN HOÀN TẤT     │ │ PHIẾU CĂNG CƯỚC  │ │ CẢNH BÁO TỒN KHO │    │\n"
            "│ │ 428.500.000 VNĐ  │ │ 168 Đơn hàng     │ │ 94 Cây vợt       │ │ 3 Sản phẩm       │    │\n"
            "│ └──────────────────┘ └──────────────────┘ └──────────────────┘ └──────────────────┘    │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [4] BIỂU ĐỒ DOANH THU TUẦN (CHART.JS)    │ [5] BIỂU ĐỒ CƠ CẤU DANH MỤC HÀNG HÓA         │\n"
            "│     |==  |====  |======  |========       │     [Vợt Cầu Lông: 75%] [Cước đan: 15%]      │\n"
            "│     T2   T3     T4       T5              │     [Giày & Phụ kiện: 10%]                   │\n"
            "├─────────────────────────────────────────────────────────────────────────────────────────┤\n"
            "│ [6] BẢNG TOP SẢN PHẨM BÁN CHẠY NHẤT      │ [7] BẢNG ĐƠN HÀNG MỚI CẦN DUYỆT ĐỐI SOÁT     │\n"
            "│ 1. Yonex Astrox 100ZZ (Đã bán: 45)       │ - #101 Nguyễn Tiến Đạt: 4.150k [Chờ duyệt]   │\n"
            "│ 2. Victor TK-Falcon   (Đã bán: 32)       │ - #102 Nguyễn Tấn Hưng: 7.780k [Chờ duyệt]   │\n"
            "└─────────────────────────────────────────────────────────────────────────────────────────┘"
        ),
        "elements": [
            ("[1]", "Bộ lọc ngày tháng báo cáo", "Date Input Form", "name='startDate', name='endDate', type='date'", "required, định dạng YYYY-MM-DD", "Lọc lại số liệu doanh thu trong khoảng thời gian"),
            ("[2]", "Nút Xuất Báo cáo Tài chính P&L", "Action Button", "href='/admin/financial/pnl'", "Nút màu xanh ngọc", "Chuyển sang trang hạch toán doanh thu và giá vốn"),
            ("[3]", "4 Thẻ KPI chỉ số vận hành", "Metric Cards", "Doanh thu, Đơn hàng, Phiếu đan, Tồn kho", "Truy vấn thời gian thực từ SQL Server", "Cung cấp cái nhìn tổng quan cho nhà quản lý"),
            ("[4]", "Biểu đồ cột doanh thu Chart.js", "Canvas Component", "id='revenueChart'", "Vẽ biểu đồ doanh thu theo ngày", "Phân tích xu hướng biến động doanh thu bán vợt"),
            ("[5]", "Biểu đồ tròn cơ cấu danh mục", "Canvas Component", "id='categoryPieChart'", "Phân bổ tỷ trọng các ngành hàng", "Đánh giá mặt hàng chủ lực sinh lời cao"),
            ("[6]", "Bảng Top sản phẩm bán chạy", "Table Component", "class='table-top-products', 4 cột", "Lấy từ view CSDL", "Nhận diện sản phẩm được khách hàng ưa chuộng"),
            ("[7]", "Bảng Đơn hàng mới cần duyệt", "Table Component", "class='table-pending-orders', 4 cột", "Hiển thị 10 đơn gần nhất", "Giúp admin duyệt nhanh các khoản thanh toán VietQR")
        ]
    }
]
