# BÁO CÁO THỰC HÀNH LAB 2 - DỰ ÁN JAVA 1 (JAV102)
## ĐỀ TÀI: WEBSITE BÁN VỢT CẦU LÔNG VÀ DỊCH VỤ KỸ THUẬT (BADMINTON SHOP)

| Thuộc tính | Chi tiết cấu hình |
| :--- | :--- |
| **Môn học & Mã môn:** | Dự án Java 1 - JAV102 (Học kỳ Fall 2026) |
| **Kiến trúc triển khai:** | Mô hình 3 tầng (3-Tier) - Web Server Tomcat 10.1+ - SQL Server 2022 Database |
| **Cơ sở dữ liệu:** | Microsoft SQL Server 2022 (BadmintonShopDB - 33 bảng vật lý chuẩn 3NF, 22 Indexes, 2 Triggers, 2 Views, 2 Stored Procedures) |
| **Công nghệ & Framework:** | Java 21, Jakarta Servlet 6.0 / JSP 3.1 / JSTL 3.0.1, HikariCP 5.1.0, mssql-jdbc 13.4.0, PBKDF2WithHmacSHA256, JSON UTF-8 thuần, VietQR API |

### DANH SÁCH THÀNH VIÊN NHÓM THỰC HIỆN:

| STT | Chức vụ | MSSV | Họ Và Tên |
| :---: | :---: | :---: | :--- |
| 1 | **Nhóm Trưởng** | TD 01666 | Nguyễn Tiến Đạt |
| 2 | Thành Viên | TD 01725 | Nguyễn Tấn Hưng |
| 3 | Thành Viên | TD 01722 | Nguyễn Văn Phong |

---

## BÀI 1 (2 ĐIỂM): XÁC ĐỊNH ENTITY & RELATIONSHIP

Dựa trên đề xuất phân tích nghiệp vụ thực tế của hệ thống Website Bán Vợt Cầu Lông Badminton Shop và mã nguồn cơ sở dữ liệu Microsoft SQL Server (database.sql), nhóm tiến hành xác định danh mục các thực thể cốt lõi, thuộc tính chuẩn hóa và các mối quan hệ nghiệp vụ hai chiều:

### 1.1. Danh sách các Thực thể (Entities) chính và Thuộc tính chi tiết (5 - 7 thuộc tính/entity)

• **1. NGUOI_DUNG / USERS (Tài khoản người dùng hệ thống):**
  - `MaNguoiDung` (*int identity*): PK - Mã định danh duy nhất của người dùng.
  - `Email` (*varchar(100) unique*): Email đăng nhập, ràng buộc UNIQUE, định dạng Regex chuẩn.
  - `MatKhau` (*varchar(255)*): Mật khẩu băm một chiều an toàn bằng thuật toán PBKDF2WithHmacSHA256 (210.000 vòng lặp, salt 16 byte).
  - `HoTen` (*nvarchar(100)*): Họ và tên đầy đủ của khách hàng hoặc quản trị viên.
  - `SoDienThoai` (*varchar(15)*): Số điện thoại liên hệ nhận hàng/bàn giao vợt.
  - `VaiTro` (*nvarchar(50)*): Phân quyền RBAC theo `CHECK (VaiTro IN ('Admin', 'Customer'))` (Admin kiêm vận hành phân hệ Kỹ thuật `/technician` qua `isTechnicianOrAdmin()`).
  - `TrangThai` (*nvarchar(20)*): Trạng thái tài khoản: 'Active' (Hoạt động), 'Locked' (Khóa).
  - `DiemThuong` (*int*): Điểm tích lũy khi mua sắm để quy đổi quà/giảm giá.

• **2. DANH_MUC / CATEGORIES (Danh mục phân loại dụng cụ cầu lông):**
  - `MaDanhMuc` (*int identity*): PK - Mã định danh danh mục hàng hóa.
  - `TenDanhMuc` (*nvarchar(100)*): 5 danh mục chính hãng: Vợt Cầu Lông Yonex, Victor, Li-Ning, Mizuno, Apacs.
  - `MoTa` (*nvarchar(500)*): Mô tả chi tiết phân loại và chính sách bảo hành theo nhóm.

• **3. SAN_PHAM / PRODUCTS (Kho 100 mẫu vợt cầu lông thực chiến):**
  - `MaSanPham` (*int identity*): PK - Mã định danh sản phẩm vợt/phụ kiện.
  - `TenSanPham` (*nvarchar(200)*): Tên thương mại: Yonex Astrox 100ZZ, Victor Thruster K, Li-Ning Axforce, Apacs...
  - `Gia` (*decimal(18,2)*): Giá bán niêm yết chính hãng (VND).
  - `SoLuongTon` (*int*): Số lượng vợt tồn kho thực tế sẵn sàng xuất bán.
  - `ThuongHieu` (*nvarchar(100)*): Thương hiệu sản xuất: Yonex, Victor, Li-Ning, Mizuno, Apacs.
  - `TrongLuong` (*nvarchar(50)*): Thông số trọng lượng thực chiến: 3U (88g), 4U (83g), 5U (78g).
  - `DoCung` (*nvarchar(50)*): Độ cứng đũa vợt: Dẻo, Trung bình, Cứng.
  - `LoaiVot` (*nvarchar(50)*): Lối chơi phù hợp: Công thủ toàn diện, Tấn công uy lực, Phản tạt.
  - `DacTinhThucChien` (*nvarchar(max)*): Phân tích điểm cân bằng mm và độ ổn định khung vợt.
  - `MaDanhMuc` (*int*): FK - Tham chiếu đến bảng DANH_MUC(MaDanhMuc).

• **4. DON_HANG / ORDERS (Đơn đặt hàng mua sắm):**
  - `MaDonHang` (*int identity*): PK - Mã định danh duy nhất của đơn hàng.
  - `TongTien` (*decimal(18,2)*): Tổng giá trị thanh toán của đơn sau khi trừ khuyến mãi.
  - `TrangThaiDonHang` (*nvarchar(50)*): Trạng thái: 'Chờ xác nhận', 'Đang xử lý', 'Đang giao', 'Hoàn tất'.
  - `DiaChiGiaoHang` (*nvarchar(255)*): Địa chỉ chi tiết nhận hàng của khách.
  - `SoDienThoaiNhan` (*varchar(15)*): Số điện thoại người nhận hàng.
  - `PhuongThucThanhToan` (*nvarchar(50)*): Hình thức: 'COD', 'Chuyển khoản QR'.
  - `TrangThaiThanhToan` (*nvarchar(50)*): Tình trạng tiền: 'Chưa thanh toán', 'Đã thanh toán'.
  - `NgayDat` (*datetime*): Thời điểm đặt hàng thành công.
  - `MaNguoiDung` (*int*): FK - Tham chiếu người mua NGUOI_DUNG(MaNguoiDung).
  - `MaGiamGia` (*int*): FK - Tham chiếu voucher MA_GIAM_GIA(MaGiamGia), cho phép NULL.

• **5. CHI_TIET_DON_HANG / ORDER_DETAILS (Chi tiết các mặt hàng trong đơn):**
  - `MaChiTietDonHang` (*int identity*): PK - Mã dòng chi tiết đơn hàng.
  - `SoLuong` (*int*): Số lượng vợt đặt mua (ràng buộc CHECK SoLuong > 0).
  - `GiaBan` (*decimal(18,2)*): Giá bán tại thời điểm mua (Snapshot Price - tránh sai lệch sau này).
  - `MaDonHang` (*int*): FK - Tham chiếu bảng DON_HANG(MaDonHang) ON DELETE CASCADE.
  - `MaSanPham` (*int*): FK - Tham chiếu bảng SAN_PHAM(MaSanPham).

• **6. THANH_TOAN / PAYMENTS (Giao dịch tài chính thanh toán):**
  - `MaThanhToan` (*int identity*): PK - Mã định danh giao dịch thanh toán.
  - `MaGiaoDich` (*varchar(100)*): Mã tra cứu giao dịch ngân hàng / VietQR Transfer ID.
  - `PhuongThucThanhToan` (*nvarchar(50)*): Kênh thanh toán thực tế (VietQR, COD, Chuyển khoản, Ví).
  - `TrangThai` (*nvarchar(50)*): Trạng thái giao dịch: 'Chưa thanh toán', 'Đã thanh toán', 'Thất bại'.
  - `ThoiGianThanhToan` (*datetime*): Thời điểm giao dịch thành công.
  - `MaDonHang` (*int*): FK, UNIQUE - Tham chiếu 1-1 với đơn hàng DON_HANG(MaDonHang).

• **7. HOA_DON / INVOICES (Hóa đơn điện tử chuẩn FRS):**
  - `MaHoaDon` (*int identity*): PK - Mã định danh hóa đơn GTGT.
  - `SoHoaDon` (*varchar(50) unique*): Số hóa đơn chính thức (UNIQUE, tăng tuần tự).
  - `MauSo` (*varchar(20)*): Ký hiệu mẫu số hóa đơn điện tử: '01GTKT0/001'.
  - `KyHieu` (*varchar(20)*): Ký hiệu phát hành hóa đơn: 'SM/26E'.
  - `MaTraCuu` (*varchar(50) unique*): Mã bảo mật tra cứu hóa đơn trực tuyến trên cổng FRS.
  - `TenKhachHang` (*nvarchar(100)*): Họ tên khách hàng ghi trên hóa đơn.
  - `SoDienThoaiKhachHang` (*varchar(20)*): Số điện thoại người mua trên hóa đơn.
  - `MaDonHang` (*int*): FK, UNIQUE - Ràng buộc 1-1 với DON_HANG(MaDonHang).

• **8. BAO_HANH_SAN_PHAM / WARRANTIES (Bảo hành điện tử theo mã khắc Laser FRS):**
  - `MaBaoHanh` (*int identity*): PK - Mã hồ sơ bảo hành điện tử.
  - `SerialVot` (*varchar(100) unique*): Mã khắc Laser trên nón vợt (Cone Code FRS) - UNIQUE chống giả.
  - `TenSanPham` (*nvarchar(200)*): Tên cây vợt được kích hoạt bảo hành.
  - `NgayKichHoat` (*datetime*): Thời điểm kích hoạt bảo hành điện tử chính hãng.
  - `ThoiHanThang` (*int*): Thời gian bảo hành theo tháng (12 tháng tiêu chuẩn).
  - `TrangThai` (*nvarchar(50)*): Trạng thái: 'HIEU_LUC', 'HET_HAN', 'TU_CHOI_BAO_HANH'.
  - `MaSanPham` (*int*): FK - Tham chiếu mẫu vợt SAN_PHAM(MaSanPham).
  - `MaDonHang` (*int*): FK - Tham chiếu đơn hàng DON_HANG(MaDonHang).

• **9. DICH_VU_DAN_CUOC / STRINGING_SERVICES (Dịch vụ kỹ thuật căng cước vợt theo lbs):**
  - `MaPhieuDan` (*int identity*): PK - Mã phiếu tiếp nhận căng cước.
  - `TenKhachHang` (*nvarchar(150)*): Họ tên khách hàng yêu cầu đan vợt.
  - `SoDienThoai` (*varchar(20)*): Số điện thoại khách hàng nhận tin thông báo.
  - `TenVot` (*nvarchar(200)*): Tên cây vợt mang tới đan.
  - `LoaiCuoc` (*nvarchar(100)*): Loại cước lựa chọn: Yonex BG65, BG65Ti, BG80, BG66 Ultimax.
  - `SoKyCangKg` (*decimal(4,1)*): Lực căng quy đổi theo kilogam (VD: 10.5 kg).
  - `SoKyCangLbs` (*decimal(4,1)*): Lực căng chuẩn lbs quốc tế (20.0 - 30.0 lbs, ví dụ: 24.5 lbs).
  - `KieuDan` (*nvarchar(50)*): Kỹ thuật đan: '4 Nút Yonex chuẩn giải', '2 Nút truyền thống'.
  - `TongChiPhi` (*decimal(18,2)*): Tiền công đan + tiền cước.
  - `TrangThai` (*nvarchar(50)*): Trạng thái: 'TIEP_NHAN', 'DANG_DAN', 'HOAN_THANH', 'DA_TRA_KHACH'.
  - `MaKhachHang` (*int*): FK - Tham chiếu khách hàng NGUOI_DUNG(MaNguoiDung).

• **10. MA_GIAM_GIA / VOUCHERS (Voucher khuyến mãi):**
  - `MaGiamGia` (*int identity*): PK - Mã voucher trong hệ thống.
  - `MaCode` (*varchar(50) unique*): Mã coupon nhập lúc thanh toán: 'YONEX2026', 'TRIANVIP'.
  - `GiaTriGiam` (*decimal(18,2)*): Giá trị tiền mặt giảm hoặc % giảm giá.
  - `LoaiGiamGia` (*int*): 0: Giảm trừ tiền mặt trực tiếp (VND), 1: Giảm theo phần trăm (%).
  - `DonToiThieu` (*decimal(18,2)*): Giá trị đơn hàng tối thiểu để được áp dụng voucher.
  - `SoLuongDung` (*int*): Số lượt đã áp dụng thành công.
  - `NgayHetHan` (*datetime*): Thời hạn kết thúc hiệu lực của chương trình khuyến mãi.

• **11. NHA_CUNG_CAP / SUPPLIERS (Nhà phân phối cung ứng):**
  - `MaNCC` (*int identity*): PK - Mã nhà phân phối ủy quyền.
  - `MaNhaCungCap` (*nvarchar(50) unique*): Mã ký hiệu nhà cung ứng (VD: 'NCC-YONEX-VN').
  - `TenNCC` (*nvarchar(255)*): Tên nhà phân phối chính thức: Sunrise Sports, Lining VN...
  - `SoDienThoai` (*varchar(20)*): Đường dây nóng đại diện kinh doanh.
  - `Email` (*varchar(100)*): Email đặt hàng nhập khẩu chính ngạch.
  - `DiaChi` (*nvarchar(500)*): Địa chỉ trụ sở văn phòng nhà phân phối.

• **12. PHIEU_NHAP_KHO / IMPORT_RECEIPTS (Quản lý nhập hàng và giá vốn):**
  - `MaPhieuNhap` (*int identity*): PK - Mã phiếu nhập kho.
  - `NgayNhap` (*datetime*): Thời điểm nhập kho hàng hóa.
  - `TongTienNhap` (*decimal(18,2)*): Tổng chi phí vốn nhập kho lô vợt.
  - `TrangThaiThanhToan` (*varchar(50)*): Tình trạng thanh toán: 'DA_THANH_TOAN', 'CHUA_THANH_TOAN'.
  - `MaNCC` (*int*): FK - Tham chiếu đối tác cung cấp NHA_CUNG_CAP(MaNCC).

### 1.2. Xác định Mối quan hệ giữa các Thực thể (Relationships: 1-1, 1-N, N-N)

• **NGUOI_DUNG - DON_HANG [ Quan hệ 1 - N ]:** Một người dùng có thể thực hiện đặt nhiều đơn hàng trong lịch sử mua sắm; mỗi đơn hàng thuộc về đúng 1 người mua.

• **DON_HANG - CHI_TIET_DON_HANG [ Quan hệ 1 - N ]:** Một đơn hàng bao gồm nhiều dòng chi tiết sản phẩm; mỗi dòng chi tiết gắn chặt với đúng 1 đơn hàng xác định.

• **SAN_PHAM - CHI_TIET_DON_HANG [ Quan hệ 1 - N ]:** Một sản phẩm vợt có thể xuất hiện trong nhiều dòng chi tiết của nhiều đơn hàng khác nhau.

• **DON_HANG - SAN_PHAM [ Quan hệ N - N (Nhiều - Nhiều) ]:** Được phân rã thông qua thực thể kết hợp trung gian CHI_TIET_DON_HANG để đảm bảo chuẩn hóa 3NF.

• **DANH_MUC - SAN_PHAM [ Quan hệ 1 - N ]:** Một danh mục (Vợt cầu lông, Cước, Túi vợt) chứa nhiều sản phẩm; mỗi sản phẩm thuộc về duy nhất 1 danh mục chính.

• **DON_HANG - THANH_TOAN [ Quan hệ 1 - 1 ]:** Mỗi đơn hàng có đúng 1 bản ghi xác nhận giao dịch thanh toán tài chính (COD hoặc Chuyển khoản QR).

• **DON_HANG - HOA_DON [ Quan hệ 1 - 1 ]:** Mỗi đơn hàng hoàn thành được xuất duy nhất 1 hóa đơn điện tử hợp lệ mang mã tra cứu FRS.

• **MA_GIAM_GIA - DON_HANG [ Quan hệ 1 - N ]:** Một voucher có thể áp dụng cho nhiều đơn hàng; mỗi đơn hàng chỉ được sử dụng tối đa 1 mã giảm giá.

• **SAN_PHAM - BAO_HANH_SAN_PHAM [ Quan hệ 1 - N ]:** Một mẫu vợt có nhiều cây vợt xuất xưởng, mỗi cây vợt mang 1 mã khắc Laser nón vợt (SerialVot) và phiếu bảo hành riêng.

• **SAN_PHAM - DANH_GIA [ Quan hệ 1 - N ]:** Một cây vợt có thể nhận được nhiều bài đánh giá và chấm sao từ cộng đồng người chơi cầu lông.

• **NGUOI_DUNG - DICH_VU_DAN_CUOC [ Quan hệ 1 - N ]:** Một khách hàng có thể gửi căng cước cho nhiều cây vợt khác nhau theo nhiều đợt hẹn.

• **NGUOI_DUNG - GIO_HANG [ Quan hệ 1 - 1 ]:** Mỗi người dùng sở hữu duy nhất 1 giỏ hàng cá nhân lưu trữ các món hàng dự kiến mua.

• **GIO_HANG - CHI_TIET_GIO_HANG [ Quan hệ 1 - N ]:** Một giỏ hàng chứa nhiều món hàng dự kiến mua.

• **NHA_CUNG_CAP - PHIEU_NHAP_KHO [ Quan hệ 1 - N ]:** Một đối tác phân phối cung cấp nhiều lô hàng theo các đợt nhập kho khác nhau.

• **PHIEU_NHAP_KHO - CHI_TIET_PHIEU_NHAP [ Quan hệ 1 - N ]:** Một phiếu nhập kho chứa nhiều dòng sản phẩm nhập; mỗi dòng chi tiết thuộc đúng 1 phiếu nhập.

### 1.3. Biện luận Thiết kế Quan hệ CSDL (Rationale & Justification)
Việc thiết lập các mối quan hệ trên được chứng minh dựa trên các nguyên tắc khoa học dữ liệu và yêu cầu nghiệp vụ thực tế:
1. **Triệt tiêu quan hệ Nhiều - Nhiều (N - N):** Các mối quan hệ N-N kinh điển giữa Đơn hàng - Sản phẩm và Phiếu nhập kho - Sản phẩm đều được hóa giải bằng hai thực thể kết hợp trung gian là `CHI_TIET_DON_HANG` và `CHI_TIET_PHIEU_NHAP`. Thiết kế này tuân thủ chuẩn hóa dạng 3 (3NF), ngăn chặn triệt để hiện tượng dư thừa dữ liệu lặp lại.
2. **Bảo toàn lịch sử tài chính bằng kỹ thuật Snapshot Giá:** Giá bán tại thời điểm mua (`GiaBan`) được lưu độc lập tại `CHI_TIET_DON_HANG`, không dùng phép tham chiếu động `SAN_PHAM.Gia`. Nhờ đó, khi cửa hàng điều chỉnh giá niêm yết trong tương lai, toàn bộ báo cáo doanh thu và lịch sử đơn hàng cũ vẫn chính xác 100%.
3. **Tách biệt Hóa đơn và Thanh toán độc lập:** Đơn hàng (`DON_HANG`) đóng vai trò trung tâm nghiệp vụ. Thực thể `THANH_TOAN` quản lý trạng thái luồng tiền ngân hàng/VietQR, trong khi `HOA_DON` phục vụ nghĩa vụ thuế GTGT và xuất hóa đơn Word (DOCX). Tách biệt hai thực thể này giúp hệ thống dễ dàng mở rộng thêm các cổng thanh toán mới mà không làm xáo trộn cấu trúc hóa đơn điện tử.

---

## BÀI 2 (2 ĐIỂM): VẼ SƠ ĐỒ ERD LEVEL 1 & LEVEL 2

Nhóm tiến hành thiết kế và kết xuất trực quan toàn bộ cấu trúc cơ sở dữ liệu hệ thống Website Bán Vợt Cầu Lông Badminton Shop theo chuẩn phong cách Microsoft SQL Server Designer (viền đen sắc nét trên nền trắng kèm lưới mờ chuẩn giáo trình):

### 2.1. Sơ đồ ERD Level 1: Mức Khái niệm (Conceptual Entity Relationship Diagram)

Sơ đồ ERD Level 1 bao phủ đầy đủ toàn bộ 33 thực thể của hệ thống BadmintonShopDB (đồng bộ 100% với `Database/database.sql`) theo bố cục 6 cột cân đối, tối ưu hóa các đường liên kết trực giao vuông góc, tuyệt đối không cắt qua thân bất kỳ khối thực thể nào:

![erd_level_1_conceptual.png](file:///d:/website%20badminton/docs/LAB2/erd_level_1_conceptual.png)
<p align="center"><b>Hình 2.1: erd_level_1_conceptual.png - Sơ đồ Thực thể Quan hệ Mức Khái niệm - ERD Level 1 (Đầy đủ 33 thực thể - Quan hệ 1-1, 1-N, N-N)</b></p>

### 2.2. Sơ đồ ERD Level 2: Mức Vật lý (Physical Relational Database Schema)

Sơ đồ ERD Level 2 được chuyển đổi 100% sang danh xưng tiếng Việt chuẩn mực, khớp tuyệt đối với toàn bộ 33 bảng trong mã nguồn CSDL Microsoft SQL Server thực tế (database.sql):
* **Tên bảng in hoa chuẩn CSDL:** Đủ 33 bảng vật lý (16 bảng thương mại điện tử/dịch vụ ở Phần 1 và 17 bảng kho vận NCC/CMS/bảo mật/Admin Cockpit ở Phần 2).
* **Thuộc tính và kiểu dữ liệu tiếng Việt chính xác:** Đầy đủ 100% cột PK, FK, kiểu dữ liệu, ràng buộc UNIQUE/IDENTITY theo đúng `database.sql`.
* **Bản số chuẩn hóa 1-1, 1-N, N-N (Crow's Foot Notation & Badge trực quan):**
  - **Quan hệ 1 - 1 (Một - Một):** Vạch kép (`||`) kèm nhãn đỏ `[ 1 ]` ở cả hai đầu liên kết (`NGUOI_DUNG` ↔ `NGUOI_DUNG_PROFILE`, `NGUOI_DUNG` ↔ `GIO_HANG`, `DON_HANG` ↔ `THANH_TOAN`, `DON_HANG` ↔ `HOA_DON`).
  - **Quan hệ 1 - N (Một - Nhiều):** Vạch kép (`||`) kèm nhãn đỏ `[ 1 ]` ở đầu PK và chân quạ (`>|`) kèm nhãn xanh `[ N ]` ở đầu FK.
  - **Quan hệ N - N (Nhiều - Nhiều):** Phân rã chuẩn 3NF thành 2 quan hệ 1-N thông qua 6 bảng trung gian (`CHI_TIET_DON_HANG`, `CHI_TIET_GIO_HANG`, `HOA_DON_CHI_TIET`, `CHI_TIET_PHIEU_NHAP`, `SAN_PHAM_YEU_THICH`, `DANH_GIA`).
  - **Quy ước nét vẽ trực quan:** Nét liền thể hiện FK vật lý, nét đứt thể hiện liên kết logic theo ID nghiệp vụ.
* **Tách 2 ảnh liên kết dọc trực tiếp:** Lược đồ tổng thể 33 bảng được cắt ngang qua 4 trục khóa ngoại nối thẳng từ cạnh dưới Phần 1 xuống cạnh trên Phần 2, giữ chữ lớn, sắc nét trên khổ trang A4:

![erd_level_2_physical_part1.png](file:///d:/website%20badminton/docs/LAB2/erd_level_2_physical_part1.png)
![erd_level_2_physical_part2.png](file:///d:/website%20badminton/docs/LAB2/erd_level_2_physical_part2.png)
<p align="center"><b>Hình 2.2: Sơ đồ Cơ sở Dữ liệu Quan hệ Mức Vật lý - ERD Level 2 (BadmintonShopDB - 33 bảng chuẩn 3NF)</b></p>

### 2.3. Mô tả Chi tiết Cấu trúc các Bảng CSDL (Từ điển Dữ liệu - Data Dictionary)

Dưới đây là đặc tả chi tiết đầy đủ toàn bộ 33 bảng thực thể của cơ sở dữ liệu BadmintonShopDB từ mục 2.3.1 đến mục 2.3.33 (đồng bộ 100% với `Báo Cáo JAVA1.docx` và `Database/database.sql`):

#### 2.3.1. Thực thể `NGUOI_DUNG`
• NGUOI_DUNG: Lưu trữ thông tin tài khoản Khách hàng và Quản trị viên (CHECK VaiTro IN ('Admin', 'Customer'); Admin kiêm vận hành phân hệ Kỹ thuật viên /technician qua isTechnicianOrAdmin(), hỗ trợ băm PBKDF2WithHmacSHA256, điểm VIP, xác thực >= 18 tuổi).

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaNguoiDung** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh duy nhất của người dùng |
| **HoTen** | `NVARCHAR(100)` | NOT NULL | — | Họ và tên đầy đủ người dùng |
| **Email** | `VARCHAR(100)` | NOT NULL | UNIQUE | Địa chỉ email đăng nhập duy nhất |
| **MatKhau** | `VARCHAR(255)` | NOT NULL | — | Chuỗi mật khẩu đã băm cùng Salt |
| **Salt** | `VARCHAR(255)` | NOT NULL | — | Muối ngẫu nhiên tăng cường bảo mật mật khẩu |
| **SoDienThoai** | `VARCHAR(15)` | NULL | — | Số điện thoại liên hệ |
| **DiaChi** | `NVARCHAR(255)` | NULL | — | Địa chỉ giao hàng / liên hệ mặc định |
| **CCCD** | `VARCHAR(20)` | NULL | — | Số Căn cước công dân |
| **MaSoThue** | `VARCHAR(30)` | NULL | — | Mã số thuế cá nhân / xuất hóa đơn VAT |
| **VaiTro** | `NVARCHAR(50)` | NULL | CHECK IN ('Admin','Customer'), DEFAULT 'Customer' | Vai trò phân quyền trong hệ thống |
| **TrangThai** | `NVARCHAR(20)` | NULL | DEFAULT 'Active' | Trạng thái tài khoản ('Active' hoặc 'Locked') |
| **DiemThuong** | `INT` | NULL | DEFAULT 0 | Số điểm tích lũy thành viên VIP |
| **NgayTao** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm đăng ký tài khoản |
| **NgaySinh** | `DATE` | NULL | — | Ngày sinh (kiểm tra điều kiện đủ 18 tuổi) |
| **Username** | `VARCHAR(50)` | NULL | — | Tên định danh URL trang cá nhân |
| **HinhAnh** | `NVARCHAR(500)` | NULL | — | Đường dẫn ảnh đại diện tài khoản |

*Bảng 1: Thực thể NGUOI_DUNG*

#### 2.3.2. Thực thể `DANH_MUC`
• DANH_MUC: Lưu trữ các danh mục / thương hiệu vợt cầu lông đối tác chính hãng (Yonex, Victor, Li-Ning, Mizuno, Apacs).

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaDanhMuc** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh danh mục sản phẩm |
| **TenDanhMuc** | `NVARCHAR(100)` | NOT NULL | — | Tên danh mục / thương hiệu vợt |
| **MoTa** | `NVARCHAR(500)` | NULL | — | Mô tả ngắn về danh mục sản phẩm |

*Bảng 2: Thực thể DANH_MUC*

#### 2.3.3. Thực thể `SAN_PHAM`
• SAN_PHAM: Lưu trữ danh mục 100+ mẫu vợt cầu lông thực chiến kèm giá bán, tồn kho và đầy đủ thông số kỹ thuật chuyên sâu.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaSanPham** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh sản phẩm vợt cầu lông |
| **MaDanhMuc** | `INT` | NOT NULL | Khóa ngoại (DANH_MUC) | Mã danh mục chứa sản phẩm |
| **TenSanPham** | `NVARCHAR(200)` | NOT NULL | — | Tên đầy đủ của mẫu vợt |
| **MoTa** | `NVARCHAR(MAX)` | NULL | — | Mô tả chi tiết tính năng và công nghệ vợt |
| **Gia** | `DECIMAL(18,2)` | NOT NULL | — | Đơn giá bán niêm yết (VNĐ) |
| **SoLuongTon** | `INT` | NOT NULL | DEFAULT 0 | Số lượng tồn kho hiện có |
| **ThuongHieu** | `NVARCHAR(100)` | NULL | — | Hãng sản xuất (Yonex, Victor, Li-Ning...) |
| **LoaiVot** | `NVARCHAR(50)` | NULL | — | Phân loại lối chơi (Tấn công, Toàn diện, Phản tạt) |
| **DoCung** | `NVARCHAR(50)` | NULL | — | Độ cứng thân vợt (Dẻo, Trung bình, Cứng, Siêu cứng) |
| **ChatLieu** | `NVARCHAR(100)` | NULL | — | Chất liệu khung & thân vợt (High Modulus Carbon...) |
| **TrongLuong** | `NVARCHAR(50)` | NULL | — | Trọng lượng & chu vi cán vợt (3U/G5, 4U/G5...) |
| **TrangThai** | `NVARCHAR(20)` | NULL | DEFAULT 'Active' | Trạng thái kinh doanh ('Active' hoặc Soft Delete 'Hidden') |
| **DacTinhThucChien** | `NVARCHAR(MAX)` | NULL | — | Chuỗi JSON/mô tả thông số điểm cân bằng, sức căng |
| **NgayCapNhat** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm cập nhật dữ liệu gần nhất |

*Bảng 3: Thực thể SAN_PHAM*

#### 2.3.4. Thực thể `HINH_ANH_SAN_PHAM`
• HINH_ANH_SAN_PHAM: Lưu trữ bộ sưu tập đa hình ảnh cho mỗi sản phẩm vợt và đánh dấu ảnh đại diện chính.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaHinhAnh** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh hình ảnh |
| **MaSanPham** | `INT` | NOT NULL | Khóa ngoại (SAN_PHAM), ON DELETE CASCADE | Mã sản phẩm sở hữu ảnh |
| **DuongDanAnh** | `NVARCHAR(500)` | NOT NULL | — | Đường dẫn tệp ảnh trên máy chủ |
| **LaAnhChinh** | `BIT` | NULL | DEFAULT 0 | Cờ đánh dấu ảnh bìa chính (1: Ảnh chính, 0: Ảnh phụ) |

*Bảng 4: Thực thể HINH_ANH_SAN_PHAM*

#### 2.3.5. Thực thể `MA_GIAM_GIA`
• MA_GIAM_GIA: Lưu trữ cấu hình mã giảm giá (Voucher) theo tiền mặt hoặc phần trăm, hỗ trợ chiến dịch Flash Sale có khung giờ.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaGiamGia** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh chương trình giảm giá |
| **MaCode** | `VARCHAR(50)` | NOT NULL | UNIQUE | Mã nhập giảm giá dành cho khách hàng |
| **GiaTriGiam** | `DECIMAL(18,2)` | NOT NULL | — | Mức giảm giá (số tiền VNĐ hoặc tỷ lệ %) |
| **LoaiGiamGia** | `INT` | NULL | DEFAULT 0 | Loại giảm giá (0: VNĐ cố định, 1: Phần trăm %) |
| **NgayHetHan** | `DATETIME` | NOT NULL | — | Thời điểm hết hiệu lực sử dụng mã |
| **SoLuongDung** | `INT` | NOT NULL | DEFAULT 0 | Số lượt sử dụng còn lại của mã |
| **IsFlashSale** | `BIT` | NULL | DEFAULT 0 | Cờ phân biệt mã Flash Sale (1) và mã thường (0) |
| **NgayBatDau** | `DATETIME` | NULL | — | Thời điểm bắt đầu áp dụng Flash Sale |
| **DonToiThieu** | `DECIMAL(18,2)` | NULL | DEFAULT 0 | Giá trị đơn hàng tối thiểu được áp dụng |

*Bảng 5: Thực thể MA_GIAM_GIA*

#### 2.3.6. Thực thể `GIO_HANG`
• GIO_HANG: Lưu trữ giỏ hàng cá nhân theo mô hình 1-1 với tài khoản người dùng đã đăng ký.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaGioHang** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh giỏ hàng |
| **MaNguoiDung** | `INT` | NOT NULL | Khóa ngoại (NGUOI_DUNG), UNIQUE, CASCADE | Mã chủ sở hữu giỏ hàng (1-1) |
| **NgayTao** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm khởi tạo giỏ hàng |

*Bảng 6: Thực thể GIO_HANG*

#### 2.3.7. Thực thể `CHI_TIET_GIO_HANG`
• CHI_TIET_GIO_HANG: Lưu trữ từng dòng sản phẩm và số lượng đặt tạm bên trong giỏ hàng của khách hàng.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaChiTietGioHang** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh dòng chi tiết giỏ |
| **MaGioHang** | `INT` | NOT NULL | Khóa ngoại (GIO_HANG), ON DELETE CASCADE | Mã giỏ hàng cha |
| **MaSanPham** | `INT` | NOT NULL | Khóa ngoại (SAN_PHAM) | Mã sản phẩm nằm trong giỏ |
| **SoLuong** | `INT` | NOT NULL | DEFAULT 1 | Số lượng sản phẩm khách chọn mua |

*Bảng 7: Thực thể CHI_TIET_GIO_HANG*

#### 2.3.8. Thực thể `DON_HANG`
• DON_HANG: Lưu trữ đơn đặt hàng thương mại điện tử với State Machine trạng thái xử lý và phương thức thanh toán COD/VietQR.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaDonHang** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh đơn hàng |
| **MaNguoiDung** | `INT` | NOT NULL | Khóa ngoại (NGUOI_DUNG) | Mã khách hàng đặt đơn |
| **MaGiamGia** | `INT` | NULL | Khóa ngoại (MA_GIAM_GIA) | Mã voucher đã áp dụng (nếu có) |
| **TongTien** | `DECIMAL(18,2)` | NOT NULL | — | Tổng tiền thanh toán cuối cùng của đơn |
| **TrangThaiDonHang** | `NVARCHAR(50)` | NULL | DEFAULT N'Chờ xác nhận' | Trạng thái: Chờ xác nhận / Đang xử lý / Đang giao hàng / Hoàn thành / Đã hủy |
| **DiaChiGiaoHang** | `NVARCHAR(255)` | NOT NULL | — | Địa chỉ giao nhận hàng cụ thể |
| **SoDienThoaiNhan** | `VARCHAR(15)` | NOT NULL | — | Số điện thoại người nhận hàng |
| **GhiChu** | `NVARCHAR(500)` | NULL | — | Ghi chú của khách hàng (mức căng dây tặng kèm...) |
| **LyDoHuy** | `NVARCHAR(500)` | NULL | — | Lý do hủy đơn từ khách hàng hoặc Quản trị viên |
| **PhuongThucThanhToan** | `NVARCHAR(50)` | NULL | DEFAULT 'COD' | Phương thức thanh toán ('COD', 'Chuyển khoản QR') |
| **TrangThaiThanhToan** | `NVARCHAR(50)` | NULL | DEFAULT N'Chưa thanh toán' | Trạng thái thanh toán / đối soát giao dịch |
| **NgayDat** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm tạo đơn hàng |

*Bảng 8: Thực thể DON_HANG*

#### 2.3.9. Thực thể `CHI_TIET_DON_HANG`
• CHI_TIET_DON_HANG: Lưu trữ từng sản phẩm trong đơn hàng sử dụng kỹ thuật Snapshot Giá (GiaBan) nhằm bảo toàn báo cáo doanh thu lịch sử.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaChiTietDonHang** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh chi tiết đơn hàng |
| **MaDonHang** | `INT` | NOT NULL | Khóa ngoại (DON_HANG), ON DELETE CASCADE | Mã đơn hàng chứa sản phẩm |
| **MaSanPham** | `INT` | NOT NULL | Khóa ngoại (SAN_PHAM) | Mã sản phẩm được mua |
| **SoLuong** | `INT` | NOT NULL | — | Số lượng mua thực tế |
| **GiaBan** | `DECIMAL(18,2)` | NOT NULL | — | Giá bán lưu vết cố định tại thời điểm đặt hàng |

*Bảng 9: Thực thể CHI_TIET_DON_HANG*

#### 2.3.10. Thực thể `THANH_TOAN`
• THANH_TOAN: Lưu trữ bản ghi giao dịch thanh toán gắn 1-1 với mỗi đơn hàng phục vụ đối soát VietQR NAPAS 24/7.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaThanhToan** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh giao dịch thanh toán |
| **MaDonHang** | `INT` | NOT NULL | Khóa ngoại (DON_HANG), UNIQUE, CASCADE | Mã đơn hàng được thanh toán (1-1) |
| **MaGiaoDich** | `VARCHAR(100)` | NULL | — | Mã tham chiếu giao dịch chuyển khoản ngân hàng |
| **PhuongThucThanhToan** | `NVARCHAR(50)` | NOT NULL | — | Hình thức thanh toán thực hiện |
| **TrangThai** | `NVARCHAR(50)` | NULL | DEFAULT N'Chưa thanh toán' | Trạng thái xác nhận thanh toán |
| **ThoiGianThanhToan** | `DATETIME` | NULL | — | Thời điểm hoàn tất xác nhận tiền về |

*Bảng 10: Thực thể THANH_TOAN*

#### 2.3.11. Thực thể `DANH_GIA`
• DANH_GIA: Lưu trữ nhận xét và xếp hạng 1–5 sao từ những khách hàng đã mua hàng thực tế.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaDanhGia** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh bài đánh giá |
| **MaNguoiDung** | `INT` | NOT NULL | Khóa ngoại (NGUOI_DUNG) | Mã khách hàng gửi đánh giá |
| **MaSanPham** | `INT` | NOT NULL | Khóa ngoại (SAN_PHAM) | Mã sản phẩm được đánh giá |
| **SoDiemDanhGia** | `INT` | NULL | CHECK (1 <= SoDiemDanhGia <= 5) | Số sao xếp hạng từ 1 đến 5 |
| **BinhLuan** | `NVARCHAR(MAX)` | NULL | — | Nội dung bình luận đã lọc XSS |
| **NgayGuiDanhGia** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm gửi nhận xét |

*Bảng 11: Thực thể DANH_GIA*

#### 2.3.12. Thực thể `BANNER`
• BANNER: Quản lý các ảnh quảng cáo trang chủ (Hero Carousel, chiến dịch Flash Sale) trong phân hệ CMS.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaBanner** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh banner |
| **TieuDe** | `NVARCHAR(200)` | NULL | — | Tiêu đề hiển thị trên banner |
| **DuongDanAnh** | `VARCHAR(500)` | NOT NULL | — | Đường dẫn hình ảnh banner |
| **LienKet** | `VARCHAR(500)` | NULL | — | Đường dẫn đích khi người dùng nhấp vào |
| **ThuTu** | `INT` | NULL | DEFAULT 0 | Thứ tự ưu tiên hiển thị slide |
| **TrangThai** | `BIT` | NULL | DEFAULT 1 | Trạng thái hiển thị (1: Hiển thị, 0: Ẩn) |
| **NgayTao** | `DATETIME` | NULL | DEFAULT GETDATE() | Ngày tạo banner |

*Bảng 12: Thực thể BANNER*

#### 2.3.13. Thực thể `LIEN_HE`
• LIEN_HE: Lưu trữ yêu cầu hỗ trợ khách hàng và nội dung phản hồi hai chiều từ Quản trị viên.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaLienHe** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh phiếu liên hệ |
| **HoTen** | `NVARCHAR(100)` | NOT NULL | — | Họ tên người gửi liên hệ |
| **SoDienThoai** | `VARCHAR(15)` | NULL | — | Số điện thoại liên lạc |
| **Email** | `VARCHAR(100)` | NOT NULL | — | Email người gửi phản hồi |
| **ChuDeCanHoTro** | `NVARCHAR(200)` | NULL | — | Chủ đề cần tư vấn / khiếu nại |
| **NoiDungChiTiet** | `NVARCHAR(MAX)` | NULL | — | Nội dung chi tiết yêu cầu của khách |
| **TrangThai** | `BIT` | NULL | DEFAULT 0 | Trạng thái xử lý (0: Chờ xử lý, 1: Đã xử lý) |
| **NgayTao** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm khách gửi yêu cầu |
| **PhanHoiAdmin** | `NVARCHAR(MAX)` | NULL | — | Nội dung giải đáp từ Quản trị viên |
| **NgayPhanHoi** | `DATETIME` | NULL | — | Thời điểm Quản trị viên gửi phản hồi |

*Bảng 13: Thực thể LIEN_HE*

#### 2.3.14. Thực thể `TIN_TUC`
• TIN_TUC: Lưu trữ bài viết tin tức cầu lông, hướng dẫn chọn vợt và kinh nghiệm đan cước.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaTinTuc** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh bài viết tin tức |
| **TieuDe** | `NVARCHAR(300)` | NOT NULL | — | Tiêu đề bài viết |
| **NoiDung** | `NVARCHAR(MAX)` | NOT NULL | — | Nội dung bài viết chi tiết |
| **HinhAnh** | `VARCHAR(500)` | NULL | — | Ảnh đại diện bài viết |
| **TacGia** | `INT` | NULL | Khóa ngoại (NGUOI_DUNG) | Mã tác giả biên soạn bài |
| **LuotXem** | `INT` | NULL | DEFAULT 0 | Số lượt đọc tích lũy |
| **TrangThai** | `BIT` | NULL | DEFAULT 1 | Trạng thái xuất bản (1: Công khai, 0: Ẩn) |
| **NgayDang** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm đăng tải bài viết |

*Bảng 14: Thực thể TIN_TUC*

#### 2.3.15. Thực thể `SAN_PHAM_YEU_THICH`
• SAN_PHAM_YEU_THICH: Lưu trữ danh sách sản phẩm yêu thích (Wishlist) của từng khách hàng, chống lưu trùng lặp.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaYeuThich** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh mục yêu thích |
| **MaNguoiDung** | `INT` | NOT NULL | Khóa ngoại (NGUOI_DUNG), CASCADE | Mã khách hàng |
| **MaSanPham** | `INT` | NOT NULL | Khóa ngoại (SAN_PHAM) | Mã vợt được yêu thích |
| **NgayThem** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm lưu vào danh sách (UNIQUE cặp User-Product) |

*Bảng 15: Thực thể SAN_PHAM_YEU_THICH*

#### 2.3.16. Thực thể `LOG_HE_THONG`
• LOG_HE_THONG: Ghi nhận nhật ký kiểm toán hành vi (Audit Log) phục vụ truy vết bảo mật toàn hệ thống.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaLog** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh bản ghi nhật ký |
| **MaNguoiDung** | `INT` | NULL | Khóa ngoại (NGUOI_DUNG) | Mã tài khoản thực hiện thao tác |
| **HanhDong** | `NVARCHAR(MAX)` | NOT NULL | — | Mô tả chi tiết hành động đã thực hiện |
| **BangTacDong** | `VARCHAR(100)` | NULL | — | Tên bảng dữ liệu chịu tác động |
| **ThoiGian** | `DATETIME` | NULL | DEFAULT GETDATE() | Mốc thời gian ghi nhận sự kiện |

*Bảng 16: Thực thể LOG_HE_THONG*

#### 2.3.17. Thực thể `THONG_BAO`
• THONG_BAO: Lưu trữ thông báo chuông thời gian thực gửi tới khách hàng và quản trị viên (đơn hàng, thanh toán, đan vợt, hệ thống).

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaThongBao** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh thông báo |
| **MaNguoiDung** | `INT` | NOT NULL | Khóa ngoại (NGUOI_DUNG), CASCADE | Mã người dùng nhận thông báo |
| **TieuDe** | `NVARCHAR(200)` | NOT NULL | — | Tiêu đề tóm tắt thông báo |
| **NoiDung** | `NVARCHAR(MAX)` | NOT NULL | — | Nội dung chi tiết thông báo |
| **LoaiThongBao** | `NVARCHAR(50)` | NULL | DEFAULT 'ORDER' | Phân loại: ORDER, PAYMENT, PROMOTION, SYSTEM |
| **LienKet** | `VARCHAR(500)` | NULL | — | Đường dẫn chuyển tới trang chi tiết |
| **DaDoc** | `BIT` | NULL | DEFAULT 0 | Trạng thái đã xem (0: Chưa đọc, 1: Đã đọc) |
| **NgayTao** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm phát sinh thông báo |

*Bảng 17: Thực thể THONG_BAO*

#### 2.3.18. Thực thể `PASSWORD_RESET_TOKEN`
• PASSWORD_RESET_TOKEN: Lưu trữ Token đặt lại mật khẩu sử dụng một lần (tiêu thụ nguyên tử kèm thời hạn hết hạn).

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaToken** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh bản ghi token |
| **MaNguoiDung** | `INT` | NOT NULL | Khóa ngoại (NGUOI_DUNG), CASCADE | Mã tài khoản yêu cầu khôi phục mật khẩu |
| **TokenHash** | `VARCHAR(255)` | NOT NULL | — | Mã băm SHA-256 của Token gửi qua email |
| **ExpiresAt** | `DATETIME` | NOT NULL | — | Thời điểm hết hạn Token |
| **UsedAt** | `DATETIME` | NULL | — | Thời điểm Token đã được sử dụng (NULL nếu chưa dùng) |
| **CreatedAt** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm tạo yêu cầu đặt lại mật khẩu |

*Bảng 18: Thực thể PASSWORD_RESET_TOKEN*

#### 2.3.19. Thực thể `HOA_DON`
• HOA_DON: Lưu trữ hóa đơn điện tử GTGT (FRS) kèm dữ liệu Snapshot người bán & người mua phục vụ tra cứu và xuất tệp .DOCX.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaHoaDon** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh hóa đơn điện tử |
| **MaDonHang** | `INT` | NOT NULL | Khóa ngoại (DON_HANG), UNIQUE | Mã đơn hàng tương ứng (1-1) |
| **SoHoaDon** | `VARCHAR(50)` | NOT NULL | UNIQUE | Số hóa đơn phát hành duy nhất |
| **MauSo** | `VARCHAR(20)` | NOT NULL | DEFAULT '01GTKT0/001' | Mẫu số hóa đơn GTGT |
| **KyHieu** | `VARCHAR(20)` | NOT NULL | DEFAULT 'SM/26E' | Ký hiệu phát hành hóa đơn |
| **MaTraCuu** | `VARCHAR(50)` | NOT NULL | UNIQUE | Mã tra cứu hóa đơn công khai |
| **MaNguoiDung** | `INT` | NOT NULL | Khóa ngoại (NGUOI_DUNG) | Mã khách hàng đứng tên hóa đơn |
| **TenNguoiBan** | `NVARCHAR(200)` | NOT NULL | — | Tên đơn vị bán hàng tại thời điểm xuất |
| **MaSoThueNguoiBan** | `VARCHAR(50)` | NOT NULL | — | Mã số thuế cửa hàng Badminton Shop |
| **DiaChiNguoiBan** | `NVARCHAR(255)` | NOT NULL | — | Địa chỉ trụ sở bên bán |
| **SoDienThoaiNguoiBan** | `VARCHAR(20)` | NOT NULL | — | Số điện thoại bên bán |
| **EmailNguoiBan** | `VARCHAR(100)` | NOT NULL | — | Email bên bán |
| **TenKhachHang** | `NVARCHAR(100)` | NOT NULL | — | Tên người mua hàng / doanh nghiệp |
| **MaKhachHang** | `VARCHAR(20)` | NOT NULL | — | Mã định danh khách hàng trên hóa đơn |
| **SoDienThoaiKhachHang** | `VARCHAR(20)` | NOT NULL | — | Số điện thoại khách hàng |
| **EmailKhachHang** | `VARCHAR(100)` | NULL | — | Email nhận hóa đơn điện tử |
| **DiaChiKhachHang** | `NVARCHAR(255)` | NULL | — | Địa chỉ người mua hàng |
| **MaSoThueKhachHang** | `VARCHAR(50)` | NULL | — | Mã số thuế người mua (nếu có) |
| **CCCD** | `VARCHAR(20)` | NULL | — | Số CCCD người mua đối chiếu thuế |
| **PhuongThucThanhToan** | `NVARCHAR(50)` | NOT NULL | — | Hình thức thanh toán ghi trên hóa đơn |
| **TongTienHang** | `DECIMAL(18,2)` | NOT NULL | — | Tổng tiền hàng trước chiết khấu |
| **TienGiam** | `DECIMAL(18,2)` | NOT NULL | DEFAULT 0 | Tổng số tiền được giảm từ Voucher |
| **PhiVanChuyen** | `DECIMAL(18,2)` | NOT NULL | DEFAULT 0 | Phí vận chuyển |
| **TongThanhToan** | `DECIMAL(18,2)` | NOT NULL | — | Tổng giá trị thanh toán cuối cùng |
| **TrangThai** | `NVARCHAR(50)` | NULL | DEFAULT N'Đã phát hành' | Trạng thái phát hành hóa đơn |
| **NgayLap** | `DATETIME` | NULL | DEFAULT GETDATE() | Ngày giờ lập hóa đơn |

*Bảng 19: Thực thể HOA_DON*

#### 2.3.20. Thực thể `HOA_DON_CHI_TIET`
• HOA_DON_CHI_TIET: Lưu trữ từng mặt hàng trên hóa đơn GTGT với tên và đơn giá Snapshot tại thời điểm xuất.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaHoaDonChiTiet** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh dòng chi tiết hóa đơn |
| **MaHoaDon** | `INT` | NOT NULL | Khóa ngoại (HOA_DON), ON DELETE CASCADE | Mã hóa đơn cha |
| **MaSanPham** | `INT` | NOT NULL | Khóa ngoại (SAN_PHAM) | Mã sản phẩm gốc |
| **TenSanPhamSnapshot** | `NVARCHAR(200)` | NOT NULL | — | Tên sản phẩm lưu cố định tại thời điểm xuất |
| **MaSanPhamSnapshot** | `VARCHAR(50)` | NULL | — | Mã hàng hóa (SKU) lưu cố định |
| **SoLuong** | `INT` | NOT NULL | CHECK (SoLuong > 0) | Số lượng hàng hóa xuất hóa đơn |
| **DonGia** | `DECIMAL(18,2)` | NOT NULL | CHECK (DonGia >= 0) | Đơn giá bán tại thời điểm lập hóa đơn |
| **ThanhTien** | `DECIMAL(18,2)` | NOT NULL | CHECK (ThanhTien >= 0) | Thành tiền của dòng hàng hóa |

*Bảng 20: Thực thể HOA_DON_CHI_TIET*

#### 2.3.21. Thực thể `BAO_HANH_SAN_PHAM`
• BAO_HANH_SAN_PHAM: Lưu trữ phiếu bảo hành điện tử theo mã Serial khắc Laser nón vợt (12 tháng) kèm kết quả giám định khung vợt.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaBaoHanh** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh bản ghi bảo hành |
| **SerialVot** | `VARCHAR(100)` | NOT NULL | UNIQUE | Mã Serial khắc Laser duy nhất trên nón vợt |
| **MaDonHang** | `INT` | NULL | Khóa ngoại (DON_HANG) | Mã đơn hàng kích hoạt bảo hành |
| **MaKhachHang** | `INT` | NULL | Khóa ngoại (NGUOI_DUNG) | Mã khách hàng sở hữu vợt |
| **MaSanPham** | `INT` | NULL | Khóa ngoại (SAN_PHAM) | Mã sản phẩm vợt được bảo hành |
| **TenSanPham** | `NVARCHAR(200)` | NOT NULL | — | Tên sản phẩm bảo hành |
| **NgayKichHoat** | `DATETIME` | NULL | DEFAULT GETDATE() | Ngày kích hoạt bảo hành điện tử |
| **ThoiHanThang** | `INT` | NULL | DEFAULT 12 | Thời hạn bảo hành mặc định (12 tháng) |
| **NgayHetHan** | `DATETIME` | NULL | — | Ngày hết hiệu lực bảo hành |
| **TrangThai** | `NVARCHAR(50)` | NULL | DEFAULT 'HIEU_LUC' | HIEU_LUC / DANG_XU_LY / DUOC_BAO_HANH / TU_CHOI_BAO_HANH / HET_HAN |
| **LyDoBaoHanh** | `NVARCHAR(500)` | NULL | — | Mô tả tình trạng sập khung/gãy cọc từ khách |
| **KetQuaThamDinh** | `NVARCHAR(500)` | NULL | — | Kết luận giám định kỹ thuật của KTV/Admin |
| **MaDinhDanhDH** | `NVARCHAR(200)` | NULL | — | Mã đối chiếu định danh đơn hàng |
| **NgayHenTra** | `DATETIME` | NULL | — | Ngày hẹn trả vợt bảo hành cho khách |
| **MaPhieuBaoHanh** | `VARCHAR(50)` | NULL | — | Số phiếu tiếp nhận bảo hành |

*Bảng 21: Thực thể BAO_HANH_SAN_PHAM*

#### 2.3.22. Thực thể `SYSTEM_CONFIG`
• SYSTEM_CONFIG: Lưu trữ các cặp cấu hình vận hành toàn hệ thống dưới dạng Key-Value (thuế suất, ngân hàng VietQR, ngưỡng tồn kho...).

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **ConfigKey** | `VARCHAR(100)` | NOT NULL | Khóa chính | Khóa tham số cấu hình hệ thống |
| **ConfigValue** | `NVARCHAR(1000)` | NOT NULL | — | Giá trị cấu hình tương ứng |
| **Description** | `NVARCHAR(500)` | NULL | — | Mô tả ý nghĩa tham số cấu hình |
| **LastUpdated** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm thay đổi cấu hình gần nhất |
| **UpdatedBy** | `NVARCHAR(100)` | NULL | — | Tên quản trị viên thực hiện cập nhật |

*Bảng 22: Thực thể SYSTEM_CONFIG*

#### 2.3.23. Thực thể `DICH_VU_DAN_CUOC`
• DICH_VU_DAN_CUOC: Lưu trữ phiếu đặt lịch dịch vụ căng cước vợt điện tử (kg/lbs, kiểu đan, tiến độ máy căng và công nợ thanh toán).

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaPhieuDan** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh phiếu căng cước vợt |
| **MaKhachHang** | `INT` | NULL | Khóa ngoại (NGUOI_DUNG) | Mã tài khoản khách đặt lịch (nếu có) |
| **MaSanPham** | `INT` | NULL | Khóa ngoại (SAN_PHAM) | Mã mẫu vợt cần đan (nếu mua tại shop) |
| **TenKhachHang** | `NVARCHAR(150)` | NOT NULL | — | Tên khách hàng gửi vợt căng cước |
| **SoDienThoai** | `VARCHAR(20)` | NOT NULL | — | Số điện thoại thông báo nhận vợt |
| **TenVot** | `NVARCHAR(200)` | NOT NULL | — | Tên cây vợt thực hiện căng cước |
| **LoaiCuoc** | `NVARCHAR(100)` | NOT NULL | — | Mã dây cước sử dụng (BG65, BG80, Exbolt 63...) |
| **SoKyCangKg** | `DECIMAL(4,1)` | NOT NULL | — | Mức lực căng theo kilogam (kg) |
| **SoKyCangLbs** | `DECIMAL(4,1)` | NOT NULL | — | Mức lực căng quy đổi theo pound (lbs) |
| **KieuDan** | `NVARCHAR(50)` | NULL | DEFAULT '4 Nút' | Kỹ thuật đan cước (2 Nút hoặc 4 Nút) |
| **KyThuatVien** | `NVARCHAR(100)` | NULL | — | Tên kỹ thuật viên trực tiếp thao tác máy căng |
| **GiaCuoc** | `DECIMAL(18,2)` | NULL | DEFAULT 0 | Chi phí bộ dây cước |
| **TienCong** | `DECIMAL(18,2)` | NULL | DEFAULT 0 | Tiền công dịch vụ đan vợt |
| **TongChiPhi** | `DECIMAL(18,2)` | NULL | DEFAULT 0 | Tổng số tiền dịch vụ cần thanh toán |
| **TrangThai** | `NVARCHAR(50)` | NULL | DEFAULT 'TIEP_NHAN' | TIEP_NHAN -> DANG_DAN -> HOAN_THANH -> DA_TRA_KHACH |
| **DaThanhToan** | `BIT` | NULL | DEFAULT 0 | Trạng thái tất toán công nợ (0: Chưa, 1: Đã trả) |
| **PhuongThucThanhToan** | `NVARCHAR(50)` | NULL | — | Phương thức thanh toán (Tiền mặt / VietQR) |
| **NgayTiepNhan** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm tiếp nhận vợt |
| **NgayHenTra** | `DATETIME` | NULL | — | Thời điểm dự kiến giao trả vợt |
| **GhiChu** | `NVARCHAR(500)` | NULL | — | Ghi chú thêm của khách hoặc kỹ thuật viên |

*Bảng 23: Thực thể DICH_VU_DAN_CUOC*

#### 2.3.24. Thực thể `CA_LAM_VIEC`
• CA_LAM_VIEC: Lưu trữ phiên mở/đóng ca thu ngân POS, kiểm kê tiền mặt đầu ca - cuối ca và đối soát chênh lệch doanh thu.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaCa** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh ca làm việc |
| **MaNhanVien** | `INT` | NOT NULL | — | Mã tài khoản nhân viên trực ca |
| **TenNhanVien** | `NVARCHAR(150)` | NOT NULL | — | Họ tên nhân viên trực ca |
| **GioMoCa** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm mở ca làm việc |
| **GioDongCa** | `DATETIME` | NULL | — | Thời điểm kết thúc & chốt ca |
| **TienMatDauCa** | `DECIMAL(18,2)` | NULL | DEFAULT 0 | Số dư tiền mặt bàn giao đầu ca |
| **DoanhThuTienMat** | `DECIMAL(18,2)` | NULL | DEFAULT 0 | Tổng thu tiền mặt trong ca |
| **DoanhThuChuyenKhoan** | `DECIMAL(18,2)` | NULL | DEFAULT 0 | Tổng thu chuyển khoản QR trong ca |
| **TienMatKiemKeCuoiCa** | `DECIMAL(18,2)` | NULL | DEFAULT 0 | Số tiền mặt thực kiểm cuối ca |
| **ChenhLech** | `DECIMAL(18,2)` | NULL | DEFAULT 0 | Số tiền thừa/thiếu khi chốt ca |
| **TrangThai** | `NVARCHAR(50)` | NULL | DEFAULT 'DANG_MO' | Trạng thái ca ('DANG_MO' hoặc đã đóng) |
| **GhiChuGiaiTrinh** | `NVARCHAR(500)` | NULL | — | Ghi chú giải trình chênh lệch tiền (nếu có) |

*Bảng 24: Thực thể CA_LAM_VIEC*

#### 2.3.25. Thực thể `NHA_CUNG_CAP`
• NHA_CUNG_CAP: Lưu trữ danh bạ các nhà phân phối vợt cầu lông, phụ kiện và dây cước chính hãng.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaNCC** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh nhà cung cấp |
| **MaNhaCungCap** | `NVARCHAR(50)` | NULL | — | Mã quản lý đối tác NCC (ví dụ NCC-YNX) |
| **TenNCC** | `NVARCHAR(255)` | NOT NULL | — | Tên doanh nghiệp nhà cung cấp |
| **NguoiLienHe** | `NVARCHAR(100)` | NULL | — | Tên người đại diện giao dịch |
| **MaSoThue** | `VARCHAR(30)` | NULL | — | Mã số thuế doanh nghiệp nhà cung cấp |
| **SoDienThoai** | `VARCHAR(20)` | NULL | — | Số điện thoại liên hệ đặt hàng |
| **Email** | `VARCHAR(100)` | NULL | — | Email giao dịch với nhà cung cấp |
| **DiaChi** | `NVARCHAR(500)` | NULL | — | Địa chỉ kho / trụ sở NCC |
| **HangPhanPhoi** | `NVARCHAR(100)` | NULL | — | Thương hiệu chính phân phối |
| **TrangThai** | `INT` | NULL | DEFAULT 1 | Trạng thái hợp tác (1: Đang hợp tác, 0: Ngừng) |
| **NgayTao** | `DATETIME` | NULL | DEFAULT GETDATE() | Ngày thêm nhà cung cấp |

*Bảng 25: Thực thể NHA_CUNG_CAP*

#### 2.3.26. Thực thể `PHIEU_NHAP_KHO`
• PHIEU_NHAP_KHO: Lưu trữ chứng từ nhập hàng hóa từ nhà cung cấp phục vụ quản lý tồn kho và tính giá vốn (COGS) PnL.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaPhieuNhap** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh phiếu nhập kho |
| **MaNCC** | `INT` | NOT NULL | — | Mã nhà cung cấp xuất lô hàng |
| **TenNCC** | `NVARCHAR(255)` | NULL | — | Tên nhà cung cấp lưu kèm chứng từ |
| **MaNguoiNhap** | `INT` | NULL | — | Mã quản trị viên xác nhận nhập kho |
| **NgayNhap** | `DATETIME` | NULL | DEFAULT GETDATE() | Ngày giờ lập phiếu nhập |
| **TongTienNhap** | `DECIMAL(18,2)` | NULL | DEFAULT 0 | Tổng giá trị lô hàng nhập kho |
| **TrangThaiThanhToan** | `VARCHAR(50)` | NULL | DEFAULT 'CHUA_THANH_TOAN' | Trạng thái thanh toán công nợ với NCC |
| **GhiChu** | `NVARCHAR(500)` | NULL | — | Ghi chú kiểm nhận hàng hóa |

*Bảng 26: Thực thể PHIEU_NHAP_KHO*

#### 2.3.27. Thực thể `CHI_TIET_PHIEU_NHAP`
• CHI_TIET_PHIEU_NHAP: Lưu trữ chi tiết từng sản phẩm, đơn giá vốn nhập kho và số lô sản xuất trong phiếu nhập kho.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaChiTiet** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh dòng chi tiết nhập kho |
| **MaPhieuNhap** | `INT` | NOT NULL | — | Mã phiếu nhập kho cha |
| **MaSanPham** | `INT` | NOT NULL | — | Mã sản phẩm được cộng tồn kho |
| **TenSanPham** | `NVARCHAR(255)` | NULL | — | Tên sản phẩm lưu tại thời điểm nhập |
| **SoLuongNhap** | `INT` | NOT NULL | — | Số lượng hàng nhập thêm |
| **DonGiaNhap** | `DECIMAL(18,2)` | NOT NULL | — | Giá vốn nhập trên mỗi đơn vị |
| **ThanhTien** | `DECIMAL(18,2)` | NOT NULL | — | Thành tiền nhập của dòng hàng |
| **SoLo** | `VARCHAR(50)` | NULL | — | Số lô nhập hàng phục vụ truy xuất |
| **NgaySanXuat** | `DATE` | NULL | — | Ngày sản xuất của lô vợt/cước |

*Bảng 27: Thực thể CHI_TIET_PHIEU_NHAP*

#### 2.3.28. Thực thể `TIN_NHAN_ADMIN`
• TIN_NHAN_ADMIN: Lưu trữ luồng trao đổi tin nhắn hỗ trợ hai chiều gắn với từng phiếu liên hệ CSKH.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaTinNhan** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh tin nhắn |
| **MaLienHe** | `INT` | NULL | Khóa ngoại (LIEN_HE), ON DELETE SET NULL | Mã phiếu liên hệ liên kết |
| **GuiTu** | `NVARCHAR(150)` | NOT NULL | — | Tên hiển thị người gửi (Admin / Khách) |
| **EmailGuiTu** | `VARCHAR(100)` | NOT NULL | — | Địa chỉ email người gửi |
| **NoiDung** | `NVARCHAR(MAX)` | NOT NULL | — | Nội dung tin nhắn trao đổi |
| **TuAdmin** | `BIT` | NULL | DEFAULT 0 | Cờ phân biệt người gửi (1: Admin, 0: Khách) |
| **DaDoc** | `BIT` | NULL | DEFAULT 0 | Trạng thái đã đọc tin nhắn |
| **NgayGui** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm gửi tin nhắn |

*Bảng 28: Thực thể TIN_NHAN_ADMIN*

#### 2.3.29. Thực thể `ADMIN_REACT_PREFERENCES`
• ADMIN_REACT_PREFERENCES: Lưu trữ tùy chọn cá nhân hóa giao diện Cockpit Quản trị viên (theme sáng/tối, khung biểu đồ, auto-refresh).

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaPreference** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh bản ghi cấu hình UI |
| **MaNguoiDung** | `INT` | NOT NULL | Khóa ngoại (NGUOI_DUNG), CASCADE | Mã quản trị viên sở hữu tùy chọn |
| **ThemeMode** | `NVARCHAR(20)` | NULL | DEFAULT 'dark' | Chế độ giao diện ('dark' hoặc 'light') |
| **SidebarCollapsed** | `BIT` | NULL | DEFAULT 0 | Trạng thái thu gọn thanh điều hướng |
| **ActiveTab** | `NVARCHAR(50)` | NULL | DEFAULT 'dashboard' | Tab mặc định khi mở Admin Cockpit |
| **ChartTimeRange** | `NVARCHAR(20)` | NULL | DEFAULT '30days' | Khoảng thời gian biểu đồ thống kê |
| **CompactMode** | `BIT` | NULL | DEFAULT 0 | Chế độ hiển thị gọn bảng dữ liệu |
| **AutoRefreshInterval** | `INT` | NULL | DEFAULT 30 | Chu kỳ tự làm mới KPI (giây) |
| **NgayCapNhat** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm lưu cấu hình mới nhất |

*Bảng 29: Thực thể ADMIN_REACT_PREFERENCES*

#### 2.3.30. Thực thể `ADMIN_REACT_QUICK_ACTIONS`
• ADMIN_REACT_QUICK_ACTIONS: Lưu trữ danh sách phím tắt tác vụ nhanh (Quick Actions) do từng Quản trị viên thiết lập trên Cockpit.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaAction** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh phím tắt tác vụ |
| **MaNguoiDung** | `INT` | NOT NULL | Khóa ngoại (NGUOI_DUNG), CASCADE | Mã quản trị viên tạo phím tắt |
| **TieuDeAction** | `NVARCHAR(100)` | NOT NULL | — | Tên hiển thị của nút thao tác nhanh |
| **DuongDan** | `VARCHAR(255)` | NOT NULL | — | Đường dẫn đích chuyển tới chức năng |
| **IconClass** | `VARCHAR(100)` | NULL | DEFAULT 'bi-lightning-charge' | Tên lớp icon hiển thị |
| **ThuTuHienThi** | `INT` | NULL | DEFAULT 1 | Thứ tự sắp xếp trên thanh tác vụ |
| **KichHoat** | `BIT` | NULL | DEFAULT 1 | Trạng thái bật/tắt phím tắt |
| **NgayTao** | `DATETIME` | NULL | DEFAULT GETDATE() | Ngày khởi tạo phím tắt |

*Bảng 30: Thực thể ADMIN_REACT_QUICK_ACTIONS*

#### 2.3.31. Thực thể `ADMIN_REACT_AUDIT_LOG`
• ADMIN_REACT_AUDIT_LOG: Lưu trữ nhật ký kiểm toán chi tiết theo module trên phân hệ Admin Cockpit kèm địa chỉ IP và User-Agent.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaAudit** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh dòng nhật ký Admin |
| **MaNguoiDung** | `INT` | NULL | Khóa ngoại (NGUOI_DUNG), ON DELETE SET NULL | Mã tài khoản thực hiện |
| **HanhDong** | `NVARCHAR(100)` | NOT NULL | — | Tên thao tác thực thi |
| **Module** | `NVARCHAR(50)` | NOT NULL | — | Phân hệ chức năng xảy ra thao tác |
| **ChiTiet** | `NVARCHAR(MAX)` | NULL | — | Dữ liệu chi tiết thay đổi |
| **IpAddress** | `VARCHAR(50)` | NULL | — | Địa chỉ IP máy trạm thực hiện |
| **UserAgent** | `VARCHAR(255)` | NULL | — | Thông tin trình duyệt của người thao tác |
| **ThoiGian** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm phát sinh thao tác |

*Bảng 31: Thực thể ADMIN_REACT_AUDIT_LOG*

#### 2.3.32. Thực thể `ADMIN_REACT_DASHBOARD_WIDGET`
• ADMIN_REACT_DASHBOARD_WIDGET: Quản lý danh sách các khối Widget thống kê hiển thị trên trang chủ Admin Command Center.

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaWidget** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh widget |
| **MaWidgetCode** | `VARCHAR(50)` | NOT NULL | UNIQUE | Mã định danh kỹ thuật duy nhất của widget |
| **TenWidget** | `NVARCHAR(100)` | NOT NULL | — | Tên hiển thị khối thống kê |
| **ViTriCot** | `INT` | NULL | DEFAULT 1 | Vị trí cột bố cục trên lưới Dashboard |
| **ThuTuSapXep** | `INT` | NULL | DEFAULT 1 | Thứ tự hiển thị trong cột |
| **TrangThaiHienThi** | `BIT` | NULL | DEFAULT 1 | Cờ ẩn/hiện widget trên giao diện |
| **NgayTao** | `DATETIME` | NULL | DEFAULT GETDATE() | Ngày tạo cấu hình widget |

*Bảng 32: Thực thể ADMIN_REACT_DASHBOARD_WIDGET*

#### 2.3.33. Thực thể `NGUOI_DUNG_PROFILE`
• NGUOI_DUNG_PROFILE: Lưu trữ hồ sơ mở rộng cộng đồng người chơi cầu lông (/profile/{username}: câu lạc bộ, trình độ, tay thuận, vợt tủ).

| Thuộc tính | Kiểu dữ liệu | Bắt buộc | Ràng buộc | Mô tả |
| :--- | :--- | :---: | :--- | :--- |
| **MaProfile** | `INT` | NOT NULL | Khóa chính, IDENTITY | Mã định danh hồ sơ mở rộng |
| **MaNguoiDung** | `INT` | NOT NULL | Khóa ngoại (NGUOI_DUNG), UNIQUE, CASCADE | Mã tài khoản người dùng liên kết (1-1) |
| **Username** | `VARCHAR(50)` | NOT NULL | UNIQUE | Tên định danh công khai duy nhất |
| **HinhAnhDaiDien** | `NVARCHAR(500)` | NULL | — | Đường dẫn ảnh đại diện hồ sơ |
| **TieuSuBio** | `NVARCHAR(500)` | NULL | — | Giới thiệu ngắn của người chơi cầu lông |
| **CauLacBo** | `NVARCHAR(200)` | NULL | — | Tên câu lạc bộ / sân cầu sinh hoạt |
| **TrinhDoChoi** | `NVARCHAR(100)` | NULL | DEFAULT N'Phong trào' | Cấp độ chơi (Phong trào, Bán chuyên, Chuyên nghiệp) |
| **TayThuan** | `NVARCHAR(50)` | NULL | DEFAULT N'Tay phải' | Tay cầm vợt thuận |
| **VotYeuThich** | `NVARCHAR(200)` | NULL | — | Tên cây vợt ưa thích đang sử dụng |
| **NgayCapNhat** | `DATETIME` | NULL | DEFAULT GETDATE() | Thời điểm chỉnh sửa hồ sơ gần nhất |

*Bảng 33: Thực thể NGUOI_DUNG_PROFILE*

---

## BÀI 3 (2 ĐIỂM): DÙNG CHATGPT / AI HỖ TRỢ PHÂN TÍCH VÀ TỐI ƯU HÓA CSDL

Để nâng cao chất lượng và độ bền vững của kiến trúc cơ sở dữ liệu, nhóm đã ứng dụng mô hình trí tuệ nhân tạo (AI / ChatGPT) đóng vai trò Chuyên gia Kiến trúc CSDL Cấp cao (Senior Database Architect) nhằm phản biện, rà soát lỗ hổng và đề xuất phương án cải tiến thiết kế:

### 3.1. Dữ liệu đầu vào và Prompt chuyên gia gửi AI phân tích

Nhóm đã trích xuất toàn bộ cấu trúc DDL của các bảng từ sơ đồ ERD Level 2 và gửi kèm câu lệnh prompt chuyên sâu sau:

> *"Bạn là Chuyên gia Kiến trúc Cơ sở Dữ liệu Cấp cao (Senior Database Architect). Dưới đây là lược đồ thiết kế CSDL quan hệ (ERD Level 2) cho hệ thống Website Bán Vợt Cầu Lông & Dịch vụ Kỹ thuật Badminton Shop chạy trên Microsoft SQL Server và Java Servlet MVC. Hãy đóng vai trò kiểm thử chất lượng dữ liệu: Rà soát toàn bộ các bảng, chỉ ra tối thiểu 5 điểm nghẽn hoặc lỗ hổng thiết kế (về tính toàn vẹn dữ liệu, rủi ro mất mát lịch sử tài chính, thiếu sót ràng buộc logic, hiệu năng truy vấn và bảo mật). Đề xuất giải pháp khắc phục chi tiết chuẩn 3NF để nhóm cải tiến hệ thống."*

### 3.2. Phản hồi của AI: Liệt kê 5 lỗi và điểm nghẽn thiết kế được phát hiện

Dưới đây là 5 phát hiện phản biện sắc bén từ AI mà nhóm đã tiếp nhận và ghi nhận:

1. **Lỗ hổng 1: Sai lệch Doanh thu Lịch sử khi thay đổi Giá niêm yết (Price Drift Anomaly):** Nếu bảng `CHI_TIET_DON_HANG` chỉ lưu `MaSanPham` và số lượng mà không lưu trường `GiaBan` (và không tách riêng `HOA_DON` / `HOA_DON_CHI_TIET` Snapshot), thì mỗi khi quản trị viên cập nhật giá vợt mới, tổng tiền các đơn hàng và hóa đơn GTGT trong quá khứ sẽ bị tính toán lại sai lệch, làm hỏng toàn bộ báo cáo tài chính PnL.
2. **Lỗ hổng 2: Thiếu Non-Clustered Index trên các cột tra cứu tần suất cao:** Các truy vấn lọc đơn hàng theo `MaNguoiDung`/`TrangThaiDonHang`, lọc sản phẩm theo `MaDanhMuc`/`Gia`, tra cứu hóa đơn theo `MaTraCuu` và lọc thông báo chưa đọc diễn ra liên tục. Nếu thiếu các Non-Clustered Index chuyên dụng và UNIQUE Index trên `NGUOI_DUNG(Email)` / `BAO_HANH_SAN_PHAM(SerialVot)`, máy chủ SQL Server sẽ phải Table Scan gây nghẽn I/O.
3. **Lỗ hổng 3: Thiếu ràng buộc CHECK ở tầng CSDL và kiểm soát dữ liệu biên:** Các cột nhạy cảm như `VaiTro` tài khoản, `SoDiemDanhGia` (1..5), `SoLuong`/`DonGia`/`ThanhTien` chi tiết hóa đơn cần ràng buộc `CHECK` trực tiếp trong DDL SQL Server (kết hợp kiểm soát nghiệp vụ biên độ lực căng `kg`/`lbs` ở tầng Java Servlet/Service) để ngăn dữ liệu dị biệt lọt vào DB.
4. **Lỗ hổng 4: Rủi ro Cascade Delete trên tài khoản người dùng làm mất vết giao dịch tài chính:** Nếu thiết lập `ON DELETE CASCADE` từ bảng `NGUOI_DUNG` xuống `DON_HANG` và `HOA_DON`, khi một tài khoản bị xóa sẽ kéo theo việc xóa sạch toàn bộ dữ liệu đơn hàng và hóa đơn GTGT liên quan, vi phạm nguyên tắc kiểm toán tài chính.
5. **Lỗ hổng 5: Rủi ro Race Condition khi trừ tồn kho và lượt sử dụng Voucher Flash Sale:** Khi nhiều khách cùng bấm đặt mua cùng một mẫu vợt cuối cùng hoặc cùng dùng 1 mã giảm giá trong `MA_GIAM_GIA` đồng thời, nếu kiểm tra và cập nhật tách rời nhau sẽ xảy ra tình trạng bán âm tồn kho hoặc dùng vượt hạn mức voucher.

### 3.3. Phương án cải tiến và hiệu chỉnh ERD Level 2 dựa trên góp ý của AI

Tiếp thu 100% các khuyến nghị chuyên môn của AI, nhóm đã đối chiếu và triển khai trực tiếp vào `Database/database.sql` và tầng DAO:
1. **Áp dụng Snapshot Giá & Chứng từ:** Bổ sung `GiaBan decimal(18,2) NOT NULL` tại `CHI_TIET_DON_HANG`, đóng băng toàn bộ Snapshot người bán/người mua tại `HOA_DON` và `DonGia`/`TenSanPhamSnapshot` tại `HOA_DON_CHI_TIET` (cùng `DonGiaNhap` tại `CHI_TIET_PHIEU_NHAP`).
2. **Tối ưu 22 Non-Clustered Index trong `database.sql`:** Bổ sung hệ thống chỉ mục `IX_NGUOI_DUNG_Username`, `IX_SAN_PHAM_MaDanhMuc`, `IX_SAN_PHAM_Gia`, `IX_DON_HANG_MaNguoiDung`, `IX_DON_HANG_TrangThai`, `IX_HOA_DON_MaTraCuu`, `IX_PASSWORD_RESET_TOKEN_Hash`... kết hợp các ràng buộc `UNIQUE` tự động trên `NGUOI_DUNG(Email)` và `BAO_HANH_SAN_PHAM(SerialVot)`.
3. **Thiết lập ràng buộc CHECK chuẩn SQL Server:** Khai báo `CHECK (VaiTro IN ('Admin', 'Customer'))` trên `NGUOI_DUNG`, `CHECK (SoDiemDanhGia BETWEEN 1 AND 5)` trên `DANH_GIA`, `CHECK (SoLuong > 0)` / `DonGia >= 0` / `ThanhTien >= 0` trên `HOA_DON_CHI_TIET`, kết hợp kiểm soát biên độ lực căng `kg`/`lbs` ở tầng Java.
4. **Kiểm soát luật toàn vẹn tham chiếu (Referential Integrity):** Áp dụng `ON DELETE NO ACTION` (mặc định SQL Server) từ `NGUOI_DUNG` sang `DON_HANG` và `HOA_DON` (kết hợp Soft Delete `TrangThai = 'Locked'` / `'Hidden'`); chỉ dùng `ON DELETE CASCADE` cho thực thể phụ thuộc trực tiếp (`GIO_HANG`, `CHI_TIET_GIO_HANG`, `CHI_TIET_DON_HANG`, `THANH_TOAN`, `HOA_DON_CHI_TIET`, `THONG_BAO`) và `ON DELETE SET NULL` cho nhật ký (`TIN_NHAN_ADMIN`, `ADMIN_REACT_AUDIT_LOG`).
5. **Khóa đồng thời nguyên tử trong ACID Transaction:** Trong `OrderDAO.placeOrder()`, thực thi cập nhật tồn kho nguyên tử (Atomic Stock Update) và cập nhật lượt voucher có điều kiện (Atomic Coupon Usage Update) bên trong cùng một transaction `setAutoCommit(false)` trước khi ghi nhận đơn hàng, ngăn chặn bán âm tồn kho và dùng vượt voucher.

### 3.4. Báo cáo đánh giá: “AI đã giúp nhóm cải thiện thiết kế CSDL như thế nào?”

Việc ứng dụng trí tuệ nhân tạo (AI) trong quá trình thiết kế cơ sở dữ liệu đã mang lại cho nhóm sinh viên những giá trị đột phá vượt xa phương pháp tự học truyền thống:

Thứ nhất, nâng cao góc nhìn kiến trúc chuyên nghiệp: Sinh viên thường chỉ tập trung vào việc tạo đủ bảng và nối được khóa ngoại sao cho ứng dụng chạy được (functional perspective). AI đã đóng vai trò như một kiến trúc sư trưởng kỳ cựu, buộc nhóm phải nhìn nhận CSDL dưới lăng kính bảo toàn dữ liệu lịch sử tài chính, an toàn giao dịch đồng thời và phòng vệ các tình huống biên (edge cases) mà một người mới học rất dễ bỏ qua.

Thứ hai, phát hiện sớm các lỗ hổng tốn kém: Những lỗi thiết kế như thiếu trường Snapshot Giá hay Cascade Delete sai vị trí là những lỗi cực kỳ nguy hiểm. Nếu không phát hiện ở giai đoạn thiết kế CSDL này mà để đến khi hệ thống đã đi vào vận hành thực tế mới phát hiện, chi phí tái cấu trúc mã nguồn Java và chuyển đổi dữ liệu (data migration) sẽ vô cùng tốn kém và phức tạp. AI đã giúp nhóm 'sửa sai ở chi phí rẻ nhất'.

Thứ ba, chuẩn hóa tư duy lập trình và thiết kế dữ liệu: Nhờ sự phản biện của AI, các thành viên trong nhóm đã nắm vững bản chất vì sao cần đặt ràng buộc CHECK ở tầng cơ sở dữ liệu thay vì chỉ kiểm tra ở tầng JavaScript Client, hiểu rõ cơ chế hoạt động của Non-Clustered Index trên SQL Server và nâng cao năng lực chuẩn hóa dữ liệu 3NF chuẩn mực phục vụ bảo vệ đồ án tốt nghiệp sau này.

---

## BÀI 4 (2 ĐIỂM): XÂY DỰNG MÔ HÌNH TRIỂN KHAI VÀ LƯU ĐỒ (FLOWCHART)

Mô hình kiến trúc triển khai hệ thống Website Bán Vợt Cầu Lông Badminton Shop được quy hoạch theo chuẩn Enterprise 3 tầng (3-Tier Deployment Architecture), đảm bảo sự phân tách độc lập giữa tầng giao diện, tầng xử lý nghiệp vụ và tầng lưu trữ dữ liệu an toàn:

### 4.1. Vẽ mô hình triển khai Web Browser – Web Server – Database

![mo_hinh_trien_khai_3_tier.png](file:///d:/website%20badminton/docs/LAB2/mo_hinh_trien_khai_3_tier.png)
<p align="center"><b>Hình 4.1: mo_hinh_trien_khai_3_tier.png - Mô hình Kiến trúc Triển khai Dự án 3 Tầng (Client Web Browser - Web Server Tomcat - Database SQL Server)</b></p>

### 4.2. Chỉ rõ công nghệ ở từng lớp (Browser – Server – Database)

Cấu hình công nghệ chi tiết được định danh chính xác tại từng tầng kiến trúc:

1. **Tầng Trình Diễn (Browser - Client Tier):**
   - Thiết bị & Trình duyệt: Máy tính để bàn (PC), Laptop, Điện thoại thông minh chạy các trình duyệt web hiện đại (Google Chrome, Microsoft Edge, Safari, Firefox).
   - Công nghệ Frontend: HTML5 Semantic chuẩn cấu trúc SEO, CSS3 Modular kết hợp hệ thống lưới Bootstrap 5 Grid System tạo giao diện Responsive thích ứng đa kích thước màn hình.
   - JavaScript ES6: Module hóa mã nguồn với `cart-manager.js`, `app-error.js` cùng 143 trang giao diện `.jsp` (`client/`, `admin/`, `technician/`).
   - Tương tác bất đồng bộ: Kỹ thuật AJAX & Fetch API trao đổi JSON UTF-8 thuần không cần tải lại toàn bộ trang (lọc 100 mẫu vợt tức thì, tạo mã VietQR động, tra cứu công nợ, trợ lý AI Copilot).

2. **Tầng Ứng Dụng (Server - Application Tier):**
   - Máy chủ ứng dụng (Web Container): Apache Tomcat 10.1+ vận hành trên nền tảng Java 21 (Jakarta Servlet 6.0 / JSP 3.1 / JSTL 3.0.1).
   - Chuỗi bộ lọc an ninh (Filter Chain): 8 Filter kết hợp `XSSRequestWrapper` (9 lớp trong `com.javaweb.filter`): `EncodingFilter`, `SecurityFilter`, `CSRFFilter`, `XSSFilter`, `RateLimitFilter`, `AuthFilter` (phân quyền RBAC `Admin`/`Customer` & `/technician`), `RequestTracingFilter` và `VersionRoutingFilter`.
   - Bộ điều khiển Controllers (64 Servlets): Gồm 61 Servlet trong `com.javaweb.servlet` (26 Admin Servlets) và 3 Servlet trong `com.javaweb.controller` (`NewsServlet`, `WishlistServlet`, `WishlistsServlet`). Tiêu biểu: `LoginServlet`, `RegisterServlet`, `ProductListServlet`, `CheckoutServlet`, `CustomerDebtServlet`, `TechnicianServlet`, `InvoiceDocxExportServlet`, `AICopilotServlet`.
   - Tầng dịch vụ (Service Layer): 11 lớp Service (`PasswordUtil` dùng `PBKDF2WithHmacSHA256` 210.000 vòng lặp & salt 16 byte, `LoginSecurityManager` khóa tạm 5 phút sau 5 lần sai, `DocxInvoiceService` xuất hóa đơn `.docx` bằng `ZipOutputStream` + OpenXML, `ProvinceService` xác thực 34 đơn vị cấp tỉnh & 3.321 đơn vị cấp xã, `AICopilotService`).
   - Cơ chế kết nối JDBC: Hồ bơi kết nối `HikariCP 5.1.0` kết hợp `mssql-jdbc 13.4.0` được quản lý qua `DBConnection` và `DBConnectionPoolListener`.

3. **Tầng Dữ Liệu (Database - Data Tier):**
   - Hệ quản trị CSDL quan hệ: Microsoft SQL Server 2022 (`BadmintonShopDB`, cổng TCP/IP 1433 tiêu chuẩn; `localhost:51173` tại môi trường local).
   - Cấu trúc thực thể: 33 bảng quan hệ tiếng Việt chuẩn hóa 3NF (16 bảng cốt lõi và 17 bảng mở rộng/quản trị), kết hợp 22 Non-Clustered Index, 2 Triggers, 2 Views và 2 Stored Procedures.
   - Tầng truy cập dữ liệu (DAO Pattern): 23 lớp DAO chuyên trách thực thi câu lệnh SQL qua `PreparedStatement` ngăn chặn SQL Injection.
   - Cơ chế toàn vẹn & Transaction: ACID Transactions (`setAutoCommit(false)`) đảm bảo trừ tồn kho, cập nhật lượt voucher và ghi nhận đơn hàng đồng thời.

### 4.3. Ghi rõ luồng giao tiếp Request / Response hai chiều chi tiết

Chu trình luân chuyển dữ liệu giữa các tầng trong hệ thống diễn ra theo 6 bước chuẩn mực:
1. **Khởi tạo Request tại Client:** Khi người dùng thao tác trên trình duyệt (ví dụ: bấm nút 'Xác nhận Đặt hàng'), trình duyệt đóng gói HTTP POST Request gửi tới URL `/checkout` kèm Cookie Session ID (`JSESSIONID`) và CSRF Token.
2. **Kiểm duyệt an ninh tại Filter Chain:** Tomcat 10.1+ tiếp nhận request và đẩy qua chuỗi 8 Filter: `EncodingFilter` thiết lập UTF-8, `SecurityFilter` gắn security headers, `RateLimitFilter` kiểm tra tần suất, `CSRFFilter` xác thực token chống giả mạo, `XSSFilter` bọc `XSSRequestWrapper` làm sạch dữ liệu và `AuthFilter` kiểm tra phiên đăng nhập/quyền truy cập.
3. **Xử lý nghiệp vụ tại Servlet & Service:** Request hợp lệ được chuyển giao cho `CheckoutServlet`. Servlet kiểm tra dữ liệu đầu vào, đọc giỏ hàng và tính toán tổng tiền/voucher, chuẩn bị thông tin giao dịch VietQR hoặc COD.
4. **Tương tác CSDL qua DAO & HikariCP:** `OrderDAO.placeOrder()` mượn một kết nối từ `DBConnection` (hồ bơi `HikariCP 5.1.0`), mở ACID Transaction `conn.setAutoCommit(false)`, thực thi Atomic Stock Update, Atomic Coupon Usage Update và ghi nhận vào `DON_HANG`, `CHI_TIET_DON_HANG`, `THANH_TOAN` qua `PreparedStatement`, sau đó `commit()` và trả kết nối về pool.
5. **Đóng gói và phản hồi Response:** Servlet gắn thông tin đơn hàng vào `request.setAttribute(...)` và điều hướng sang JSP View (hoặc trả JSON UTF-8 thuần đối với AJAX/API). Tomcat kết xuất phản hồi HTTP 200 OK gửi về trình duyệt.
6. **Cập nhật giao diện:** Trình duyệt hiển thị trang xác nhận đơn hàng thành công kèm mã thanh toán VietQR (hoặc thông tin công nợ) và cập nhật trạng thái giỏ hàng.

### 4.4. Đính kèm lưu đồ (Flowchart) mô tả chu trình xử lý Request / Response

Lưu đồ dưới đây trực quan hóa từng bước di chuyển của dữ liệu từ Client qua chuỗi kiểm duyệt an ninh của Server Tomcat đến Database SQL Server và đường phản hồi View về cho người dùng:

![flowchart_luu_do_request_response.png](file:///d:/website%20badminton/docs/LAB2/flowchart_luu_do_request_response.png)
<p align="center"><b>Hình 4.2: flowchart_luu_do_request_response.png - Lưu đồ Xử lý Luồng Giao tiếp Request / Response (Flowchart)</b></p>
