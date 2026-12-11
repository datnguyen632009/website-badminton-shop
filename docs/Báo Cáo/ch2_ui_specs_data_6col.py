# -*- coding: utf-8 -*-
"""
Dữ liệu Đặc tả Chi tiết 16 Màn hình Giao diện Hệ thống Badminton Shop (Bảng 6 Cột)
Quét và trích xuất chính xác 100% từ mã nguồn các file JSP trong src/main/webapp/
Phục vụ Chương II Mục 3 của Báo Cáo JAVA1.docx.
"""

UI_SCREENS_6COL_DATA = [
    {
        "sec": "3.1.",
        "title": "Trang chủ & Khám phá AI Matchmaker",
        "img_rel": "docs/Báo Cáo/figures/hinh_31_ui_home.png",
        "img_cap": "Giao diện Trang chủ Website Badminton Shop & Trắc nghiệm AI (home_v1/v2.jsp)",
        "tbl_cap": "Đặc tả giao diện Trang chủ Website Badminton Shop",
        "screen_name": "Trang chủ (Home)",
        "source_jsp": "src/main/webapp/views/client/home_v2.jsp (kèm layout/header_v2.jsp, layout/footer_v2.jsp)",
        "url_servlet": "Route GET /home (com.javaweb.controller.HomeController & HomeServlet.java)",
        "actor": "Khách vãng lai (Guest), Khách hàng (Customer), Quản trị viên (Admin)",
        "ui_style": "Dark Cyberpunk Theme (V2) & Light Corporate (V1) qua ViewResolver, nền xám than (#0F172A), viền xanh navy (#1B365D), cam neon (#FF6B00), card sản phẩm kính mờ (glassmorphism).",
        "components_6col": [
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
        "sec": "3.2.",
        "title": "Cổng Đăng nhập người dùng & Chống dò mật khẩu",
        "img_rel": "docs/Báo Cáo/figures/hinh_32_ui_login.png",
        "img_cap": "Giao diện Cổng Đăng nhập người dùng & Khóa Brute-force (login_v1/v2.jsp)",
        "tbl_cap": "Đặc tả giao diện Cổng Đăng nhập hệ thống",
        "screen_name": "Đăng nhập Hệ thống (Login)",
        "source_jsp": "src/main/webapp/views/client/login_v2.jsp",
        "url_servlet": "Route GET /login (Mở form) & POST /login (AuthServlet.java)",
        "actor": "Khách vãng lai, Khách hàng, Quản trị viên, Kỹ thuật viên",
        "ui_style": "Khung đăng nhập Card căn giữa (Centered Box), viền ánh sáng xanh cyan neon, biểu tượng mắt ẩn hiện mật khẩu, banner cảnh báo lỗi đỏ gradient.",
        "components_6col": [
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
        "sec": "3.3.",
        "title": "Biểu mẫu Đăng ký tài khoản (Độ tuổi >= 18 & Đồng bộ MST/CCCD)",
        "img_rel": "docs/Báo Cáo/figures/hinh_33_ui_register.png",
        "img_cap": "Giao diện Biểu mẫu Đăng ký tài khoản 18+ & Chuẩn 34 Tỉnh (register_v1/v2.jsp)",
        "tbl_cap": "Đặc tả giao diện Đăng ký tài khoản người dùng",
        "screen_name": "Đăng ký Tài khoản (Register)",
        "source_jsp": "src/main/webapp/views/client/register_v2.jsp",
        "url_servlet": "Route GET /register (Mở form) & POST /register (RegisterServlet.java)",
        "actor": "Khách vãng lai (Guest)",
        "ui_style": "Form đa trường 2 cột (.row > .col-md-6), xác thực realtime phía client bằng JavaScript Enterprise Validator, tích hợp dropdown địa giới 34 Tỉnh/3.321 Xã.",
        "components_6col": [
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
        "sec": "3.4.",
        "title": "Chi tiết Sản phẩm, Phòng đan cước & Đánh giá",
        "img_rel": "docs/Báo Cáo/figures/hinh_34_ui_product_detail.png",
        "img_cap": "Giao diện Chi tiết Sản phẩm, Phòng đan cước & Đánh giá (product_detail_v1/v2.jsp)",
        "tbl_cap": "Đặc tả giao diện Chi tiết Sản phẩm & Đan cước",
        "screen_name": "Chi tiết Sản phẩm (Product Detail)",
        "source_jsp": "src/main/webapp/views/client/product_detail_v2.jsp",
        "url_servlet": "Route GET /product/detail?id=... (ProductDetailServlet.java) & POST /cart",
        "actor": "Khách vãng lai, Khách hàng",
        "ui_style": "Khung thư viện ảnh Lightbox đa chiều bên trái (col-lg-6), khối thông số kỹ thuật và phòng chọn lực căng cước Yonex bên phải (col-lg-6).",
        "components_6col": [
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
        "sec": "3.5.",
        "title": "So sánh thông số cây vợt & Biểu đồ Radar",
        "img_rel": "docs/Báo Cáo/figures/hinh_35_ui_compare.png",
        "img_cap": "Giao diện So sánh thông số tối đa 4 vợt & Biểu đồ Radar (compare_v1/v2.jsp)",
        "tbl_cap": "Đặc tả giao diện So sánh Thông số vợt",
        "screen_name": "So sánh Vợt Cầu Lông (Compare)",
        "source_jsp": "src/main/webapp/views/client/compare_v2.jsp",
        "url_servlet": "Route GET /compare & POST /compare (CompareServlet.java)",
        "actor": "Khách vãng lai, Khách hàng",
        "ui_style": "Bảng đối chiếu song song tối đa 4 cột sản phẩm, tích hợp Canvas vẽ biểu đồ Radar năng lực vợt trực quan (sức tấn công, tốc độ, phòng thủ, độ cứng).",
        "components_6col": [
            ("[1]", "Nút Thêm vợt vào so sánh", "Button Modal", "data-bs-toggle='modal', data-bs-target='#addCompareModal'", "Tối đa 4 sản phẩm cùng lúc", "Mở danh sách để chọn thêm cây vợt so găng"),
            ("[2]", "Nút Xóa sạch bảng so sánh", "Form Button (POST)", "form action='/compare', name='action' value='clear'", "Làm trống Session so sánh", "Xóa toàn bộ cây vợt đang so sánh"),
            ("[3]", "Biểu đồ Radar đa giác", "Canvas Element", "id='compareRadarChart'", "Vẽ 4 trục năng lực vợt", "Trực quan hóa phong cách thi đấu của từng dòng vợt"),
            ("[4]", "Bảng đối chiếu 8 tiêu chí", "Comparison Table", "class='compare-table', 8 hàng tiêu chuẩn", "Lấy từ bảng SAN_PHAM", "Cho phép đối chiếu thông số từng milimet"),
            ("[5]", "Nút Thêm giỏ hàng trực tiếp", "Form Button (POST)", "form action='/cart', name='action' value='add'", "Kèm id sản phẩm chiến thắng", "Đưa cây vợt đã chọn vào giỏ hàng ngay")
        ]
    },
    {
        "sec": "3.6.",
        "title": "Giỏ hàng 1-1 & Thanh toán Idempotency",
        "img_rel": "docs/Báo Cáo/figures/hinh_36_ui_cart_checkout.png",
        "img_cap": "Giao diện Giỏ hàng 1-1, Thanh toán Idempotency & Đặt hàng (cart & checkout)",
        "tbl_cap": "Đặc tả giao diện Giỏ hàng & Thanh toán",
        "screen_name": "Giỏ hàng, Đặt hàng & Kết quả Đặt hàng",
        "source_jsp": "src/main/webapp/views/client/cart_v2.jsp & views/client/checkout_v2.jsp",
        "url_servlet": "Routes GET/POST /cart, GET/POST /checkout (CartServlet.java & CheckoutServlet.java)",
        "actor": "Khách hàng đã đăng nhập (Customer)",
        "ui_style": "Bảng giỏ hàng đồng bộ CSDL 1-1, biểu mẫu nhận hàng chuẩn địa giới 34 Tỉnh/3.321 Xã, mã QR VietQR Napas động và khóa token Idempotency.",
        "components_6col": [
            ("[1]", "Bảng sản phẩm trong giỏ hàng", "Table Component", "class='cart-table', c:forEach items='${cart}'", "Tự động đồng bộ CSDL nếu đã đăng nhập", "Hiển thị danh sách đầy đủ các mặt hàng đã chọn"),
            ("[2]", "Bộ điều khiển tăng/giảm số lượng", "Input Group (+ / -)", "class='qty-input', onchange='updateCart(id, qty)'", "Số nguyên dương, tự động kiểm tra tồn kho", "Gửi AJAX/POST cập nhật lại số lượng và tổng tiền"),
            ("[3]", "Nút Xóa từng dòng sản phẩm", "Form Button (X)", "form action='/cart', name='action' value='remove', id='${sp.id}'", "Kèm csrfToken", "Loại bỏ mặt hàng cụ thể ra khỏi giỏ hàng"),
            ("[4]", "Thông tin người nhận hàng", "Input Group", "name='fullName', name='phone', name='address'", "Tự động điền từ tài khoản đăng nhập", "Lưu thông tin giao nhận vào bảng DON_HANG"),
            ("[5]", "Khóa chống trùng lặp Idempotency", "Hidden Input", "name='checkoutToken', name='idempotencyKey'", "Sinh mã UUID ngẫu nhiên một lần", "Ngăn chặn khách nhấn đúp tạo 2 đơn hàng trùng"),
            ("[6]", "Khung hiển thị mã VietQR động", "QR Canvas / Image", "Sinh theo chuẩn Napas247 VietQR", "Mã hóa số tiền và mã đơn hàng", "Khách quét app ngân hàng thanh toán tức thì"),
            ("[7]", "Nút Xác nhận Đặt hàng VIP", "Submit Button", "type='submit', id='btnSubmitCheckout'", "Kiểm tra validate đầy đủ trước khi gửi", "Thực thi giao dịch ACID lưu đơn và trừ kho")
        ]
    },
    {
        "sec": "3.7.",
        "title": "Cửa hàng & Danh sách sản phẩm lọc đa tiêu chí",
        "img_rel": "docs/Báo Cáo/figures/hinh_37_ui_products.png",
        "img_cap": "Giao diện Danh sách Sản phẩm & Bộ lọc đa tiêu chí (product_list_v1/v2.jsp)",
        "tbl_cap": "Đặc tả giao diện Danh sách Sản phẩm & Cửa hàng",
        "screen_name": "Danh sách Sản phẩm (Product Catalog)",
        "source_jsp": "src/main/webapp/views/client/product_list_v2.jsp",
        "url_servlet": "Route GET /products (ProductListServlet.java)",
        "actor": "Khách vãng lai, Khách hàng, Quản trị viên",
        "ui_style": "Giao diện 2 cột kinh điển: Cột bên trái (col-lg-3) chứa thanh trượt giá Cyber Slider và radio filter; Cột bên phải (col-lg-9) hiển thị lưới card sản phẩm phân trang.",
        "components_6col": [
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
        "sec": "3.8.",
        "title": "Đơn hàng & Tra cứu hóa đơn điện tử VAT xuất .DOCX",
        "img_rel": "docs/Báo Cáo/figures/hinh_38_ui_orders_invoice.png",
        "img_cap": "Giao diện Lịch sử đơn hàng & Tra cứu hóa đơn VAT xuất .DOCX",
        "tbl_cap": "Đặc tả giao diện Đơn hàng & Hóa đơn Điện tử VAT",
        "screen_name": "Quản lý Đơn hàng & Hóa đơn Điện tử VAT",
        "source_jsp": "src/main/webapp/views/client/order_history_v2.jsp & order_invoice_v2.jsp & invoice_lookup_v2.jsp",
        "url_servlet": "Routes GET /order-history, /order/invoice, /invoice/lookup (DocxInvoiceServlet.java)",
        "actor": "Khách hàng sở hữu đơn hàng, Quản trị viên (Admin)",
        "ui_style": "Bảng lịch sử đơn hàng dạng timeline, hóa đơn bán hàng VAT chuẩn thuế điện tử có mã QR tra cứu và nút tải file Word .DOCX đóng dấu.",
        "components_6col": [
            ("[1]", "Bảng Lịch sử Đơn hàng", "Table Component", "class='table-order-history', items='${orders}'", "Hiển thị mã đơn, ngày đặt, tổng tiền, trạng thái", "Theo dõi hành trình xử lý của đơn hàng"),
            ("[2]", "Nút Xem Hóa đơn Điện tử", "Link Button", "href='/order/invoice?id=${o.maDonHang}'", "Mở trang hóa đơn chuẩn VAT", "Xem bảng kê chi tiết tiền hàng và thuế"),
            ("[3]", "Nút Tải file Word .DOCX", "Action Link", "href='/order/invoice/docx?id=${o.maDonHang}'", "Chống tấn công IDOR bằng kiểm tra phiên", "Tải tệp Word hóa đơn chính thức về lưu trữ"),
            ("[4]", "Cổng Tra cứu Công khai", "Lookup Form", "form action='/invoice/lookup', method='GET'", "Tra theo mã đơn hoặc Mã số thuế", "Cho phép tra cứu hóa đơn không cần đăng nhập")
        ]
    },
    {
        "sec": "3.9.",
        "title": "Cổng công nợ Fintech VietQR & Lịch sử thanh toán",
        "img_rel": "docs/Báo Cáo/figures/hinh_39_ui_debt_payment.png",
        "img_cap": "Giao diện Cổng công nợ Fintech VietQR & Lịch sử thanh toán",
        "tbl_cap": "Đặc tả giao diện Công nợ VietQR & Lịch sử Thanh toán",
        "screen_name": "Công nợ VietQR & Lịch sử Thanh toán",
        "source_jsp": "src/main/webapp/views/client/debt_v2.jsp & payment_history_v2.jsp",
        "url_servlet": "Routes GET/POST /customer/debt, /payment-history (DebtController.java)",
        "actor": "Khách hàng đã đăng nhập & Quản trị viên",
        "ui_style": "Bộ lọc tab công nợ (Chưa thanh toán / Chờ duyệt đối soát / Đã quyết toán), popup mã VietQR Napas động và lịch sử biên lai giao dịch.",
        "components_6col": [
            ("[1]", "Bộ lọc Trạng thái Công nợ", "Filter Tab Button", "class='nav-link', data-filter='pending/approved/settled'", "Chuyển nhanh giữa các khoản nợ", "Lọc các dòng đơn hàng theo trạng thái thanh toán"),
            ("[2]", "Bảng Khoản nợ cần thanh toán", "Table Component", "class='table-debt', items='${debtList}'", "Hiển thị số tiền nợ, ngày quá hạn", "Theo dõi nghĩa vụ thanh toán của tài khoản"),
            ("[3]", "Hộp thoại Fintech VietQR Động", "QR Modal Component", "id='vietQrModal', sinh mã QR động", "Tự động điền số tiền và mã giao dịch", "Khách quét mã chuyển khoản tất toán nợ"),
            ("[4]", "Bảng Lịch sử Thanh toán", "Table Component", "class='table-payments', items='${paymentHistory}'", "Lọc theo phương thức Chuyển khoản / COD", "Xem biên lai đối soát chuyển khoản ngân hàng")
        ]
    },
    {
        "sec": "3.10.",
        "title": "Dịch vụ căng cước & Yêu cầu bảo hành Serial Laser",
        "img_rel": "docs/Báo Cáo/figures/hinh_40_ui_stringing_warranty.png",
        "img_cap": "Giao diện Dịch vụ căng cước & Đăng ký giám định bảo hành Serial Laser",
        "tbl_cap": "Đặc tả giao diện Dịch vụ Căng cước & Bảo hành Laser",
        "screen_name": "Dịch vụ Đan cước & Bảo hành Serial Laser",
        "source_jsp": "src/main/webapp/views/client/stringing_booking_v2.jsp & warranty_claim_v2.jsp",
        "url_servlet": "Routes GET/POST /stringing/booking, /warranty/claim (WarrantyServlet.java)",
        "actor": "Khách vãng lai, Khách hàng",
        "ui_style": "Biểu mẫu tiếp nhận thẩm định bảo hành vợt theo mã khắc Laser trên nón vợt (Cone Code) và thông tin điều phối dịch vụ căng cước.",
        "components_6col": [
            ("[1]", "Thông báo Điều phối Đan cước", "Card Component", "class='stringing-info-card'", "Tích hợp tại quầy kỹ thuật & online", "Hướng dẫn khách mang vợt đến shop hoặc gửi ship"),
            ("[2]", "Ô nhập Mã Serial Laser", "Textbox", "name='serialVot', id='serialInput'", "required, mã khắc laser trên nón vợt", "Đối soát nguồn gốc đại lý và ngày xuất xưởng"),
            ("[3]", "Hồ sơ Khách hàng & Địa chỉ 34 Tỉnh", "Input Group", "name='fullName', name='phone', name='province'", "Đồng bộ thông tin liên lạc", "Lưu hồ sơ người gửi bảo hành"),
            ("[4]", "Ô mô tả lỗi hư hỏng", "Textarea", "name='moTaLoi', rows='4'", "required, mô tả sập khung, lún gen, đứt cước", "Cung cấp bằng chứng cho KTV giám định bảo hành")
        ]
    },
    {
        "sec": "3.11.",
        "title": "Trung tâm khách hàng & Hồ sơ cá nhân Customer 360",
        "img_rel": "docs/Báo Cáo/figures/hinh_41_ui_customer_hub.png",
        "img_cap": "Giao diện Trung tâm tài khoản Khách hàng, Hồ sơ & Hộp thư thông báo",
        "tbl_cap": "Đặc tả giao diện Không gian Cá nhân Khách hàng",
        "screen_name": "Không gian Khách hàng (Customer Hub)",
        "source_jsp": "src/main/webapp/views/client/customer_command_center_v2.jsp & profile_v2.jsp",
        "url_servlet": "Routes GET/POST /customer/dashboard, /profile, /change-password, /wishlist",
        "actor": "Khách hàng thành viên đã đăng nhập",
        "ui_style": "Bàn điều khiển cá nhân hóa: Bảng tiến độ căng cước thời gian thực, form cập nhật hồ sơ cá nhân và đổi mật khẩu an toàn.",
        "components_6col": [
            ("[1]", "Bảng Tiến độ Căng cước Thời gian thực", "Table Component", "class='table-live-stringing', items='${myStringing}'", "Hiển thị mã phiếu, cây vợt, sức căng, hẹn trả", "Khách theo dõi cây vợt đang đan đến giai đoạn nào"),
            ("[2]", "Biểu mẫu Cập nhật Hồ sơ (/profile)", "Form Component", "form action='/profile', method='POST'", "Cập nhật họ tên, SĐT, CCCD, MST, địa chỉ", "Lưu thông tin định danh mới nhất vào CSDL"),
            ("[3]", "Biểu mẫu Đổi Mật khẩu", "Form Component", "form action='/change-password', method='POST'", "Mật khẩu cũ, Mật khẩu mới, Nhập lại", "Băm bảo mật PBKDF2 cập nhật mật khẩu mới"),
            ("[4]", "Danh sách Yêu thích & Hộp thư", "Card Grid + Modal", "items='${wishlist}', modal id='notificationModal'", "Quản lý sản phẩm yêu thích và thông báo", "Xem thông báo đơn hàng và chuyển nhanh vào giỏ")
        ]
    },
    {
        "sec": "3.12.",
        "title": "Bàn làm việc Kỹ thuật viên (Technician Workbench)",
        "img_rel": "docs/Báo Cáo/figures/hinh_42_ui_technician.png",
        "img_cap": "Giao diện Bàn Làm Việc Kỹ Thuật Viên (workbench_v1/v2.jsp)",
        "tbl_cap": "Đặc tả giao diện Bàn Làm Việc Kỹ Thuật Viên",
        "screen_name": "Bàn Làm Việc Kỹ Thuật Viên",
        "source_jsp": "src/main/webapp/views/technician/workbench_v2.jsp",
        "url_servlet": "Route GET/POST /technician (WorkbenchServlet.java)",
        "actor": "Kỹ thuật viên căng cước (Technician), Quản trị viên (Admin)",
        "ui_style": "Bàn điều khiển kỹ thuật Cyber dark với 2 Tab nghiệp vụ chuyên sâu: Xưởng căng cước điện tử và Trạm thẩm định bảo hành Laser.",
        "components_6col": [
            ("[1]", "Thanh tab chuyển đổi nghiệp vụ", "Tab Navigation", "id='stringing-tab', id='warranty-tab'", "Chuyển giữa Xưởng đan và Trạm bảo hành", "Thay đổi view hiển thị bảng công việc"),
            ("[2]", "Bảng hàng đợi phiếu đan cước", "Table Component", "class='table-tech-queue', items='${stringingList}'", "Hiển thị 8 cột thông tin kỹ thuật", "Quản lý tiến độ từng cây vợt đang căng trên máy"),
            ("[3]", "Nút Nhận đan cây vợt này", "Form Button", "form action='/technician', name='action' value='assignSelf'", "Gán mã KTV hiện tại vào phiếu", "Chuyển trạng thái phiếu sang TIẾP NHẬN"),
            ("[4]", "Modal cập nhật thông số căng", "Modal Form", "id='modalEditSpecs_${t.maPhieuDan}'", "Nhập số ký căng thực tế và kiểu đan", "Ghi nhật ký thông số kỹ thuật chuẩn hóa"),
            ("[5]", "Nút Hoàn tất & Bàn giao", "Submit Button", "form action='/technician', name='action' value='updateStringing'", "Chuyển trạng thái sang HOAN_TAT", "Kích hoạt gửi thông báo SMS/Email mời khách nhận vợt")
        ]
    },
    {
        "sec": "3.13.",
        "title": "Giao diện Admin Dashboard",
        "img_rel": "docs/Báo Cáo/figures/hinh_43_ui_admin_cockpit.png",
        "img_cap": "Giao diện Admin Dashboard (dashboard_v1/v2.jsp)",
        "tbl_cap": "Đặc tả giao diện Admin Dashboard",
        "screen_name": "Admin Dashboard",
        "source_jsp": "src/main/webapp/views/admin/dashboard_v2.jsp & financial_pnl_v2.jsp",
        "url_servlet": "Routes GET /admin/dashboard/V2, /admin/financial/pnl (AdminDashboardServlet.java)",
        "actor": "Quản trị viên (Admin), Ban Giám đốc",
        "ui_style": "Bảng điều khiển kinh doanh cấp cao: 4 thẻ KPI chỉ số doanh thu, biểu đồ cột tuần, biểu đồ tròn danh mục và bảng báo cáo P&L chi tiết.",
        "components_6col": [
            ("[1]", "Bộ lọc ngày tháng báo cáo", "Date Input Form", "name='startDate', name='endDate', type='date'", "required, định dạng YYYY-MM-DD", "Lọc lại số liệu doanh thu trong khoảng thời gian"),
            ("[2]", "Nút Xuất Báo cáo Tài chính P&L", "Action Button", "href='/admin/financial/pnl'", "Nút màu xanh ngọc", "Chuyển sang trang hạch toán doanh thu và giá vốn"),
            ("[3]", "4 Thẻ KPI chỉ số vận hành", "Metric Cards", "Doanh thu, Đơn hàng, Phiếu đan, Tồn kho", "Truy vấn thời gian thực từ SQL Server", "Cung cấp cái nhìn tổng quan cho nhà quản lý"),
            ("[4]", "Biểu đồ cột doanh thu Chart.js", "Canvas Component", "id='revenueChart'", "Vẽ biểu đồ doanh thu theo ngày", "Phân tích xu hướng biến động doanh thu bán vợt"),
            ("[5]", "Bảng Top sản phẩm bán chạy", "Table Component", "class='table-top-products', 4 cột", "Lấy từ view CSDL", "Nhận diện sản phẩm được khách hàng ưa chuộng")
        ]
    },
    {
        "sec": "3.14.",
        "title": "Quản trị sản phẩm, Danh mục, Tồn kho & Giảm giá",
        "img_rel": "docs/Báo Cáo/figures/hinh_44_ui_admin_catalog.png",
        "img_cap": "Giao diện Quản trị Sản phẩm, Danh mục & Mã giảm giá (Admin CRUD)",
        "tbl_cap": "Đặc tả giao diện Quản trị Sản phẩm & Danh mục",
        "screen_name": "Quản trị Sản phẩm & Danh mục (Admin Product CRUD)",
        "source_jsp": "src/main/webapp/views/admin/manage_product_v2.jsp & product_form_v2.jsp & manage_category_v2.jsp",
        "url_servlet": "Routes GET/POST /admin/products, /admin/categories (AdminProductServlet.java)",
        "actor": "Quản trị viên (Admin), Quản lý kho",
        "ui_style": "Bảng dữ liệu DataTables chuyên nghiệp, thanh công cụ tìm kiếm lọc theo danh mục, nút chuyển đổi trạng thái Switch toggle, form upload ảnh Multipart Part an toàn.",
        "components_6col": [
            ("[1]", "Nút Thêm sản phẩm mới", "Button Link", "href='${pageContext.request.contextPath}/admin/products?action=add'", "Nút màu xanh lá cây", "Mở biểu mẫu nhập liệu sản phẩm mới"),
            ("[2]", "Ô tìm kiếm sản phẩm", "Textbox", "id='searchProductKeyword', placeholder='Tìm kiếm theo Tên...'", "Lọc tức thì bằng JS hoặc submit", "Tìm kiếm nhanh theo mã hoặc tên vợt"),
            ("[3]", "Bảng dữ liệu sản phẩm CRUD", "Table Component", "class='table-admin-products', items='${products}'", "Hiển thị 7 cột thông tin chi tiết", "Xem danh sách và thực hiện các thao tác quản trị"),
            ("[4]", "Biểu mẫu nhập liệu sản phẩm", "Form Multipart", "form action='/admin/products', enctype='multipart/form-data'", "Có kiểm tra validate đầy đủ", "Nhập thông số kỹ thuật, giá bán và tồn kho"),
            ("[5]", "Ô tải tệp tin hình ảnh vợt", "File Input", "id='hinhAnh', name='hinhAnh', accept='image/*'", "Kiểm tra đuôi ảnh qua FileUtil", "Tải ảnh đại diện vợt lên thư mục uploads an toàn"),
            ("[6]", "Nút Lưu thông tin sản phẩm", "Submit Button", "type='submit', class='btn-save-product'", "Gửi POST /admin/products", "Thực thi insert hoặc update vào bảng SAN_PHAM")
        ]
    },
    {
        "sec": "3.15.",
        "title": "Quản trị đơn hàng & Duyệt đối soát thanh toán VietQR",
        "img_rel": "docs/Báo Cáo/figures/hinh_45_ui_admin_orders.png",
        "img_cap": "Giao diện Quản trị Đơn hàng & Duyệt đối soát thanh toán VietQR",
        "tbl_cap": "Đặc tả giao diện Quản trị Đơn hàng & Đối soát VietQR",
        "screen_name": "Quản trị Đơn hàng & Đối soát VietQR",
        "source_jsp": "src/main/webapp/views/admin/manage_order_v2.jsp & manage_payment_v2.jsp",
        "url_servlet": "Routes GET/POST /admin/orders, /admin/payments (AdminOrderServlet.java)",
        "actor": "Quản trị viên (Admin), Kế toán thanh toán",
        "ui_style": "Giao diện quản lý quy trình đơn hàng FSM (Finite State Machine) với badge trạng thái màu sắc riêng biệt, modal xem chi tiết sản phẩm và nút xuất file Excel.",
        "components_6col": [
            ("[1]", "Các thẻ thống kê trạng thái đơn", "Badge Counter Cards", "Số lượng đơn theo 4 trạng thái", "Cập nhật realtime từ CSDL", "Hiển thị nhanh tải lượng công việc cần xử lý"),
            ("[2]", "Ô tìm kiếm nhanh đơn hàng", "Textbox", "id='searchOrder', placeholder='Tìm kiếm nhanh...'", "Tìm theo mã số đơn, tên khách hoặc SĐT", "Lọc các đơn hàng phù hợp"),
            ("[3]", "Bảng danh sách đơn hàng", "Table Component", "class='table-orders', items='${orders}'", "Hiển thị 6 cột thông tin", "Theo dõi dòng tiền và tiến độ giao vận"),
            ("[4]", "Dropdown chuyển đổi trạng thái", "Select Box", "name='trangThai', class='form-select-sm'", "Tuân thủ máy trạng thái FSM", "Chọn trạng thái tiếp theo cho đơn hàng"),
            ("[5]", "Nút Lưu cập nhật trạng thái", "Submit Button", "form action='/admin/orders', name='action' value='updateStatus'", "Kèm id đơn hàng và csrfToken", "Cập nhật trạng thái và tự động gửi email/SMS thông báo")
        ]
    },
    {
        "sec": "3.16.",
        "title": "Quản trị người dùng, Phân quyền & Nhật ký Audit Logs",
        "img_rel": "docs/Báo Cáo/figures/hinh_46_ui_admin_users.png",
        "img_cap": "Giao diện Quản trị Người dùng, Phân quyền RBAC & Nhật ký Audit Logs",
        "tbl_cap": "Đặc tả giao diện Quản trị Người dùng & Nhật ký Audit Logs",
        "screen_name": "Quản trị Người dùng & Nhật ký Audit Logs",
        "source_jsp": "src/main/webapp/views/admin/manage_user_v2.jsp & manage_logs_v2.jsp",
        "url_servlet": "Routes GET/POST /admin/users, /admin/logs (AdminUserServlet.java & AdminLogServlet.java)",
        "actor": "Quản trị viên tối cao (Super Admin)",
        "ui_style": "Bảng phân quyền tài khoản RBAC (Admin / Customer), nút chuyển đổi khóa tài khoản an toàn và bảng nhật ký kiểm toán ghi lại mọi thay đổi CSDL.",
        "components_6col": [
            ("[1]", "Bảng Người dùng hệ thống", "Table Component", "class='table-users', items='${users}'", "Hiển thị họ tên, email, vai trò, trạng thái", "Quản lý danh sách tài khoản toàn hệ thống"),
            ("[2]", "Dropdown Phân quyền Vai trò", "Select Box", "name='vaiTro', value='Admin' hoặc 'Customer'", "Chỉ Admin mới có quyền đổi vai trò", "Cấp quyền truy cập khu vực quản trị"),
            ("[3]", "Nút Khóa / Mở khóa tài khoản", "Action Button", "form action='/admin/users', name='action' value='toggleLock'", "Khóa tài khoản vi phạm chính sách", "Vô hiệu hóa quyền đăng nhập tức thì"),
            ("[4]", "Bảng Nhật ký Kiểm toán (Audit Logs)", "Table Component", "class='table-audit-logs', items='${logs}'", "Ghi lại IP, thời gian, hành động, bảng CSDL", "Phục vụ điều tra an ninh và kiểm soát gian lận")
        ]
    }
]
