# MASTER BLUEPRINT & COMPREHENSIVE EXECUTION PLAN: BADMINTON SHOP ENTERPRISE PLATFORM
> **Hệ Thống:** Website Thương Mại Điện Tử & Dịch Vụ Kỹ Thuật Cầu Lông Cao Cấp - Badminton Shop  
> **Phiên bản:** 3.0 LTS (Chuẩn mực Học thuật & Doanh nghiệp FPT Polytechnic - Biểu mẫu 07.01.16-BM/FPL/HDCV/FE)  
> **Kiến trúc:** Phân tầng MVC 3 lớp (Java Servlet 6.0 / Jakarta EE / HikariCP / MS SQL Server / JSP Modern CyberV2 & Luxury Gold 2026 / ES6+ Modular)  
> **Tài liệu đặc tả:** Dành cho Kỹ sư Phần mềm Cấp cao, AI Coding Agent và Hội đồng Bảo vệ Đồ án Tốt nghiệp  

---

## MỤC LỤC TỔNG THỂ
1. [BỐI CẢNH DỰ ÁN, MỤC TIÊU & PHẠM VI 3 ROLES](#1-bối-cảnh-dự-án-mục-tiêu--phạm-vi-3-roles)
2. [KIẾN TRÚC KỸ THUẬT & CÔNG NGHỆ ÁP DỤNG](#2-kiến-trúc-kỹ-thuật--công-nghệ-áp-dụng)
3. [MÔ HÌNH DỮ LIỆU & QUY CHUẨN CSDL 33 BẢNG](#3-mô-hình-dữ-liệu--quy-chuẩn-csdl-33-bảng)
4. [ĐẶC TẢ CHI TIẾT 20 USE CASES TOÀN HỆ THỐNG](#4-đặc-tả-chi-tiết-20-use-cases-toàn-hệ-thống)
5. [5 PHÂN HỆ NGHIỆP VỤ CỐT LÕI VƯỢT TRỘI](#5-5-phân-hệ-nghiệp-vụ-cốt-lõi-vượt-trội)
6. [KẾ HOẠCH TRIỂN KHAI 6 GIAI ĐOẠN (EXECUTION PHASES)](#6-kế-hoạch-triển-khai-6-giai-đoạn-execution-phases)
7. [CHIẾN LƯỢC KIỂM THỬ TOÀN DIỆN & QA AUTOMATION](#7-chiến-lược-kiểm-thử-toàn-diện--qa-automation)
8. [HƯỚNG DẪN TRIỂN KHAI CLOUD VPS PRODUCTION](#8-hướng-dẫn-triển-khai-cloud-vps-production)

---

## 1. BỐI CẢNH DỰ ÁN, MỤC TIÊU & PHẠM VI 3 ROLES

### 1.1. Hiện trạng & Nỗi đau thị trường Cầu lông Việt Nam (Pain Points)
* **Vấn nạn hàng giả, hàng nhái tràn lan:** Người chơi thể thao bỏ ra 2 - 6 triệu VNĐ cho cây vợt cao cấp (Yonex, Victor, Li-Ning) nhưng đối mặt với hàng fake tinh vi, không có hệ thống tra cứu tem/serial laser từ hãng độc bản.
* **Tư vấn lối đánh mơ hồ, thiếu khoa học:** Khách hàng thường mua vợt theo cảm tính hoặc vận động viên thần tượng mà không nắm rõ trọng lượng (3U/4U/5U), chu vi cán (G5/G6), điểm cân bằng (Head-Heavy/Even/Head-Light) và độ cứng thân vợt.
* **Dịch vụ kỹ thuật căng cước thủ công, thiếu chuẩn mực:** Căng sai số kg (lbs), đan sai kiểu dây (2 nút vs 4 nút chuẩn hãng Yonex) làm biến dạng khung vợt và sụt giảm tuổi thọ dây.
* **Thanh toán & Hạch toán rời rạc:** Thiếu công cụ xuất hóa đơn điện tử tự động chuẩn FRS cho câu lạc bộ/doanh nghiệp, thiếu quản lý ví công nợ đại lý và báo cáo lãi lỗ PnL thời gian thực.

### 1.2. Mục tiêu Giải pháp của Badminton Shop Platform
Xây dựng một nền tảng thương mại điện tử chuyên sâu chuẩn Enterprise kết hợp dịch vụ kỹ thuật số toàn diện:
1. Số hóa **100 sản phẩm vợt thật** kèm trình **xoay ảnh 360°** và thông số thực chiến.
2. Hệ thống **Bảo hành Laser tuần tự độc bản** (cấp Serial nón vợt không trùng lặp khi hoàn tất đơn hàng).
3. Đặt lịch **Dịch vụ Kỹ thuật Căng cước theo lbs** chuẩn 4 nút Yonex quốc tế.
4. Tự động hóa **Xuất hóa đơn DOCX chuẩn FRS** có mã QR và chữ ký số.
5. **AI Copilot** đóng vai trò Chuyên gia cầu lông phân tích lối đánh và đưa ra gợi ý sản phẩm phù hợp.
6. **Command Center Cockpit** cho Quản trị viên theo dõi doanh thu thuần, giá vốn hàng bán COGS và tỷ suất lợi nhuận gộp.

### 1.3. Mô hình Phân quyền Nghiêm ngặt 3 Tác nhân (Strict 3-Role Standard)
Khác với các hệ thống cồng kềnh, hệ thống áp dụng triết lý phân quyền tối giản, trực diện và an toàn tuyệt đối:
* **Khách vãng lai (Guest):** 
  - Duyệt danh mục, tìm kiếm Live Search, lọc sản phẩm theo 5 thương hiệu lớn (Apacs, Yonex, Victor, Li-Ning, Mizuno).
  - Trải nghiệm tương tác xem vợt 360 độ, so sánh thông số kỹ thuật thực chiến.
  - Tra cứu công khai thông tin Bảo hành Laser và xem chính sách hậu mãi.
  - Thêm sản phẩm vào giỏ hàng tạm lưu trữ Local Storage/Session.
  - Đăng ký tài khoản thành viên mới và kích hoạt tài khoản.
* **Khách hàng thành viên (Customer):**
  - Đầy đủ quyền của Guest, kèm theo phiên đăng nhập xác thực an toàn.
  - Quản lý Giỏ hàng nguyên tử & Đặt hàng online (COD, Chuyển khoản VietQR, Ghi nợ đại lý).
  - Tự động nhận Phiếu bảo hành Laser và mã Serial khắc nón vợt ngay khi đơn hàng thành công.
  - Đặt lịch dịch vụ Kỹ thuật Căng cước vợt: chọn loại dây (BG65, BG80...), số lbs (18 - 32 lbs), kiểu đan.
  - Theo dõi lộ trình đơn hàng thời gian thực & Tải xuống Hóa đơn điện tử DOCX chuẩn FRS.
  - Đánh giá sản phẩm đã mua và gửi khiếu nại bảo hành online kèm hình ảnh thẩm định.
  - Quản lý Hồ sơ cá nhân 360, danh sách yêu thích Wishlist, tương tác AI Copilot và kiểm soát Ví công nợ.
* **Quản trị viên (Admin):**
  - Điều hành Trung tâm Chỉ huy Cockpit Dashboard với các biểu đồ tài chính trực quan.
  - Quản lý Danh mục, Thương hiệu và 100 Sản phẩm (CRUD, thông số vật lý, upload bộ ảnh 360°).
  - Quản lý Chuỗi cung ứng: Quản lý Nhà cung cấp, Lập phiếu nhập kho, Cập nhật tồn kho tự động.
  - Quản lý & Cập nhật trạng thái vòng đời Đơn hàng (Chờ duyệt -> Đang xử lý -> Đang giao -> Hoàn tất -> Đã hủy).
  - Thẩm định kỹ thuật & Xử lý yêu cầu bảo hành Laser từ hãng.
  - Tiếp nhận & Điều phối tiến độ Dịch vụ Căng cước vợt cho kỹ thuật viên.
  - Quản lý Khách hàng 360 & Cấp/Khóa hạn mức Ví công nợ B2B.
  - Quản lý Voucher, Khuyến mãi Flash Sale theo thời gian thực.
  - Xem Báo cáo Tài chính PnL (Doanh thu thuần, Giá vốn COGS, Lợi nhuận gộp).
  - Giám sát Nhật ký Kiểm toán Hệ thống (Audit Logs) truy vết mọi thao tác nhạy cảm.

---

## 2. KIẾN TRÚC KỸ THUẬT & CÔNG NGHỆ ÁP DỤNG

### 2.1. Ngăn xếp Công nghệ (Technology Stack)
* **Backend Runtime:** Java 21 LTS, Jakarta EE 10 / Servlet 6.0, Apache Tomcat 10.1+.
* **Database & Persistence:** Microsoft SQL Server 2022 (cổng `51173`, Database `BadmintonShopDB`), kết nối qua HikariCP Connection Pool siêu tốc.
* **Frontend View Layer:** JSP (JavaServer Pages), JSTL 3.0, Modern CSS CyberV2 Gradient kết hợp Luxury Gold 2026.
* **Client-Side Scripting:** Vanilla Modern JavaScript (ES2024+, Native ES Modules, Async/Await, Fetch API, không phụ thuộc jQuery).
* **Document Processing:** Apache POI 5.2+ (Xử lý template DOCX chuẩn FRS, parse bảng biểu và format hóa đơn).
* **AI & External APIs:** Google Gemini API (AI Copilot Racket Recommender), VietQR API (sinh mã QR thanh toán ngân hàng tự động).
* **Security & Crypto:** BCrypt 0.4+ Password Hashing, CSRF Double-Submit Cookie, XSS HTML Escaping, SQL Injection PreparedStatement 100%.

### 2.2. Sơ đồ Luồng Dữ liệu Kiến trúc Phân tầng (Layered Architecture Flow)
```mermaid
graph TD
    Client["Trình duyệt Client (Guest / Customer / Admin)"] -->|HTTPS Requests| Nginx["Nginx Reverse Proxy / SSL Let's Encrypt"]
    Nginx -->|Proxy Pass 8080| Tomcat["Apache Tomcat 10.1 (Web Container)"]
    Tomcat --> Filters["Security Pipeline (UTF8Filter -> CSRFFilter -> AuthFilter)"]
    Filters -->|Request Router| Servlets["Controller Layer (64 Servlets chuyên trách)"]
    Servlets --> Services["Service Layer (Business Logic, Validation, AI & PnL Engine)"]
    Services --> DAOs["Data Access Object Layer (23 DAOs giao tiếp CSDL)"]
    DAOs --> HikariPool["HikariCP Connection Pool (Max: 20, Min Idle: 5)"]
    HikariPool --> SQLServer[("Microsoft SQL Server 2022: BadmintonShopDB (33 Bảng)")]
    Services -.-> ApachePOI["Apache POI (Sinh Hóa Đơn DOCX)"]
    Services -.-> GeminiAI["Google Gemini Pro (AI Copilot Tư Vấn Lối Đánh)"]
    Servlets --> Views["View Layer (143 JSP Templates + Modular JS)"]
    Views --> Client
```

---

## 3. MÔ HÌNH DỮ LIỆU & QUY CHUẨN CSDL 33 BẢNG

### 3.1. Phân nhóm Thực thể (Entity Clusters)
Toàn bộ CSDL gồm 33 bảng được chuẩn hóa ở dạng chuẩn 3NF, phân bổ thành 6 cụm nghiệp vụ chặt chẽ:
1. **Cụm Người dùng & Phân quyền (Security & User 360):** `NguoiDung`, `KhachHang`, `CaLamViec`, `NhatKyHoatDong`.
2. **Cụm Sản phẩm & Danh mục (Catalog & Inventory):** `ThuongHieu`, `DanhMuc`, `SanPham`, `HinhAnhSanPham`, `ThongSoVot`, `NhaCungCap`, `PhieuNhap`, `ChiTietPhieuNhap`.
3. **Cụm Bán hàng & Giỏ hàng (Cart & Order Processing):** `GioHang`, `ChiTietGioHang`, `DonHang`, `ChiTietDonHang`, `KhuyenMai`, `LichSuSuDungVoucher`.
4. **Cụm Dịch vụ Kỹ thuật & Bảo hành (Laser Warranty & Stringing):** `BaoHanhSanPham`, `DichVuDanCuoc`, `LichHenDanCuoc`, `LoaiCuocVot`.
5. **Cụm Tài chính, Hóa đơn & Công nợ (Finance, Invoicing & Debt):** `HoaDon`, `HoaDonChiTiet`, `ViCongNo`, `LichSuGiaoDich`, `BaoCaoPnL`.
6. **Cụm Tương tác, CSKH & Truyền thông (Engagement & Feedback):** `DanhGia`, `PhanHoiDanhGia`, `LienHe`, `TinTuc`, `Banner`, `ThongBao`.

### 3.2. Tiêu chuẩn Thiết kế CSDL Chuẩn FPT
* **Toàn vẹn Dữ liệu:** 100% các bảng đều có Khóa chính (`PK`), Khóa ngoại (`FK`) có định danh rõ ràng, chỉ mục (`Index`) trên các trường thường xuyên tìm kiếm (`MaDonHang`, `SoDienThoai`, `MaBaoHanh`, `delete_flag`).
* **Cơ chế Xóa mềm (Soft Delete):** Mọi bảng dữ liệu kế toán và danh mục đều chứa cột `delete_flag BIT DEFAULT 0`. Tuyệt đối không xóa vật lý (Hard Delete) để bảo tồn dữ liệu kiểm toán và lịch sử giao dịch.
* **Kiểu dữ liệu:** Sử dụng `NVARCHAR` cho chuỗi tiếng Việt Unicode, `DECIMAL(18,2)` cho tiền tệ tài chính, `DATETIME2` cho dấu vết thời gian chính xác mili-giây.

---

## 4. ĐẶC TẢ CHI TIẾT 20 USE CASES TOÀN HỆ THỐNG
*(Khớp chính xác 100% với Sơ đồ Use Case chuẩn Draw.io và bareme chấm thi của Hội đồng)*

### 4.1. Nhóm Chức năng Chung & Khách hàng (Customer Portal - Cột Trái)
* **UC01: Đăng ký tài khoản (Guest):** Khách điền họ tên, số điện thoại, email, mật khẩu. Hệ thống kiểm thực độ mạnh mật khẩu, kiểm tra trùng lặp email và tạo tài khoản Customer mới.
* **UC02: Tìm kiếm, lọc & Xem 100 sản phẩm (Guest, Customer):** Duyệt danh mục 5 thương hiệu, lọc theo giá, điểm cân bằng, độ cứng, trọng lượng; xem ảnh xoay 360° tương tác mượt mà.
* **UC03: Tra cứu bảo hành Laser & Xem chính sách (Guest, Customer):** Nhập mã Serial khắc laser nón vợt (`APAC0001`, `YNEX0001`...) để xem nguồn gốc xuất xứ, ngày kích hoạt, thời hạn bảo hành mà KHÔNG CẦN đăng nhập.
* **UC04: Đăng nhập / Đăng xuất (Guest, Customer, Admin):** Xác thực tài khoản bằng BCrypt và Session.
  - *Quan hệ mở rộng:* `Quên mật khẩu / OTP` ..> `UC04: Đăng nhập / Đăng xuất` : `<<extend>>` (kích hoạt khi quên mật khẩu).
* **UC05: Quản lý hồ sơ cá nhân & Ví công nợ (Customer):** Cập nhật địa chỉ nhận hàng, theo dõi hạn mức công nợ và lịch sử đối soát số dư cá nhân.
  - *Quan hệ bắt buộc:* `UC05` ..> `UC04: Đăng nhập` : `<<include>>`.
* **UC06: Quản lý danh sách yêu thích & AI Copilot (Customer):** Lưu sản phẩm yêu thích; kích hoạt AI Copilot nhập chiều cao, lực cổ tay, lối đánh để nhận tư vấn vợt phù hợp nhất.
  - *Quan hệ mở rộng:* `UC06` ..> `UC02: Xem sản phẩm` : `<<extend>>`.
* **UC07: Quản lý Giỏ hàng & Đặt hàng online (Customer):** Thêm vào giỏ, nhập voucher giảm giá, chọn phương thức thanh toán (COD/VietQR/Công nợ). Khi đặt hàng thành công, hệ thống tự động trừ tồn kho và sinh mã bảo hành Laser.
  - *Quan hệ bắt buộc:* `UC07` ..> `UC04: Đăng nhập` : `<<include>>`.
* **UC08: Đặt lịch Dịch vụ Kỹ thuật Căng cước Vợt (Customer):** Chọn loại cước (Yonex BG65, BG66 Ultimax, BG80 Power...), chọn số lbs (20 - 30 lbs), chọn kiểu đan 4 nút và chọn khung giờ hẹn mang vợt tới shop.
  - *Quan hệ bắt buộc:* `UC08` ..> `UC04: Đăng nhập` : `<<include>>`.
* **UC09: Theo dõi đơn hàng & Xuất hóa đơn DOCX (Customer):** Tra cứu tiến độ giao hàng (timeline trực quan); bấm nút xuất hóa đơn điện tử DOCX chuẩn FRS khi đơn hàng hoàn tất.
  - *Quan hệ mở rộng:* `UC09: Xuất hóa đơn DOCX` ..> `UC07: Đặt hàng online` : `<<extend>>`.
* **UC10: Đánh giá sản phẩm & Gửi khiếu nại bảo hành (Customer):** Viết review, chấm sao cho sản phẩm đã mua; gửi hồ sơ khiếu nại bảo hành kèm ảnh chụp vết nứt/gãy vợt.
  - *Quan hệ mở rộng:* `UC10` ..> `UC09: Đơn hàng đã mua` : `<<extend>>`.

### 4.2. Nhóm Chức năng Vận hành & Quản trị (Admin Dashboard - Cột Phải)
* **UC11: Quản lý Danh mục & Thương hiệu (Admin):** Thêm, sửa, ẩn/hiện danh mục sản phẩm và thông tin 5 hãng vợt tài trợ.
* **UC12: Quản lý 100 Sản phẩm & Thông số thực chiến (Admin):** Quản lý chi tiết giá nhập, giá bán lẻ, điểm cân bằng (mm), trọng lượng (U), chu vi cán (G), sức căng tối đa (lbs) và bộ sưu tập ảnh 360°.
* **UC13: Quản lý Kho hàng & Nhập kho Nhà cung cấp (Admin):** Lập phiếu nhập kho từ NCC chính hãng, tự động tính giá vốn bình quân gia quyền và cập nhật số lượng tồn kho.
  - *Quan hệ bắt buộc:* `UC13: Quản lý kho` ..> `UC12: Quản lý sản phẩm` : `<<include>>`.
* **UC14: Quản lý & Cập nhật Trạng thái Đơn hàng (Admin):** Duyệt đơn, cập nhật trạng thái giao vận, hủy đơn hoàn tiền và ghi nhận doanh thu kế toán.
* **UC15: Thẩm định Kỹ thuật & Xử lý Bảo hành Laser (Admin):** Tiếp nhận yêu cầu bảo hành, đối chiếu số Serial khắc laser với dữ liệu xuất kho, nhập biên bản thẩm định từ hãng (Chấp thuận đổi mới / Từ chối do va chạm cạch cầu).
* **UC16: Tiếp nhận & Cập nhật Tiến độ Căng cước (Admin):** Phân công kỹ thuật viên đan vợt, ghi nhận thông số máy kéo điện tử, cập nhật trạng thái `Đã căng xong - Sẵn sàng bàn giao`.
* **UC17: Quản lý Khách hàng 360 & Hạn mức Công nợ (Admin):** Xem hồ sơ tiêu dùng trọn đời (LTV), lịch sử đơn hàng, thiết lập và khóa/mở hạn mức nợ cho các câu lạc bộ/đại lý uy tín.
* **UC18: Quản lý Voucher & Chương trình Khuyến mãi (Admin):** Thiết lập mã giảm giá theo %, số tiền cố định, điều kiện đơn tối thiểu và cấu hình đợt Flash Sale tự động bật/tắt theo giờ.
* **UC19: Báo cáo Tài chính PnL (Admin):** Bảng tổng hợp Doanh thu thuần, Giá vốn hàng bán (COGS), Lợi nhuận gộp, biên lợi nhuận (%) theo ngày/tháng/quý.
  - *Quan hệ bắt buộc:* `UC19: Báo cáo PnL` ..> `UC14: Quản lý đơn hàng` : `<<include>>`.
* **UC20: Giám sát Chỉ huy Cockpit & Nhật ký Kiểm toán (Admin):** Trung tâm điều hành thời gian thực, hiển thị chỉ số sức khỏe hệ thống, cảnh báo tồn kho dưới định mức và truy vết audit log toàn hệ thống.

---

## 5. 5 PHÂN HỆ NGHIỆP VỤ CỐT LÕI VƯỢT TRỘI

### 5.1. Danh mục 100 Vợt Thật & Trình Xem 360° Độc Bản
* Phủ sóng 100 mẫu vợt thực tế từ các dòng huyền thoại: Yonex Astrox/Nanoflare, Victor Thruster/Auraspeed, Li-Ning Aeronaut/Halbertec, Apacs Z-Ziggler, Mizuno Fortius.
* Tích hợp `product-360-viewer.js`: Cho phép khách hàng xoay tròn 360 độ thân vợt mượt mà bằng cử chỉ vuốt chuột hoặc cảm ứng trên điện thoại.
* Ma trận thông số thực chiến: Thước đo trực quan Điểm cân bằng (Nặng đầu - Công thủ - Nhẹ đầu), Độ dẻo thân vợt (Dẻo - Trung bình - Cứng), Sức căng tối đa (28 - 35 lbs).

### 5.2. Công nghệ Bảo hành Laser Tuần tự Độc bản
* Khi đơn hàng chuyển sang trạng thái thành công, hệ thống tự động kích hoạt tiến trình sinh mã:
  - Mã phiếu bảo hành hệ thống: `BH` + 6 chữ số tăng dần (`BH000001`, `BH000002`...).
  - Mã khắc Laser trên nón vợt: 4 ký tự viết tắt thương hiệu + 4 chữ số tuần tự (`APAC0001`, `YNEX0001`, `VICT0001`, `LNIN0001`, `MIZU0001`).
* Khách hàng chỉ cần quét mã QR hoặc nhập Serial laser trên trang `/warranty/lookup` là hiển thị đầy đủ ngày xuất kho, ngày kích hoạt, thời hạn và tên cửa hàng phân phối.

### 5.3. Dịch vụ Kỹ thuật Căng cước Vợt 4 Nút Chuẩn Quốc tế
* Module chuyên biệt giải quyết dịch vụ kỹ thuật: Khách hàng tùy chọn cước trợ lực cao, cước bền hoặc cước kiểm soát cầu; chọn lực căng chính xác đến từng 0.5 lbs.
* Kỹ thuật viên thao tác trên phần mềm ghi nhận: Số máy căng, lực kéo dây dọc (Main lbs), lực kéo dây ngang (Cross lbs + 2 lbs chuẩn Yonex) và in tem kỹ thuật dán lên nón vợt.

### 5.4. Tự động hóa Xuất Hóa đơn Điện tử DOCX Chuẩn FRS
* Ứng dụng Apache POI xử lý template DOCX chuẩn FRS (Financial Reporting Standard): Tự động điền thông tin người mua, bảng kê chi tiết sản phẩm, đơn giá, thuế VAT 8%, số tiền bằng chữ, mã tra cứu hóa đơn và chữ ký số điện tử của doanh nghiệp.
* Hỗ trợ tích hợp tự động gợi ý tra cứu Mã Số Thuế (MST) và Địa chỉ công ty khi khách hàng có nhu cầu xuất hóa đơn đỏ.

### 5.5. AI Copilot Racket Advisory & Báo cáo Tài chính PnL
* **AI Copilot:** Chatbot AI am hiểu chuyên môn thể thao, tiếp nhận thông tin người chơi (Trình độ: Mới chơi / Trung bình / Bán chuyên; Lối đánh: Đập cầu uy lực / Phản tạt nhanh / Điều cầu dẻo dai; Cổ tay: Khỏe / Yếu) để gợi ý chính xác 3 cây vợt tối ưu kèm lý giải cặn kẽ.
* **PnL Engine:** Báo cáo lãi lỗ tức thì theo công thức kế toán chuẩn:
  $$\text{Lãi gộp} = \text{Doanh thu thuần (đã trừ voucher/chiết khấu)} - \text{Giá vốn COGS (tính theo FIFO/Bình quân gia quyền)}$$

---

## 6. KẾ HOẠCH TRIỂN KHAI 6 GIAI ĐOẠN (EXECUTION PHASES)

### GIAI ĐOẠN 1: NỀN TẢNG KIẾN TRÚC, CSDL & BẢO MẬT PHÂN QUYỀN (Tuần 1 - 2)
* **W1.1:** Khởi tạo cấu trúc dự án Maven Java 21, cấu hình Tomcat 10.1 và HikariCP Connection Pool kết nối MS SQL Server `BadmintonShopDB`.
* **W1.2:** Thiết kế và nạp cấu trúc 33 bảng CSDL chuẩn 3NF, ràng buộc PK/FK, chỉ mục và các cột xóa mềm `delete_flag`.
* **W1.3:** Xây dựng bộ ba Filter bảo mật: `UTF8Filter`, `CSRFFilter` (Double Submit Cookie), và `AuthFilter` phân quyền nghiêm ngặt 3 Roles (Guest, Customer, Admin).
* **W1.4:** Hiện thực thuật toán mã hóa mật khẩu BCrypt kèm Salt và các tiện ích kiểm thực đầu vào (Regex Email, SĐT, CCCD, MST).

### GIAI ĐOẠN 2: CATALOG 100 SẢN PHẨM THỰC CHIẾN, 360 VIEWER & GIỎ HÀNG (Tuần 3 - 4)
* **W2.1:** Xây dựng ProductDAO, CategoryDAO, BrandDAO với đầy đủ các hàm truy vấn phân trang, tìm kiếm đa tiêu chí và tối ưu chống N+1 query.
* **W2.2:** Nạp bộ dữ liệu thật 100 sản phẩm vợt cầu lông cao cấp kèm đầy đủ thông số vật lý thực chiến.
* **W2.3:** Tích hợp bộ thư viện `product-360-viewer.js` và `modern-experience.js` xử lý tương tác xoay ảnh đa góc nhìn.
* **W2.4:** Hiện thực Giỏ hàng nguyên tử (Atomic Cart): Thao tác thêm, sửa số lượng, xóa, tính tổng tiền, kiểm tra tồn kho realtime và đồng bộ LocalStorage/Session.

### GIAI ĐOẠN 3: THANH TOÁN ĐA KÊNH, BẢO HÀNH LASER & DỊCH VỤ CĂNG CƯỚC (Tuần 5 - 6)
* **W3.1:** Xây dựng quy trình Checkout đa phương thức: COD, Chuyển khoản ngân hàng VietQR sinh mã động, và Ghi nhận công nợ (DEBT).
* **W3.2:** Lập trình cơ chế Transaction quản lý đơn hàng: Trừ tồn kho đồng thời, khóa bản ghi chống Race Condition khi có nhiều người cùng mua.
* **W3.3:** Xây dựng Engine sinh mã Bảo hành Laser tuần tự (`BH000001`, `APAC0001`...) và trang tra cứu công khai không cần đăng nhập.
* **W3.4:** Hoàn thiện Module Đặt lịch Dịch vụ Căng cước Vợt theo lbs, quản lý danh mục dây cước và khung giờ hẹn.

### GIAI ĐOẠN 4: ADMIN COMMAND CENTER, QUẢN TRỊ 360 & BÁO CÁO PnL (Tuần 7 - 8)
* **W4.1:** Thiết kế Giao diện Admin Cockpit Dashboard theo phong cách CyberV2 UltraVivid: Biểu đồ doanh thu, thống kê đơn hàng và cảnh báo tồn kho.
* **W4.2:** Hiện thực phân hệ Quản lý Nhà cung cấp, Nhập kho (Purchase Order) và cập nhật giá vốn COGS tự động.
* **W4.3:** Xây dựng Module Quản lý Khách hàng 360, lịch sử giao dịch và cấp/khóa hạn mức ví công nợ.
* **W4.4:** Lập trình Engine Báo cáo Tài chính PnL: Phân tích doanh thu thuần, giá vốn và lợi nhuận gộp theo thời gian thực.
* **W4.5:** Xây dựng Module tiếp nhận và thẩm định bảo hành laser hãng, tiếp nhận đơn căng cước vợt.

### GIAI ĐOẠN 5: TỰ ĐỘNG HÓA XUẤT HÓA ĐƠN DOCX & AI COPILOT TƯ VẤN (Tuần 9 - 10)
* **W5.1:** Tích hợp Apache POI: Thiết kế template Word DOCX chuẩn FRS, ánh xạ dữ liệu đơn hàng và xuất file tải về tốc độ cao.
* **W5.2:** Tích hợp Google Gemini API: Xây dựng AI Copilot chuyên gia cầu lông hỗ trợ tư vấn trực tuyến cho khách hàng.
* **W5.3:** Hoàn thiện hệ thống Đánh giá sản phẩm (Rating/Review) và Gửi khiếu nại bảo hành trực tuyến kèm upload ảnh lỗi.
* **W5.4:** Xây dựng phân hệ Quản lý Voucher, mã giảm giá và chiến dịch Flash Sale đếm ngược thời gian thực.

### GIAI ĐOẠN 6: KIỂM THỬ TOÀN DIỆN, ĐÓNG GÓI WAR & TRIỂN KHAI CLOUD (Tuần 11 - 12)
* **W6.1:** Thực thi toàn bộ bộ kiểm thử tự động 467 tests (Java Unit Tests, Boundary & Fuzzing Tests, Frontend JS Tests), cam kết 0 lỗi hồi quy.
* **W6.2:** Quét sạch 100% cảnh báo trên 143 file JSP và 64 Servlets, tối ưu hóa CSS/JS bundle.
* **W6.3:** Đóng gói sản phẩm chuẩn Maven thành tệp thực thi `target/Java_web_mvc-1.0-SNAPSHOT.war`.
* **W6.4:** Cấu hình VPS Ubuntu, Nginx Reverse Proxy, SSL HTTPS, MySQL/SQL Server và trỏ tên miền chính thức.
* **W6.5:** Hoàn tất bộ tài liệu báo cáo tốt nghiệp 6 chương theo đúng mẫu FPT Polytechnic và slide thuyết trình bảo vệ.

---

## 7. CHIẾN LƯỢC KIỂM THỬ TOÀN DIỆN & QA AUTOMATION

### 7.1. Ma trận Kiểm thử 4 Cấp độ
1. **Unit Testing (Kiểm thử đơn vị):** Kiểm tra tính đúng đắn của từng hàm tính toán giỏ hàng, thuật toán chiết khấu voucher, công thức tính hạn bảo hành laser, kiểm thực dữ liệu (CCCD, SĐT, Email).
2. **Integration Testing (Kiểm thử tích hợp):** Kiểm tra luồng tương tác giữa Servlet -> Service -> DAO -> Database; kiểm tra rollback dữ liệu khi gặp sự cố ngắt kết nối.
3. **Concurrency & Race Condition Testing:** Kiểm tra 100 luồng đồng thời tranh chấp mua cây vợt cuối cùng trong kho; xác minh tồn kho không bao giờ bị âm.
4. **Security & Boundary Fuzzing Testing:** Thử nghiệm tấn công SQL Injection, XSS Payload, CSRF giả mạo request, cố tình gửi chuỗi rỗng, số âm, số vượt giới hạn int/long.

### 7.2. Bộ Kịch bản Kiểm thử Tự động Hóa (Hiện có trong dự án)
* **467 Java Master Test Cases:** Bao phủ toàn diện từ DAO, Controller, Filter đến Service.
* **Tập kiểm thử ES6 Frontend (`src/test/js/`):**
  - `cart-manager.test.mjs`: 5 ca kiểm thử chuẩn thao tác mảng ES6 và `AppError`.
  - `system-js-suite.test.mjs`: 8 ca kiểm thử FormValidator, CCCD, MST, Voucher và Laser Warranty.
* **Lệnh chạy kiểm thử xác minh tức thì:**
  ```powershell
  # Chạy kiểm thử JavaScript toàn hệ thống
  node --test src/test/js/cart-manager.test.mjs
  node --test src/test/js/system-js-suite.test.mjs

  # Chạy script QA tự động hóa trước commit
  powershell -ExecutionPolicy Bypass -File "src/scripts/pre_commit_qa_check.ps1"
  ```

---

## 8. HƯỚNG DẪN TRIỂN KHAI CLOUD VPS PRODUCTION

Theo đúng tiêu chuẩn thực chiến tại Chương V của Báo cáo mẫu FPT Polytechnic:
1. **Hạ tầng máy chủ Cloud:**
   - Thuê VPS Linux Ubuntu 22.04 LTS (RAM 4GB+, 2 vCPU, SSD 50GB).
   - Đăng ký tên miền chính thức tại Hostinger và trỏ DNS (Bản ghi A và CNAME) về IP máy chủ.
2. **Cài đặt & Cấu hình Môi trường:**
   - Cài đặt OpenJDK 21 LTS: `sudo apt install openjdk-21-jdk -y`.
   - Cài đặt Apache Tomcat 10.1 và cấu hình Service tự khởi động: `sudo systemctl enable tomcat`.
   - Cài đặt Nginx làm Reverse Proxy điều hướng cổng 80/443 về cổng 8080 của Tomcat.
   - Cài đặt Chứng chỉ bảo mật SSL miễn phí với Certbot Let's Encrypt: `sudo certbot --nginx -d yourdomain.com`.
3. **Triển khai Mã nguồn:**
   - Biên dịch gói WAR trên máy trạm: `mvn clean package -DskipTests=true`.
   - Upload tệp `Java_web_mvc-1.0-SNAPSHOT.war` lên thư mục `/opt/tomcat/webapps/ROOT.war`.
   - Khởi động lại ứng dụng và kiểm tra nhật ký runtime: `tail -f /opt/tomcat/logs/catalina.out`.
4. **Giám sát & Sao lưu Định kỳ:**
   - Thiết lập Crontab tự động sao lưu CSDL SQL Server mỗi 0h hàng ngày.
   - Bật tường lửa UFW chỉ mở các cổng thiết yếu: `22 (SSH)`, `80 (HTTP)`, `443 (HTTPS)`.

---
*Tài liệu Master Blueprint này là quy chuẩn thiết kế duy nhất có hiệu lực toàn diện trên toàn bộ hệ thống.*
