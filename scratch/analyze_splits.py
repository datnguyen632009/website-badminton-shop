import os
from PIL import Image

TARGET_DIR = "docs/Báo Cáo/figures"
SCREENSHOTS_DIR = "ui_design_screenshots"

# We have 16 screens. Let's inspect their original dimensions and calculate ideal split points.
mapping = {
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

for fig, src in mapping.items():
    im = Image.open(src)
    w, h = im.size
    print(f"Hình {fig}: size={w}x{h} (H/W={h/w:.2f})")
