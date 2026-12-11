from PIL import Image

img_home = Image.open(r"docs/Báo Cáo/figures/hinh_31_ui_home.png")
print("hinh_31_ui_home.png size:", img_home.size)

img_raw = Image.open(r"docs/Báo Cáo/figures/badmintonshop.vn_home.png")
print("badmintonshop.vn_home.png size:", img_raw.size)

# The user asked:
# "hãy xem ảnh badmintonshop.vn_home.png cho mình tư chụp nó khớp 100% ảnh giao diện trên hệ thống rồi đó mà hãy cho kích thước của ảnh badmintonshop.vn_home.png cho chiều rộng rộng hơn 1 tý và chiều cao ko có cao quá mà hãu chỉnh cho chuẩn theo kích thước 1 tý và ảnh badmintonshop.vn_home.png thay thế hình 3.1.Trang chủ & Khám phá AI Matchmaker đúng ảnh badmintonshop.vn_home.png , hãy phóng to kích thước thêm 1 tý để cho ảnh trong file ko bị tách mờ"
# "và tất cả các ảnh chụp rõ ràng và chỉnh kích thước cho nó đẹp và chiều rộng ko nên dài quá hãy chỉnh toàn bộ hình ảnh thiết kế giao diện thấy rõ ràng giống mẫu ảnh trên kích thước ví dụ 1920 x 960 nếu ảnh có chiều rộng to quá thì giãn ra cho nó đẹp và kích thước đẹp"
