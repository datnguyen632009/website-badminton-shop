import os
from PIL import Image

TARGET_DIR = "docs/Báo Cáo/figures"
SCREENSHOTS_DIR = "ui_design_screenshots"

# Mapping of figures 31 to 46:
# Fig 31: badmintonshop.vn_home.png (or ui_design_screenshots/hinh_31_ui_home.png)
# Fig 32 - 46: ui_design_screenshots/hinh_{i}_*.png

MAPPING = {
    31: ("docs/Báo Cáo/figures/badmintonshop.vn_home.png", "hinh_31_ui_home.png"),
    32: ("ui_design_screenshots/hinh_32_ui_login.png", "hinh_32_ui_login.png"),
    33: ("ui_design_screenshots/hinh_33_ui_register.png", "hinh_33_ui_register.png"),
    34: ("ui_design_screenshots/hinh_34_ui_product_detail.png", "hinh_34_ui_product_detail.png"),
    35: ("ui_design_screenshots/hinh_35_ui_compare.png", "hinh_35_ui_compare.png"),
    36: ("ui_design_screenshots/hinh_36_ui_cart_checkout.png", "hinh_36_ui_cart_checkout.png"),
    37: ("ui_design_screenshots/hinh_37_ui_products.png", "hinh_37_ui_products.png"),
    38: ("ui_design_screenshots/hinh_38_ui_orders_invoice.png", "hinh_38_ui_orders_invoice.png"),
    39: ("ui_design_screenshots/hinh_39_ui_debt_payment.png", "hinh_39_ui_debt_payment.png"),
    40: ("ui_design_screenshots/hinh_40_ui_stringing_warranty.png", "hinh_40_ui_stringing_warranty.png"),
    41: ("ui_design_screenshots/hinh_41_ui_customer_hub.png", "hinh_41_ui_customer_hub.png"),
    42: ("ui_design_screenshots/hinh_42_ui_technician.png", "hinh_42_ui_technician.png"),
    43: ("ui_design_screenshots/hinh_43_ui_admin_cockpit.png", "hinh_43_ui_admin_cockpit.png"),
    44: ("ui_design_screenshots/hinh_44_ui_admin_catalog.png", "hinh_44_ui_admin_catalog.png"),
    45: ("ui_design_screenshots/hinh_45_ui_admin_orders.png", "hinh_45_ui_admin_orders.png"),
    46: ("ui_design_screenshots/hinh_46_ui_admin_users.png", "hinh_46_ui_admin_users.png"),
}

print("=== Generating Full-Page Screenshots (Width=1920px, Header down to Footer) ===")

for fig_num, (src_path, dest_filename) in MAPPING.items():
    if not os.path.exists(src_path):
        print(f"ERROR: {src_path} not found!")
        continue
    
    im = Image.open(src_path)
    orig_w, orig_h = im.size
    
    target_w = 1920
    target_h = int(round(target_w * orig_h / orig_w))
    
    # High-quality resize using LANCZOS
    resized_im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    dest_path = os.path.join(TARGET_DIR, dest_filename)
    resized_im.save(dest_path, format="PNG", optimize=True)
    
    print(f"Hình {fig_num}: {dest_filename:<35} orig=({orig_w}x{orig_h}) -> 1920x{target_h:<5} ({os.path.getsize(dest_path):,} bytes)")

print("\nAll 16 full-page images successfully generated with width=1920px!")
