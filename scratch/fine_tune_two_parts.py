import os
from PIL import Image

TARGET_DIR = "docs/Báo Cáo/figures"
SCREENSHOTS_DIR = "ui_design_screenshots"

sources = {
    31: "docs/Báo Cáo/figures/badmintonshop.vn_home.png",
    32: "ui_design_screenshots/hinh_32_ui_login.png",
    33: "ui_design_screenshots/hinh_33_ui_register.png",
    34: "ui_design_screenshots/hinh_34_ui_product_detail.png",
    35: "ui_design_screenshots/hinh_35_ui_compare.png",
    36: "ui_design_screenshots/hinh_36_ui_cart_checkout.png",
    37: "ui_design_screenshots/hinh_37_ui_products.png",
    38: "ui_design_screenshots/hinh_38_ui_orders_invoice.png",
    39: "ui_design_screenshots/hinh_39_ui_debt_payment.png",
    40: "ui_design_screenshots/hinh_40_ui_stringing_warranty.png",
    41: "ui_design_screenshots/hinh_41_ui_customer_hub.png",
    42: "ui_design_screenshots/hinh_42_ui_technician.png",
    43: "ui_design_screenshots/hinh_43_ui_admin_cockpit.png",
    44: "ui_design_screenshots/hinh_44_ui_admin_catalog.png",
    45: "ui_design_screenshots/hinh_45_ui_admin_orders.png",
    46: "ui_design_screenshots/hinh_46_ui_admin_users.png",
}

print("=== Fine-tuning 32 screen parts (Fast generation, ~3.8 - 4.2 inches in Word) ===")

for fig, src in sources.items():
    im = Image.open(src)
    w, h = im.size
    
    if fig == 31:
        # Home: Top hero (0..1050) and Bottom footer (7900..9005)
        crop_a = im.crop((0, 0, w, 1050))
        crop_b = im.crop((0, h - 1100, w, h))
    elif fig == 34:
        # Product detail: Top gallery/pricing/specs (0..2800) and Bottom stringing/reviews/footer (6300..9096)
        crop_a = im.crop((0, 0, w, 2800))
        crop_b = im.crop((0, h - 2800, w, h))
    elif fig in [35, 40, 42]:
        # Shorter screens: clean 50/50 split
        mid_y = int(h * 0.50)
        crop_a = im.crop((0, 0, w, mid_y + 30))
        crop_b = im.crop((0, mid_y - 30, w, h))
    else:
        # Standard screens: split at 50%
        mid_y = int(h * 0.50)
        crop_a = im.crop((0, 0, w, mid_y + 30))
        crop_b = im.crop((0, mid_y - 30, w, h))
    
    # Resize both to width 1920 with high-quality LANCZOS
    wa, ha = crop_a.size
    target_ha = int(round(1920 * ha / wa))
    # Cap height if it exceeds 1350 px to guarantee fitting on one page
    if target_ha > 1350:
        target_ha = 1350
    im_a = crop_a.resize((1920, target_ha), Image.Resampling.LANCZOS)
    
    wb, hb = crop_b.size
    target_hb = int(round(1920 * hb / wb))
    if target_hb > 1350:
        target_hb = 1350
    im_b = crop_b.resize((1920, target_hb), Image.Resampling.LANCZOS)
    
    fn_a = f"hinh_{fig}a_ui_part1.png"
    fn_b = f"hinh_{fig}b_ui_part2.png"
    
    pa = os.path.join(TARGET_DIR, fn_a)
    pb = os.path.join(TARGET_DIR, fn_b)
    
    im_a.save(pa, format="PNG")
    im_b.save(pb, format="PNG")
    
    word_ha = 6.10 * target_ha / 1920
    word_hb = 6.10 * target_hb / 1920
    
    print(f"Hình {fig}: Part a -> 1920x{target_ha} ({word_ha:.2f} in) | Part b -> 1920x{target_hb} ({word_hb:.2f} in)")

print("\nDone fine-tuning all 32 two-part images!")
