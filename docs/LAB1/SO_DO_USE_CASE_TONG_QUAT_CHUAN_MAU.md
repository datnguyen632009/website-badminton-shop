# SƠ ĐỒ USE CASE TỔNG QUÁT HỆ THỐNG WEBSITE BÁN VỢT CẦU LÔNG BADMINTON SHOP
> **Đặc tả kiến trúc:** Mô hình 3 Actors & Trục Xác Thực Trung Tâm chuẩn **UML 2.5 Specification**  
> **Đồng bộ 100% mã nguồn:** 65 `@WebServlet` (22 Admin Servlets hoạt động + 38 Client/Auth/Public/Technician Servlets + 5 Admin Servlets đã tinh gọn chuyển hướng) & 2 vai trò chuẩn hóa (`Admin`, `Customer` + `Guest`).  
> **Script kết xuất:** [render_so_do_usecase_perfect.py](file:///d:/website%20badminton/docs/LAB1/render_so_do_usecase_perfect.py) (`3600 x 2600 px`, `300 DPI`, kiểm tra hình học 0 giao cắt).

---

## I. TỔNG QUAN 3 ACTORS & QUAN HỆ KẾ THỪA

1. **`Guest` (Khách vãng lai):** Người dùng chưa đăng nhập; được quyền truy cập trực tiếp `UC01`, `UC02`, `UC03`, `UC04`, `UC05`.
2. **`Customer` (Khách hàng thành viên):** Kế thừa `Guest` (`Customer --|> Guest`, mũi tên tam giác rỗng không nhãn); sở hữu toàn bộ quyền của `Guest` (bao gồm `UC02`) và thực hiện `UC06..UC11` (tất cả đều có quan hệ `<<include>> UC02`).
3. **`Admin` (Quản trị viên — kiêm Kỹ thuật viên `/technician`):** Kết nối trực tiếp `UC02` và toàn bộ 12 Use Case vận hành/quản trị `UC13..UC24`.

---

## II. DANH SÁCH 24 USE CASES CHUẨN HÓA (UC01 – UC24)

### A. Trục Xác Thực Trung Tâm
* **`UC02` : Đăng nhập, đăng xuất & xác thực hệ thống** (`/login`, `/auth/login`, `/auth/logout`, `/logout`) — Nối trực tiếp từ `Guest` và `Admin`.
* **`UC12` : Quên mật khẩu & cấp mật khẩu mới** (`/forgot-password`, `/reset-password`) — Quan hệ `UC12 ..> UC02 : <<extend>>`.

### B. Nhóm Chung & Khách Hàng (`Guest` / `Customer`)
* **`UC01` : Đăng ký tài khoản mới (>= 18 tuổi)** (`/register`) — `Guest` (`<<extend>> UC02`).
* **`UC03` : Tìm kiếm, lọc, xem và so sánh sản phẩm** (`/home`, `/products`, `/search`, `/product/detail`, `/compare`, `/switch-version`) — `Guest`.
* **`UC04` : Tra cứu bảo hành mã Laser trên vợt** (`/warranty/lookup`) — `Guest`.
* **`UC05` : Xem tin tức, chính sách, liên hệ & Trợ lý AI** (`/news`, `/info/*`, `/contact`, `/newsletter`, `/api/ai-copilot`) — `Guest`.
* **`UC06` : Quản lý giỏ hàng và đặt hàng trực tuyến** (`/cart`, `/cart/reorder`, `/checkout`) — `Customer` (`<<include>> UC02`).
* **`UC07` : Đặt lịch dịch vụ căng cước vợt (theo kg/lbs)** (`/stringing/booking`) — `Customer` (`<<include>> UC02`).
* **`UC08` : Gửi yêu cầu bảo hành và đánh giá sản phẩm** (`/warranty/claim`, `/review`) — `Customer` (`<<include>> UC02`, `<<extend>> UC09`).
* **`UC09` : Theo dõi đơn hàng, tra cứu & xuất hóa đơn Word** (`/order-history`, `/order-detail`, `/order/invoice`, `/invoice/lookup`, `/order/invoice/docx`) — `Customer` (`<<include>> UC02`).
* **`UC10` : Quản lý hồ sơ, đổi mật khẩu, công nợ VietQR & thông báo** (`/profile/*`, `/change-password`, `/customer/dashboard`, `/customer/debt`, `/payment-history`, `/notifications`) — `Customer` (`<<include>> UC02`).
* **`UC11` : Quản lý danh sách sản phẩm yêu thích** (`/wishlist`, `/wishlists`) — `Customer` (`<<include>> UC02`).

### C. Nhóm Vận Hành & Quản Trị (`Admin` — kiêm Kỹ thuật `/technician`)
* **`UC13` : Quản lý danh mục sản phẩm** (`/admin/categories`).
* **`UC14` : Quản lý sản phẩm và thông số kỹ thuật vợt** (`/admin/products`).
* **`UC15` : Quản lý tồn kho và cảnh báo sắp hết hàng** (`/admin/inventory`).
* **`UC16` : Quản lý đơn hàng và duyệt thanh toán VietQR** (`/admin/orders`, `/admin/payments` — `<<include>> UC17` khi duyệt thanh toán tự động phát hành hóa đơn).
* **`UC17` : Quản lý và phát hành hóa đơn điện tử (VAT)** (`/admin/invoices`, `/admin/orders/invoice/docx`).
* **`UC18` : Quản lý tài khoản và phân quyền người dùng** (`/admin/users`, vai trò `Admin` / `Customer`).
* **`UC19` : Tiếp nhận, thẩm định và xử lý bảo hành vợt** (`/admin/warranty`, `/technician`).
* **`UC20` : Tiếp nhận và cập nhật tiến độ căng cước vợt** (`/admin/stringing`, `/technician`).
* **`UC21` : Quản lý hồ sơ khách hàng và điểm thưởng thành viên** (`/admin/customer360`, `/admin/rewards`, `/admin/wishlists`).
* **`UC22` : Quản lý mã giảm giá, Flash Sale, Banner và Tin tức** (`/admin/discounts`, `/admin/banners`, `/admin/news`).
* **`UC23` : Kiểm duyệt đánh giá và xử lý liên hệ khách hàng** (`/admin/reviews`, `/admin/contacts`).
* **`UC24` : Thống kê doanh thu - lợi nhuận, xuất báo cáo & nhật ký hệ thống** (`/admin/dashboard`, `/admin/financial-pnl`, `/admin/export`, `/admin/logs`).

> **Lưu ý đồng bộ mã nguồn:** Các tuyến cũ như Trung tâm chỉ huy Cockpit (`/admin/command-center`), Nhập kho NCC (`/admin/goods-receipts`), Nhà cung cấp (`/admin/suppliers`), Ca thu ngân POS (`/admin/shifts`) và Cấu hình hệ thống (`/admin/system-config`) đã được tinh gọn/chuyển hướng về Dashboard hoặc Kho, không đưa vào danh sách Use Case hoạt động.

---

## III. TỆP ẢNH KẾT XUẤT CHÍNH THỨC

* **[so_do_usecase_render.png](file:///d:/website%20badminton/docs/LAB1/so_do_usecase_render.png)** (`3600 x 2600 px`, `300 DPI`, đồng bộ tại `docs/LAB1/so_do_usecase_render.png`).
