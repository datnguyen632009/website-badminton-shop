import os
from PIL import Image

TARGET_FIGS = [
    "hinh_31_ui_home.png",
    "hinh_32_ui_login.png",
    "hinh_33_ui_register.png",
    "hinh_34_ui_product_detail.png",
    "hinh_35_ui_compare.png",
    "hinh_36_ui_cart_checkout.png",
    "hinh_37_ui_products.png",
    "hinh_38_ui_orders_invoice.png",
    "hinh_39_ui_debt_payment.png",
    "hinh_40_ui_stringing_warranty.png",
    "hinh_41_ui_customer_hub.png",
    "hinh_42_ui_technician.png",
    "hinh_43_ui_admin_cockpit.png",
    "hinh_44_ui_admin_catalog.png",
    "hinh_45_ui_admin_orders.png",
    "hinh_46_ui_admin_users.png",
]

base_dir = "docs/Báo Cáo/figures"
for f in TARGET_FIGS:
    p = os.path.join(base_dir, f)
    if os.path.exists(p):
        with Image.open(p) as im:
            w, h = im.size
            ratio = h / w
            print(f"{f}: {w}x{h} (ratio={ratio:.2f})")
    else:
        print(f"MISSING: {f}")
