import os
from PIL import Image

def analyze_image_layout(path, name):
    im = Image.open(path)
    w, h = im.size
    print(f"\n=== {name}: {w}x{h} ===")
    # Find header height: usually starts with dark green/blue banner at top
    # Sample every 100px vertically
    for y in range(0, min(h, 3000), 150):
        pix = im.getpixel((w // 2, y))
        print(f"  y={y}: center_color={pix[:3]}")

analyze_image_layout('docs/Báo Cáo/figures/hinh_32_ui_login.png', '3.2 Login')
analyze_image_layout('docs/Báo Cáo/figures/hinh_33_ui_register.png', '3.3 Register')
analyze_image_layout('docs/Báo Cáo/figures/hinh_34_ui_product_detail.png', '3.4 Product Detail')
analyze_image_layout('docs/Báo Cáo/figures/hinh_35_ui_compare.png', '3.5 Compare')
