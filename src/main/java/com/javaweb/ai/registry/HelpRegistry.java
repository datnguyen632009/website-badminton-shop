package com.javaweb.ai.registry;

import java.util.HashMap;
import java.util.Map;

/**
 * HelpRegistry - Kho tri thức hướng dẫn tương tác từng bước chuẩn hệ thống (Interactive Guide Mode).
 * Toàn bộ quy trình, tên nút bấm, tham số và đường dẫn đều đối chiếu trực tiếp từ mã nguồn JSP/Servlet thật.
 */
public class HelpRegistry {
    private static final HelpRegistry INSTANCE = new HelpRegistry();
    private final Map<String, String> guides = new HashMap<>();

    private HelpRegistry() {
        initGuides();
    }

    public static HelpRegistry getInstance() {
        return INSTANCE;
    }

    private void initGuides() {
        // 1. Hướng dẫn đặt hàng chuẩn 8 bước
        guides.put("ORDER", "🛒 **Quy Trình Đặt Hàng Chuẩn 8 Bước Tại SMASH Badminton**:\n\n" +
                "1. **Chọn sản phẩm:** Duyệt vợt tại `/products` hoặc tìm theo tên tại `/search`, sau đó bấm vào mẫu vợt để mở trang **Chi tiết sản phẩm** (`/product/detail`).\n" +
                "2. **Chọn số lượng:** Điều chỉnh số lượng cần mua theo tồn kho hiển thị.\n" +
                "3. **Thêm vào giỏ:** Nhấn nút xanh lục **\"Thêm vào giỏ hàng\"** (hoặc bấm **\"Mua ngay\"** để chuyển thẳng tới thanh toán).\n" +
                "4. **Mở Giỏ hàng:** Nhấn biểu tượng Giỏ hàng trên thanh điều hướng hoặc truy cập `/cart`.\n" +
                "5. **Xác nhận giỏ & Voucher:** Kiểm tra danh sách sản phẩm, nhập mã giảm giá từ cơ sở dữ liệu `MA_GIAM_GIA` (nếu có), rồi bấm **\"Tiến hành thanh toán\"**.\n" +
                "6. **Điền địa chỉ 3 cấp (chuẩn 01/07/2025):** Tại trang `/checkout`, điền Họ tên, SĐT, chọn **Tỉnh/Thành phố** → **Quận/Huyện** → **Phường/Xã** (34 Tỉnh/TP, 3.321 Xã/Phường/Đặc khu), số nhà/tên đường và nhập **Mã Số Thuế (MST)** nếu cần xuất hóa đơn doanh nghiệp (nếu để trống, hệ thống lấy CCCD hợp lệ trên hồ sơ nếu có).\n" +
                "7. **Chọn thanh toán:** Chọn **COD** (kiểm tra hàng khi nhận) hoặc **Chuyển khoản VietQR** (sau khi đặt, đơn chuyển vào `/customer/debt` để quét mã VietQR xác nhận thanh toán).\n" +
                "8. **Hoàn tất:** Bấm nút **\"Xác nhận đặt hàng\"**. Hệ thống khóa phiên Idempotency Token chống trùng đơn và tạo hóa đơn điện tử tự động!");

        // 2. Hướng dẫn hủy đơn, mua lại đơn & đánh giá
        guides.put("ORDER_LIFECYCLE", "📦 **Hướng Dẫn Theo Dõi, Hủy Đơn, Mua Lại & Đánh Giá Sản Phẩm**:\n\n" +
                "1. **Xem danh sách đơn:** Truy cập `/order-history` để xem trạng thái đơn (*Chờ xác nhận → Đang xử lý → Đang giao hàng → Hoàn thành*).\n" +
                "2. **Mở chi tiết đơn:** Bấm vào đơn cần thao tác (`/order/detail`).\n" +
                "3. **Hủy đơn hàng:** Khách hàng chỉ có thể tự hủy khi đơn ở trạng thái **`Chờ xác nhận`** (chọn **Hủy đơn hàng** + nhập **Lý do hủy**, tồn kho và lượt voucher được hoàn lại tự động; nếu đã tiếp nhận/đang giao vui lòng liên hệ CSKH tại `/contact`).\n" +
                "4. **Mua lại đơn cũ:** Bấm nút **\"Mua lại đơn hàng\"** (`/cart/reorder`) để đưa nhanh toàn bộ sản phẩm của đơn vào giỏ.\n" +
                "5. **Đánh giá sản phẩm:** Sau khi nhận hàng, bạn có thể gửi đánh giá (1-5 sao & bình luận) tại `/order/detail` hoặc `/product/detail`.");

        // 2b. Hướng dẫn thanh toán COD & VietQR
        guides.put("PAYMENT", "💳 **Phương Thức Thanh Toán Chính Thức Tại SMASH Badminton**:\n\n" +
                "Hệ thống hỗ trợ minh bạch **2 phương thức thanh toán** tại `/checkout`:\n" +
                "• **Thanh toán khi nhận hàng (COD):** Khách hàng được kiểm tra ngoại quan gói bưu kiện, đúng sản phẩm nguyên hộp mới thanh toán cho nhân viên giao hàng.\n" +
                "• **Chuyển khoản VietQR (`BANKING`):** Sau khi bấm **\"Xác nhận đặt hàng\"**, đơn hàng được ghi nhận vào mục **Công Nợ Khách Hàng** (`/customer/debt`) để bạn quét mã VietQR chính xác số tiền & nội dung rồi bấm xác nhận.\n" +
                "• **Theo dõi giao dịch:** Kiểm tra trạng thái duyệt giao dịch tại `/payment-history`. *(Hiện tại website chưa tích hợp thanh toán ví MoMo, ZaloPay hay trả góp.)*");

        // 2c. Chính sách vận chuyển, miễn phí ship & đổi trả 7 ngày
        guides.put("SHIPPING", "🚚 **Chính Sách Vận Chuyển, Kiểm Hàng & Đổi Trả**:\n\n" +
                "• **Phí vận chuyển:** **Miễn phí vận chuyển** hiển thị trực tiếp trên trang thanh toán `/checkout`.\n" +
                "• **Địa chỉ giao hàng:** Chọn chuẩn 3 cấp (**34 Tỉnh/Thành phố** và **3.321 Xã/Phường/Đặc khu** theo chuẩn 01/07/2025).\n" +
                "• **Đồng kiểm COD:** Được quyền kiểm tra ngoại quan bưu kiện, đúng sản phẩm vợt nguyên hộp trước khi thanh toán.\n" +
                "• **Đổi trả 7 ngày:** Hỗ trợ đổi mới trong vòng **7 ngày** kể từ khi nhận nếu phát sinh lỗi kỹ thuật/gia công từ nhà sản xuất (thời gian kiểm định hãng 7–14 ngày làm việc).");

        // 2c. Bản đồ toàn bộ tính năng hệ thống
        guides.put("SYSTEM_MAP", "🗺️ **Bản Đồ Đầy Đủ Hệ Thống SMASH Badminton**:\n\n" +
                "• **Mua sắm & Tìm vợt:** Trang chủ `/home`, Danh mục & Bộ lọc `/products`, Tìm kiếm `/search`, Chi tiết `/product/detail`, So sánh tối đa 4 vợt `/compare`, Yêu thích `/wishlist`.\n" +
                "• **Giỏ hàng & Thanh toán:** Giỏ hàng `/cart` (áp Voucher, mua lại `/cart/reorder`) → Thanh toán `/checkout` (COD / VietQR, địa chỉ 3 cấp, MST VAT).\n" +
                "• **Đơn hàng, Công nợ & VIP:** Lịch sử đơn `/order-history`, Chi tiết `/order/detail`, Hóa đơn & Tra cứu MST `/invoice/lookup`, Công nợ & VietQR `/customer/debt`, Lịch sử thanh toán `/payment-history`, Hub VIP `/customer/dashboard`.\n" +
                "• **Dịch vụ & Bảo hành:** Đặt lịch căng cước 8.0–14.0kg `/stringing/booking`, Tra cứu bảo hành Laser `/warranty/lookup`, Yêu cầu bảo hành `/warranty/claim`, Chính sách `/warranty`.\n" +
                "• **Tài khoản & Thông tin:** Hồ sơ `/profile`, Đổi mật khẩu `/change-password`, Đăng nhập `/login`, Đăng ký `/register`, Quên mật khẩu `/forgot-password`, Tin tức `/news`, Liên hệ `/contact`, Hỗ trợ `/support`.");

        // 3. Hướng dẫn tra cứu hóa đơn & MST
        guides.put("INVOICE", "🧾 **Hướng Dẫn Tra Cứu Hóa Đơn VAT & Xuất File Word/PDF**:\n\n" +
                "1. **Truy cập cổng tra cứu:** Mở `/invoice/lookup` (menu chân trang *\"Tra Cứu Hóa Đơn & MST\"*).\n" +
                "2. **Nhập thông tin tra cứu:** Điền **Mã đơn hàng** (ví dụ: `15`) hoặc **Mã Số Thuế (MST)** cá nhân/doanh nghiệp.\n" +
                "3. **Xem hóa đơn điện tử:** Bấm **\"Tra Cứu Hóa Đơn\"** rồi mở chi tiết hóa đơn (`/order/invoice`).\n" +
                "4. **Xuất tài liệu:**\n" +
                "   • Nhấn **\"In Hóa Đơn / Xuất PDF\"** để in hoặc lưu file PDF khổ A4 chuẩn.\n" +
                "   • Nhấn **\"Tải File Word (.doc)\"** (`/order/invoice/docx` hoặc `/invoice/lookup/docx`) để tải bản Word đầy đủ chữ ký số.");

        // 4. Hướng dẫn chọn vợt
        guides.put("RACKET_SELECTION", "🏸 **Bí Quyết Chọn Vợt Cầu Lông Chính Hãng Theo Lối Chơi**:\n\n" +
                "Cửa hàng phân phối **5 thương hiệu chính hãng**: **Yonex, Victor, Li-Ning, Mizuno, Apacs**, phân theo 3 lối đánh:\n" +
                "• **Thiên Công (Power Smash):** Vợt nặng đầu, lực đập cắm sân (`/products?loaiVot=Thi%C3%AAn+c%C3%B4ng`).\n" +
                "• **Thiên Thủ & Phản Tạt (Speed / Defense):** Vợt nhẹ đầu, xoay trở nhanh (`/products?loaiVot=Thi%C3%AAn+th%E1%BB%A7`).\n" +
                "• **Cân Bằng (Toàn Diện):** Công thủ linh hoạt, dễ làm quen (`/products?loaiVot=C%C3%A2n+b%E1%BA%B1ng`).");

        // 5. Hướng dẫn mức căng cước & bảng giá
        guides.put("TENSION", "⚖️ **Hướng Dẫn Mức Căng Cước & Bảng Giá Đan Vợt BWF**:\n\n" +
                "Hệ thống hỗ trợ đặt lịch căng từ **8.0kg - 14.0kg** tại `/stringing/booking` (công căng thợ **30.000 đồng/vợt** + giá dây cước từ **120.000 đồng - 200.000 đồng** tùy loại):\n" +
                "• **Người mới chơi (< 6 tháng):** **9.0kg - 10.0kg (20 - 22 lbs)** — Mặt lưới đàn hồi trợ lực, bảo vệ cổ tay.\n" +
                "• **Phong trào khá (1 - 3 năm):** **10.5kg - 11.5kg (23 - 25 lbs)** — Cân bằng độ nảy và độ chính xác.\n" +
                "• **Bán chuyên / Chuyên nghiệp:** **12.0kg - 13.5kg (26 - 30 lbs)** — Mặt lưới đanh chắc, đòi hỏi lực cổ tay khỏe.\n" +
                "⚠️ *Bảo hành căng cước 3 ngày (72 giờ) và luôn kiểm tra mức căng tối đa (Max Tension) trên khung vợt.*");

        // 6. Hướng dẫn đặt lịch căng cước
        guides.put("STRINGING", "⚡ **Hướng Dẫn Đặt Lịch Căng Cước Chuẩn BWF Tại Cửa Hàng**:\n\n" +
                "1. Truy cập `/stringing/booking` (*Đặt Lịch Căng Cước*).\n" +
                "2. Chọn **loại cước** phù hợp (`120.000 đồng` Yonex BG65 → `200.000 đồng` Yonex Aerosonic) + **30.000 đồng** công căng thợ.\n" +
                "3. Chọn **mức căng từ 8.0kg đến 14.0kg** (hoặc chọn nhanh theo trình độ).\n" +
                "4. Nhập **Tên vợt**, **Số điện thoại** và ghi chú yêu cầu (kiểu đan 2 nút / 4 nút / Haribito). Các lỗ gen xoay méo/nứt vỡ được kỹ thuật viên **thay gen miễn phí** trước khi lên máy.\n" +
                "5. Gửi phiếu đặt lịch và theo dõi tiến độ xử lý tại `/customer/dashboard` (**bảo hành lực căng 3 ngày / 72 giờ** — đan lại dây mới 100% miễn phí nếu lỗi kỹ thuật/tụt cân bất thường).");

        // 7. Chính sách bảo hành
        guides.put("WARRANTY", "🛡️ **Chính Sách Bảo Hành Điện Tử & Đổi Trả Chính Hãng**:\n\n" +
                "• **Yonex, Li-Ning, Mizuno:** Bảo hành khung vợt chính hãng **90 ngày (3 tháng)**.\n" +
                "• **Victor, Apacs:** Bảo hành khung vợt chính hãng **60 ngày (2 tháng)**.\n" +
                "• **Dịch vụ căng cước:** Bảo hành **3 ngày (72 giờ)** cho cước mới căng nếu lỗi kỹ thuật/đứt tại mắt gen.\n" +
                "• **Đổi mới trong 7 ngày & Cam kết chính hãng:** Đổi mới nếu có lỗi vật liệu/gia công từ nhà sản xuất; đền gấp **10 lần** nếu phát hiện hàng giả.\n" +
                "• **Tra cứu & Gửi yêu cầu:** Tra cứu tại `/warranty/lookup` hoặc gửi yêu cầu bảo hành tại `/warranty/claim`.");

        // 8. Hướng dẫn tra cứu & gửi yêu cầu bảo hành điện tử
        guides.put("WARRANTY_CLAIM", "🔧 **Quy Trình Tra Cứu & Yêu Cầu Bảo Hành Điện Tử Laser FRS**:\n\n" +
                "1. **Tra cứu hiệu lực (`/warranty/lookup`):** Nhập **Số Serial Laser** trên cán/nón vợt, **Mã phiếu bảo hành (`BH...`)** hoặc **Mã đơn hàng (`DH...`)** để kiểm tra thời hạn.\n" +
                "2. **Mở biểu mẫu yêu cầu (`/warranty/claim`):** Đăng nhập tài khoản đặt mua và điền đầy đủ:\n" +
                "   • **Serial vợt** & **Mã định danh / Mã đơn hàng**\n" +
                "   • **Tên sản phẩm**, **Họ tên**, **Số điện thoại**\n" +
                "   • **Lý do / Mô tả lỗi** chi tiết.\n" +
                "3. **Thẩm định kỹ thuật:** Hồ sơ chuyển sang trạng thái *Đang xử lý*, kỹ thuật viên tiếp nhận kiểm tra và cập nhật kết quả + ngày hẹn trả trên hệ thống.");

        // 9. Hướng dẫn công nợ & lịch sử thanh toán
        guides.put("DEBT", "💳 **Hướng Dẫn Quản Lý Công Nợ & Thanh Toán VietQR**:\n\n" +
                "1. Đăng nhập tài khoản và truy cập `/customer/debt` (*Quản lý công nợ*).\n" +
                "2. Xem danh sách các đơn chưa tất toán (`Chưa thanh toán` & chưa bị hủy) và **Tổng dư nợ hiện tại**.\n" +
                "3. Chọn đơn cần thanh toán và quét mã **VietQR** để tất toán tự động.\n" +
                "4. Kiểm tra biên lai giao dịch tại `/payment-history`.");

        // 10. Hướng dẫn hạng VIP & Điểm thưởng
        guides.put("VIP", "👑 **Hệ Thống Hạng Thành Viên VIP & Điểm Thưởng SMASH Badminton**:\n\n" +
                "Kiểm tra hạng thẻ, tổng chi tiêu hoàn thành và điểm tích lũy tại **Hub Khách Hàng** (`/customer/dashboard`):\n" +
                "• **VIP Bạc (Silver):** Chi tiêu ≥ **3.000.000 đồng** hoặc ≥ **50 điểm** → Ưu đãi **5%**\n" +
                "• **VIP Vàng (Gold):** Chi tiêu ≥ **10.000.000 đồng** hoặc ≥ **200 điểm** → Ưu đãi **7%**\n" +
                "• **VIP Kim Cương (Diamond):** Chi tiêu ≥ **20.000.000 đồng** hoặc ≥ **500 điểm** → Ưu đãi **10%**");

        // 11. Hướng dẫn so sánh vợt & Wishlist
        guides.put("COMPARE", "⚖️ **Hướng Dẫn So Sánh Vợt & Danh Sách Yêu Thích**:\n\n" +
                "• **So sánh thông số (`/compare`):** Bấm nút **\"So sánh\"** trên tối đa **4 mẫu vợt** để đối chiếu song song trọng lượng, độ cứng, lối đánh và giá bán.\n" +
                "• **Lưu Yêu thích (`/wishlist`):** Nhấn biểu tượng Trái tim trên sản phẩm để lưu vào danh sách theo dõi và thêm nhanh vào giỏ hàng bất kỳ lúc nào.");

        // 12. Hướng dẫn hồ sơ cá nhân, bảo mật & giao diện
        guides.put("PROFILE", "👤 **Hướng Dẫn Quản Lý Hồ Sơ Cá Nhân & Giao Diện**:\n\n" +
                "• **Hồ sơ cá nhân (`/profile`):** Cập nhật ảnh đại diện (tối đa 20MB), tên đăng nhập, Họ tên, SĐT, CCCD, Mã Số Thuế (MST), ngày sinh và địa chỉ 3 cấp.\n" +
                "• **Đổi mật khẩu (`/change-password`):** Thay đổi mật khẩu bảo mật định kỳ cho tài khoản đã đăng nhập.\n" +
                "• **Chuyển đổi giao diện V1 / V2:** Sử dụng nút chuyển phiên bản trên thanh điều hướng (`/switch-version?v=1` Light Luxury hoặc `/switch-version?v=2` Cyber Emerald Dark).");

        // 13. Hướng dẫn đăng nhập & đăng ký & quên mật khẩu
        guides.put("LOGIN", "🔐 **Hướng Dẫn Đăng Nhập Tài Khoản SMASH Badminton**:\n\n" +
                "1. **Mở trang Đăng nhập:** Bấm nút **\"Đăng nhập\"** ở góc phải thanh điều hướng hoặc truy cập `/login`.\n" +
                "2. **Nhập thông tin:** Điền **Tên đăng nhập (hoặc Email)** và **Mật khẩu**.\n" +
                "3. **Quên mật khẩu:** Bấm *\"Quên mật khẩu?\"* (`/forgot-password`) để nhận mã xác thực qua email và đặt lại tại `/reset-password`.\n" +
                "4. **Chưa có tài khoản:** Bấm *\"Đăng ký ngay\"* (`/register`).\n\n" +
                "👉 Bấm nút bên dưới để chuyển thẳng đến trang Đăng nhập!");

        guides.put("REGISTER", "📝 **Hướng Dẫn Đăng Ký Tài Khoản Mới**:\n\n" +
                "1. Truy cập `/register` hoặc bấm **\"Đăng ký\"** trên thanh điều hướng.\n" +
                "2. Điền đầy đủ Họ tên, Tên đăng nhập, Email, Số điện thoại và Mật khẩu.\n" +
                "3. Bấm **\"Đăng Ký Tài Khoản\"** để kích hoạt mua sắm, theo dõi đơn hàng và tích lũy điểm VIP.");

        // 14. Hướng dẫn Kỹ thuật viên
        guides.put("TECHNICIAN", "🛠️ **Hướng Dẫn Bàn Làm Việc Kỹ Thuật Viên (`/technician`)**:\n\n" +
                "1. **Quản lý phiếu căng vợt:** Tiếp nhận phiếu (`TIEP_NHAN`), chuyển sang đang đan (`DANG_DAN`), cập nhật **mức căng (kg)**, **kiểu đan (`2 Nút` / `4 Nút` / `Haribito`)** và hoàn thành (`HOAN_THANH`) / trả khách (`DA_TRA_KHACH`).\n" +
                "2. **Thẩm định bảo hành:** Kiểm tra Serial/lỗi vợt, nhập **Kết quả thẩm định**, **Ngày hẹn trả** và cập nhật trạng thái xử lý.");

        // 15. Bản đồ toàn bộ module Quản trị viên (Admin)
        guides.put("ADMIN_OVERVIEW", "👑 **Hướng Dẫn Hệ Thống Quản Trị SMASH Badminton (Full Admin Modules)**:\n\n" +
                "• **Tổng quan & Tài chính:** `/admin/dashboard` (KPI tổng hợp), `/admin/financial-pnl` (Báo cáo P&L doanh thu vợt + căng cước), `/admin/export` (Xuất CSV `orders` / `users` / `revenue`), `/admin/logs` (Nhật ký hệ thống & xuất CSV).\n" +
                "• **Bán hàng & Kho:** `/admin/orders` (Duyệt & cập nhật trạng thái đơn), `/admin/payments` (Đối soát giao dịch), `/admin/invoices` (Hóa đơn VAT), `/admin/products` (CRUD vợt + upload ảnh), `/admin/categories` (5 thương hiệu), `/admin/inventory` (Cập nhật nhanh tồn kho & cảnh báo sắp hết).\n" +
                "• **Khách hàng & Marketing:** `/admin/users` (Phân quyền & khóa/mở user), `/admin/customer360` (Hồ sơ 360° theo MST/ID), `/admin/discounts` (Voucher & Flash Sale), `/admin/rewards` (Đồng bộ điểm VIP), `/admin/reviews`, `/admin/contacts`, `/admin/banners`, `/admin/news`, `/admin/wishlists`.\n" +
                "• **Dịch vụ kỹ thuật:** `/admin/stringing` (Báo giá & phân công KTV căng cước), `/admin/warranty` (Cấp & thẩm định bảo hành Laser FRS).\n" +
                "• **Vận hành & Hệ thống:** `/admin/suppliers` (Quản lý nhà cung cấp), `/admin/shifts` (Ca làm việc & chốt két POS), `/admin/system-config` (Cấu hình tham số & Kill-Switch).\n" +
                "*(Lưu ý: Route cũ `/admin/command-center` chuyển về `/admin/dashboard`; `/admin/goods-receipts` chuyển về `/admin/inventory`.)*");
    }

    public String getGuide(String key) {
        return guides.get(key != null ? key.toUpperCase() : "");
    }
}
