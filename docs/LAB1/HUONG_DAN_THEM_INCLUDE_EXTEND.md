# HƯỚNG DẪN THÊM QUAN HỆ <<INCLUDE>> VÀ <<EXTEND>> TRÊN DRAW.IO
> **Áp dụng cho:** Sơ đồ 20 Use Cases của bạn trên Draw.io (diagrams.net)  
> **Dự án:** WEBSITE BÁN VỢT CẦU LÔNG BADMINTON SHOP  
> **Chuẩn UML 2.5:** Quy tắc vẽ đường nét đứt, nhãn stereotype và chiều mũi tên

---

## I. NGUYÊN TẮC CỐT LÕI (TRÁNH LỖI SAI KHI BẢO VỆ ĐỒ ÁN)

| Quan hệ | Bản chất nghiệp vụ | Kiểu đường | Chiều mũi tên (Cực kỳ quan trọng) |
| :--- | :--- | :--- | :--- |
| **`<<include>>`**<br>*(Bao hàm / Bắt buộc)* | Hành vi **bắt buộc phải xảy ra** như một phần tất yếu của Use Case chính. | **Nét đứt (Dashed line)** | Mũi tên chỉ từ **Use Case chính trỏ SANG Use Case phụ** (`Base ..> Included`). |
| **`<<extend>>`**<br>*(Mở rộng / Tùy chọn)* | Hành vi **mở rộng tùy chọn**, chỉ xảy ra khi người dùng có nhu cầu hoặc thỏa mãn điều kiện nhất định. | **Nét đứt (Dashed line)** | Mũi tên chỉ từ **Use Case mở rộng trỏ VỀ Use Case gốc** (`Extension ..> Base`). *(90% sinh viên vẽ ngược chiều mũi tên này!)* |

---

## II. DANH SÁCH 4 CẶP QUAN HỆ CẦN THÊM VÀO SƠ ĐỒ CỦA BẠN

Dựa trên đúng 20 hình Oval bạn vừa vẽ trên Draw.io, bạn thêm đúng **4 đường nét đứt** sau đây:

### 1. Cặp `<<include>>` số 1: Bắt buộc Đăng nhập khi Đặt hàng
* **Từ:** `Quản lý Giỏ hàng & Đặt hàng online`
* **Trỏ sang:** `Đăng nhập / Đăng xuất`
* **Chiều mũi tên:** `[Đặt hàng online]` ────────────────`<<include>>`───────────────► `[Đăng nhập / Đăng xuất]`
* **Ý nghĩa giải thích với Thầy:** *"Khách hàng có thể xem hàng tự do, nhưng khi tiến hành chốt đơn thanh toán thì hệ thống **bắt buộc** phải xác thực tài khoản."*

### 2. Cặp `<<include>>` số 2: Nhập kho tự động cập nhật số lượng tồn kho sản phẩm
* **Từ:** `Quản lý Kho hàng & Nhập kho Nhà cung cấp` (Cột phải)
* **Trỏ sang:** `Quản lý 100 Sản phẩm & Thông số thực chiến` (Cột phải)
* **Chiều mũi tên:** `[Nhập kho NCC]` ────────────────`<<include>>`───────────────► `[Quản lý 100 Sản phẩm]`
* **Ý nghĩa giải thích với Thầy:** *"Khi Admin tạo phiếu nhập kho vợt từ Yonex/Victor, hệ thống **bắt buộc** phải tự động cộng số lượng tồn kho và cập nhật giá vốn hàng bán (COGS)."*

---

### 3. Cặp `<<extend>>` số 1: Xuất hóa đơn DOCX là tính năng mở rộng khi đặt hàng
* **Từ:** `Theo dõi đơn hàng & Xuất hóa đơn DOCX`
* **Trỏ VỀ:** `Quản lý Giỏ hàng & Đặt hàng online`
* **Chiều mũi tên (Trỏ ngược về):** `[Xuất hóa đơn DOCX]` ────────────────`<<extend>>`───────────────► `[Đặt hàng online]`
* **Ý nghĩa giải thích với Thầy:** *"Sau khi đặt hàng thành công, việc xuất hóa đơn điện tử DOCX chuẩn FRS là một tính năng **mở rộng tùy chọn** theo nhu cầu của khách hàng hoặc kế toán, không bắt buộc mọi đơn hàng đều phải in hóa đơn đỏ."*

### 4. Cặp `<<extend>>` số 2: Khiếu nại bảo hành mở rộng từ việc Tra cứu nón vợt
* **Từ:** `Đánh giá sản phẩm & Gửi khiếu nại bảo hành trực tuyến`
* **Trỏ VỀ:** `Tra cứu bảo hành Laser & Xem chính sách`
* **Chiều mũi tên (Trỏ ngược về):** `[Gửi khiếu nại bảo hành]` ────────────────`<<extend>>`───────────────► `[Tra cứu bảo hành Laser]`
* **Ý nghĩa giải thích với Thầy:** *"Khách hàng tra cứu mã laser nón vợt công khai; nếu phát hiện vợt bị nứt gãy và còn hạn thì có thể **tùy chọn mở rộng** sang thao tác gửi ảnh khiếu nại bảo hành trực tuyến."*

---

## III. HƯỚNG DẪN THAO TÁC TỪNG BƯỚC TRÊN GIAO DIỆN DRAW.IO

1. **Vẽ đường nối:**
   - Di chuột vào cạnh của hình Oval thứ nhất để xuất hiện dấu chấm tròn màu xanh.
   - Nhấn giữ chuột trái và kéo sang hình Oval thứ hai.
2. **Đổi sang Nét đứt (Dashed Line):**
   - Bấm chọn vào đường vừa vẽ.
   - Nhìn sang bảng công cụ bên phải (tab **Style**):
   - Tại mục kiểu đường (bên dưới chữ Line), bấm chọn kiểu **Dashed** (đường gạch gạch nét đứt).
3. **Đổi kiểu mũi tên:**
   - Tại mục đầu mũi tên kết thúc, chọn mũi tên nhọn tiêu chuẩn.
4. **Ghi chữ `<<include>>` hoặc `<<extend>>`:**
   - Nhấp đúp chuột (Double click) vào giữa đường nối.
   - Gõ đúng chữ: `<<include>>` hoặc `<<extend>>`.
   - Bạn có thể nhấn giữ nhãn chữ để kéo đặt ở vị trí thoáng mắt, không bị đè lên các hình oval khác.

---

## IV. LƯU Ý SỬA LỖI NHỎ TRÊN HÌNH DRAW.IO CỦA BẠN (ĐỂ ĐẠT 10 ĐIỂM)
1. **Lỗi trùng hình oval ở cột bên phải:**
   - Trong ảnh của bạn, ở cột bên phải đang có **2 hình** cùng ghi chữ: `Quản lý & Cập nhật Trạng thái Đơn hàng`.
   - **Cách sửa:** Bạn xóa bớt 1 hình hoặc đổi tên hình to thành: `UC20: Giám sát Cockpit & Nhật ký Kiểm toán` (chức năng quản trị an ninh của Admin).
2. **Sửa chữ Guest ở bên trái:**
   - Hình người que trên cùng bên trái của bạn đang gõ thiếu chữ `t` (`Gues`). Bạn nhấp đúp vào sửa lại thành: `Khách vãng lai (Guest)` cho thật chuẩn chỉ nhé!

