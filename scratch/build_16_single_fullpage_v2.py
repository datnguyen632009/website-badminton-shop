import os
from PIL import Image

TARGET_DIR = "docs/Báo Cáo/figures"
SCREENSHOTS_DIR = "ui_design_screenshots"
os.makedirs(TARGET_DIR, exist_ok=True)

print("=== Generating 16 Perfect Single Full-Page Mockup Images with Full System Footer ===")

# 1. HÌNH 31: Trang chủ & Khám phá AI Matchmaker
# Ghép Header + Hero Banner + Lưới Sản Phẩm Nổi Bật + TOÀN BỘ FOOTER CHUẨN (4 Badges + 5 Cột + Thanh toán + Vận chuyển + Copyright)
im_home_raw = Image.open("docs/Báo Cáo/figures/badmintonshop.vn_home.png")
w_h, h_h = im_home_raw.size

h1 = im_home_raw.crop((0, 0, w_h, 440))      # Header & Search & Menu
h2 = im_home_raw.crop((0, 440, w_h, 860))    # Hero Banner Smash
h3 = im_home_raw.crop((0, 2540, w_h, 3140))  # Trending Products Grid
h4 = im_home_raw.crop((0, 7760, w_h, 9005))  # Full System Footer (1245 px)

tot_h_home = h1.size[1] + h2.size[1] + h3.size[1] + h4.size[1]
comb_home = Image.new("RGB", (w_h, tot_h_home))
curr_y = 0
for s in [h1, h2, h3, h4]:
    comb_home.paste(s, (0, curr_y))
    curr_y += s.size[1]

final_h31 = comb_home.resize((1920, int(round(1920 * tot_h_home / w_h))), Image.Resampling.LANCZOS)
final_h31.save(os.path.join(TARGET_DIR, "hinh_31_ui_home.png"))
print(f"Hình 31: hinh_31_ui_home.png -> {final_h31.size} (Full Footer OK)")

# 2. HÌNH 33: Biểu mẫu Đăng ký tài khoản (Độ tuổi >= 18 & Đồng bộ MST/CCCD)
# Chụp trọn vẹn 100% phần khởi tạo tài khoản (Họ tên, SĐT, Email, DOB 18+, CCCD/MST, Mật khẩu, Tỉnh 34, Điều khoản, Nút Đăng ký) + Full Footer
im_reg_raw = Image.open(os.path.join(SCREENSHOTS_DIR, "hinh_33_ui_register.png"))
w_r, h_r = im_reg_raw.size

reg_top = im_reg_raw.crop((0, 0, w_r, 3320))   # Toàn bộ biểu mẫu khởi tạo tài khoản & nút submit
reg_bot = im_reg_raw.crop((0, h_r - 1820, w_r, h_r)) # Full Footer đồng bộ

tot_h_reg = reg_top.size[1] + reg_bot.size[1]
comb_reg = Image.new("RGB", (w_r, tot_h_reg))
comb_reg.paste(reg_top, (0, 0))
comb_reg.paste(reg_bot, (0, reg_top.size[1]))

final_h33 = comb_reg.resize((1920, int(round(1920 * tot_h_reg / w_r))), Image.Resampling.LANCZOS)
final_h33.save(os.path.join(TARGET_DIR, "hinh_33_ui_register.png"))
print(f"Hình 33: hinh_33_ui_register.png -> {final_h33.size} (Full Form + Full Footer OK)")

# 3. CÁC HÌNH KHÁCH HÀNG KHÁC: Đồng bộ toàn bộ Footer chuẩn (1820 px đáy)
customer_screens = {
    32: ("hinh_32_ui_login.png", 2390),
    34: ("hinh_34_ui_product_detail.png", 2450),
    35: ("hinh_35_ui_compare.png", None), # Natural fit
    36: ("hinh_36_ui_cart_checkout.png", 2280),
    37: ("hinh_37_ui_products.png", 2600),
    38: ("hinh_38_ui_orders_invoice.png", 2600),
    39: ("hinh_39_ui_debt_payment.png", 2600),
    40: ("hinh_40_ui_stringing_warranty.png", None), # Natural fit
    41: ("hinh_41_ui_customer_hub.png", 2600),
}

for fig, (fn, top_cutoff) in customer_screens.items():
    src_path = os.path.join(SCREENSHOTS_DIR, fn)
    if not os.path.exists(src_path):
        continue
    im = Image.open(src_path)
    w, h = im.size
    
    if top_cutoff is None or (h / w <= 1.45):
        # Natural fit
        target_w = 1920
        target_h = int(round(target_w * h / w))
        res_im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    else:
        top_crop = im.crop((0, 0, w, top_cutoff))
        bot_crop = im.crop((0, h - 1820, w, h)) # 100% full footer
        
        comb = Image.new("RGB", (w, top_crop.size[1] + bot_crop.size[1]))
        comb.paste(top_crop, (0, 0))
        comb.paste(bot_crop, (0, top_crop.size[1]))
        
        target_w = 1920
        target_h = int(round(target_w * comb.size[1] / w))
        res_im = comb.resize((target_w, target_h), Image.Resampling.LANCZOS)
        
    out_path = os.path.join(TARGET_DIR, fn)
    res_im.save(out_path)
    print(f"Hình {fig}: {fn} -> {res_im.size} (Full Footer Synchronized)")

# 4. ADMIN & TECHNICIAN SCREENS (42, 43, 44, 45, 46)
admin_screens = {
    42: "hinh_42_ui_technician.png",
    43: "hinh_43_ui_admin_cockpit.png",
    44: "hinh_44_ui_admin_catalog.png",
    45: "hinh_45_ui_admin_orders.png",
    46: "hinh_46_ui_admin_users.png",
}

for fig, fn in admin_screens.items():
    src_path = os.path.join(SCREENSHOTS_DIR, fn)
    if not os.path.exists(src_path):
        continue
    im = Image.open(src_path)
    w, h = im.size
    current_hw = h / w
    
    if current_hw <= 1.45:
        target_w = 1920
        target_h = int(round(target_w * current_hw))
        res_im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    else:
        top_h = int(w * 0.78)
        bot_h = int(w * 0.45)
        top_crop = im.crop((0, 0, w, top_h))
        bot_crop = im.crop((0, h - bot_h, w, h))
        comb = Image.new("RGB", (w, top_h + bot_h))
        comb.paste(top_crop, (0, 0))
        comb.paste(bot_crop, (0, top_h))
        target_w = 1920
        target_h = int(round(target_w * comb.size[1] / w))
        res_im = comb.resize((target_w, target_h), Image.Resampling.LANCZOS)
        
    out_path = os.path.join(TARGET_DIR, fn)
    res_im.save(out_path)
    print(f"Hình {fig}: {fn} -> {res_im.size} (Admin/Tech OK)")

print("=== All 16 Figures Regenerated with 100% Full Footer and Complete Register Form! ===")
