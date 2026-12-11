# BẢN PHÂN TÍCH TOÀN DIỆN BÁO CÁO ĐỒ ÁN TỐT NGHIỆP MẪU: WELLFITNESS
> **Nguồn tài liệu:** `Bao cao DATN - T2 - WellFitness - hah7.pdf` (107 trang, 9.18 MB)  
> **Đơn vị đào tạo:** FPT Polytechnic Đà Nẵng – Bộ môn Công nghệ Thông tin (Chuyên ngành Lập trình Web)  
> **Mã biểu mẫu chuẩn:** `07.01.16- BM/FPL/HDCV/FE` (Thời điểm nghiệm thu: 12/2024)  
> **GVHD:** Thầy Hoàng Hà | **Nhóm SV:** Nguyễn Thanh Mỹ, Lê Hữu Nghĩa, Nguyễn Lê Hữu Tài, Lê Văn Trung, Trần Đình Hiếu.

---

## I. TỔNG QUAN CẤU TRÚC ĐỒ ÁN CHUẨN FPT POLYTECHNIC (6 CHƯƠNG)

Toàn bộ báo cáo được thiết kế theo đúng quy chuẩn khung đồ án tốt nghiệp chính thức của Khối đào tạo FPT:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ KHUNG CẤU TRÚC 6 CHƯƠNG CHUẨN ĐỒ ÁN TỐT NGHIỆP FPT POLYTECHNIC:                                        │
│                                                                                                        │
│ 1. PHẦN MỞ ĐẦU (Trang 8 - 11):                                                                         │
│    - Hiện trạng thực tế, Khó khăn doanh nghiệp, Mục đích sản phẩm & Mục tiêu hệ thống.                 │
│    - Phân chia đối tượng sử dụng (Actors): Quản lý, Nhân viên, Khách hàng.                             │
│    - Công nghệ sử dụng & Bảng Lập kế hoạch dự án (Gantt chart theo phân công từng thành viên).         │
│                                                                                                        │
│ 2. CHƯƠNG I: CƠ SỞ LÝ THUYẾT (Trang 12 - 17):                                                         │
│    - Mô hình Client - Server (Điểm mạnh & Điểm yếu).                                                   │
│    - Ngôn ngữ JavaScript & Framework Next.js (SSR / SSG).                                              │
│    - Mô hình kiến trúc MVC (Model - View - Controller, luồng tương tác 3 tầng).                        │
│    - Hệ quản trị CSDL MySQL (RDBMS, chỉ mục, bảo mật).                                                 │
│    - Cơ chế xác thực an ninh JWT (JSON Web Token: Header, Payload, Signature).                         │
│                                                                                                        │
│ 3. CHƯƠNG II: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG (Trang 18 - 63) [PHẦN TRỌNG TÂM NHẤT]:                   │
│    - Phân tích nghiệp vụ 3 Roles (Nhân viên, Quản lý, Khách hàng).                                     │
│    - Thiết kế sơ đồ Use Case (Tổng quát, Quản lý, Mua hàng, Tập luyện, Đăng ký, Đăng nhập).           │
│    - Sơ đồ điều hướng màn hình (Sitemap).                                                              │
│    - Thiết kế cơ sở dữ liệu ERD & Đặc tả 28 Bảng thực thể chi tiết (Thuộc tính, PK, FK, Nullable).    │
│    - Sơ đồ hoạt động (Activity Diagrams) cho 3 luồng: Mua hàng, Mở khóa bài tập, Đăng nhập.            │
│    - Thiết kế Wireframe giao diện + Bảng đặc tả component chi tiết cho 10 màn hình chính.              │
│                                                                                                        │
│ 4. CHƯƠNG III: TRIỂN KHAI MÃ NGUỒN (Trang 64 - 79):                                                    │
│    - Cây cấu trúc mã nguồn Front-End (Next.js App Router) & Back-End (Node.js/Express MVC).           │
│    - Mã nguồn kết nối Connection Pool MySQL (`mysql2/promise`).                                        │
│    - Triển khai thuật toán xử lý nghiệp vụ: Đăng ký băm Bcrypt, Đăng nhập JWT Cookie, CRUD lồng nhau, │
│      Xóa mềm (Soft Delete bằng cờ `delete_flag`), Tích hợp cổng thanh toán ZaloPay (HMAC-SHA256).      │
│                                                                                                        │
│ 5. CHƯƠNG IV: KIỂM THỬ HỆ THỐNG (Trang 80 - 83):                                                       │
│    - Bảng kịch bản Test Cases chi tiết (STT, Tình huống, Dữ liệu nhập, Kỳ vọng, Kết quả Pass/Fail).    │
│    - Kiểm thử Đăng ký (6 ca), Đăng nhập (4 ca), Tìm kiếm/Lọc (10 ca), Mở khóa bài tập (7 ca).         │
│                                                                                                        │
│ 6. CHƯƠNG V: TRIỂN KHAI THỰC TẾ TRÊN CLOUD (Trang 84 - 105):                                          │
│    - Mua & Cấu hình DNS Tên miền thực tế trên Hostinger.                                               │
│    - Thuê máy chủ ảo Cloud VPS Linux Ubuntu (VPSTTT, IP thực tế).                                      │
│    - Cấu hình Remote-SSH qua Visual Studio Code, thiết lập tường lửa UFW.                              │
│    - Cài đặt môi trường Production: Node.js, NPM, Git, PM2, MySQL Server, mở port `0.0.0.0`.          │
│    - Đưa source code lên Git, cấu hình PM2 tự khởi động cùng OS (`pm2 startup`), trỏ Web Domain chạy thật│
│                                                                                                        │
│ 7. CHƯƠNG VI: HẠN CHẾ & HƯỚNG PHÁT TRIỂN (Trang 106 - 107):                                           │
│    - Đánh giá hạn chế (Tối ưu hình ảnh, SEO, độ mượt giao diện).                                       │
│    - Đề xuất mở rộng (Đa ngôn ngữ, bài viết cộng đồng). Phụ lục tài liệu tham khảo chính thống.        │
└────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## II. ĐIỂM SÁNG VÀ BÀI HỌC ÁP DỤNG TRỰC TIẾP CHO DỰ ÁN BADMINTON SHOP

Qua việc nghiên cứu chi tiết 107 trang của báo cáo mẫu WellFitness, dưới đây là các chuẩn mực vàng mà dự án Badminton Shop của chúng ta cần kế thừa và áp dụng để đạt điểm tuyệt đối:

### 1. Chuẩn hóa phân cấp Use Case Diagram
* **Báo cáo mẫu tách rõ 2 tầng Use Case:**
  - Tầng 1: **Sơ đồ Use Case tổng quát** (Hình 5 trang 19) chỉ gồm các cụm nghiệp vụ lớn (Mua hàng, Hồ sơ, Tư vấn, Quản lý đơn, Quản lý bài tập...).
  - Tầng 2: **Các Sơ đồ Use Case phân rã con** (Hình 6 đến Hình 11) cho từng chức năng chi tiết (`Mua hàng`, `Đăng nhập`, `Đăng ký`).
* **Ứng dụng cho Badminton Shop:** Sơ đồ 20 Use Cases trên Draw.io mà bạn vừa vẽ chính là sơ đồ tổng quát cấp cao (chuẩn như Hình 5 trang 19 của mẫu), hoàn toàn khớp với phương pháp phân tích này!

### 2. Chuẩn đặc tả Thực thể Cơ sở dữ liệu (Database Data Dictionary)
* Báo cáo mẫu dành từ trang 28 đến trang 40 để lập bảng chi tiết cho từng bảng cơ sở dữ liệu gồm 5 cột: `Thuộc tính`, `Kiểu dữ liệu`, `Bắt buộc (NOT NULL)`, `Ràng buộc (PK/FK)`, `Mô tả`.
* Quy chuẩn thiết kế: Dùng cơ chế **Xóa mềm (Soft Delete)** thông qua cờ `delete_flag` (True là đã xóa, False là hoạt động) để bảo vệ toàn vẹn dữ liệu kế toán và lịch sử giao dịch.

### 3. Chuẩn đặc tả Giao diện Wireframe (UI Specification)
* Mỗi màn hình đều có 2 phần đi kèm:
  - Hình ảnh Wireframe mô phỏng layout các khối component (Logo, Search, Banner, Card sản phẩm).
  - Bảng đặc tả Component gồm: `Mục`, `Loại component (Link, Button, Text input, Image)`, `Mô tả hành vi khi tương tác`.

### 4. Chuẩn Kịch bản Kiểm thử (Test Cases Execution)
* Bảng kiểm thử được viết rõ ràng theo định dạng 5 cột: `STT | Tình huống kiểm thử | Dữ liệu nhập | Kết quả mong đợi | Pass/Fail`.
* Luôn bao phủ cả **Ca kiểm thử thành công (Happy Case)** và các **Ca kiểm thử biên/lỗi (Negative Cases: email sai định dạng, mật khẩu ngắn, ID không tồn tại)**.

### 5. Minh chứng Triển khai Cloud Production (Deployment Proofs)
* Sinh viên FPT Polytechnic bắt buộc phải chụp màn hình thực tế từng bước: Mua domain, thuê VPS, gõ lệnh SSH trên terminal VS Code, cấu hình PM2 và kết quả truy cập web qua domain thật trên trình duyệt.

