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

print("=== Generating Part a and Part b for All 16 UI Screens ===")

# For each source:
# We want Part a and Part b to each be 1920 px wide and ~1000 - 1200 px high when scaled to 1920 width.
# In original coordinates:
# If target height is ~1100 px at width 1920:
# split_y_orig = int(round(1100 * (orig_w / 1920)))
# For very tall pages (like Home, Product Detail), Part a covers the top section (Header, Hero banner, primary action),
# and Part b covers the bottom section (Main grid/features down to Footer).

for fig, src in sources.items():
    im = Image.open(src)
    w, h = im.size
    
    # Calculate split point in original coordinates
    # For standard pages (H/W between 1.1 and 2.2): split at ~45% - 55%
    if fig == 31:
        # Home page (1594 x 9005):
        # Part a: Header + Hero Banner + Matchmaker + Filter (0 to ~2200 px)
        # Part b: Products grid + Features + Footer (from ~6800 to 9005 px or bottom section)
        # Wait, let's look at badmintonshop.vn_home.png:
        # 0 to 1800: Header, Hero smash banner, AI Copilot, Brands
        # 7500 to 9005: Products, Policies, Footer
        # Let's crop:
        crop_a = im.crop((0, 0, w, int(w * 0.95))) # 1594 x 1514 -> ~1920 x 1824
        # For part b: let's take the bottom part containing products + full footer
        crop_b = im.crop((0, int(h - w * 1.05), w, h))
    elif fig == 34:
        # Product Detail (2732 x 9096):
        # Part a: Product gallery, pricing, specs, action buttons (0 to 3000)
        # Part b: Stringing lab, reviews, and footer (bottom 3000)
        crop_a = im.crop((0, 0, w, int(w * 1.0)))
        crop_b = im.crop((0, int(h - w * 1.0), w, h))
    else:
        # Standard page: split right down the middle with a tiny 50px overlap for seamless continuity
        mid_y = int(h * 0.50)
        crop_a = im.crop((0, 0, w, mid_y + 40))
        crop_b = im.crop((0, mid_y - 40, w, h))
    
    # Resize both to width 1920 using LANCZOS
    wa, ha = crop_a.size
    target_ha = int(round(1920 * ha / wa))
    im_a = crop_a.resize((1920, target_ha), Image.Resampling.LANCZOS)
    
    wb, hb = crop_b.size
    target_hb = int(round(1920 * hb / wb))
    im_b = crop_b.resize((1920, target_hb), Image.Resampling.LANCZOS)
    
    fn_a = f"hinh_{fig}a_ui_part1.png"
    fn_b = f"hinh_{fig}b_ui_part2.png"
    
    pa = os.path.join(TARGET_DIR, fn_a)
    pb = os.path.join(TARGET_DIR, fn_b)
    
    im_a.save(pa, format="PNG", optimize=True)
    im_b.save(pb, format="PNG", optimize=True)
    
    word_ha = 6.10 * target_ha / 1920
    word_hb = 6.10 * target_hb / 1920
    
    print(f"Hình {fig}: Part a -> 1920x{target_ha} ({word_ha:.2f} in) | Part b -> 1920x{target_hb} ({word_hb:.2f} in)")

print("\nDone generating Part a and Part b for all 16 figures!")
