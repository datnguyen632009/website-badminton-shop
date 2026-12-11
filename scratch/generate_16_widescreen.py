import os
import sys
from PIL import Image

FIGURES_DIR = 'docs/Báo Cáo/figures'

# Crop definitions for each of the 16 UI screens to frame the core UI into a 2:1 widescreen canvas
UI_CROP_SPECS = [
    # 1. Home: use user's badmintonshop.vn_home.png (1594x9005), top 0..960
    {
        'num': 31,
        'src': os.path.join(FIGURES_DIR, 'badmintonshop.vn_home.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_31_ui_home.png'),
        'crop_box': (0, 0, 1594, 960),
    },
    # 2. Login: 2732x4212, crop y=0..1400
    {
        'num': 32,
        'src': os.path.join(FIGURES_DIR, 'hinh_32_ui_login.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_32_ui_login.png'),
        'crop_box': (0, 0, 2732, 1400),
    },
    # 3. Register: 2732x5366, crop y=0..1450
    {
        'num': 33,
        'src': os.path.join(FIGURES_DIR, 'hinh_33_ui_register.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_33_ui_register.png'),
        'crop_box': (0, 0, 2732, 1450),
    },
    # 4. Product Detail: 2732x9096, crop y=0..1450
    {
        'num': 34,
        'src': os.path.join(FIGURES_DIR, 'hinh_34_ui_product_detail.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_34_ui_product_detail.png'),
        'crop_box': (0, 0, 2732, 1450),
    },
    # 5. Compare: 2732x3388, crop y=0..1450
    {
        'num': 35,
        'src': os.path.join(FIGURES_DIR, 'hinh_35_ui_compare.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_35_ui_compare.png'),
        'crop_box': (0, 0, 2732, 1450),
    },
    # 6. Cart Checkout: 2732x4104, crop y=0..1400
    {
        'num': 36,
        'src': os.path.join(FIGURES_DIR, 'hinh_36_ui_cart_checkout.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_36_ui_cart_checkout.png'),
        'crop_box': (0, 0, 2732, 1400),
    },
    # 7. Products Catalog: 2732x5416, crop y=0..1400
    {
        'num': 37,
        'src': os.path.join(FIGURES_DIR, 'hinh_37_ui_products.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_37_ui_products.png'),
        'crop_box': (0, 0, 2732, 1400),
    },
    # 8. Orders & Invoice: 2732x5610, crop y=0..1400
    {
        'num': 38,
        'src': os.path.join(FIGURES_DIR, 'hinh_38_ui_orders_invoice.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_38_ui_orders_invoice.png'),
        'crop_box': (0, 0, 2732, 1400),
    },
    # 9. Debt & Payment: 2732x5294, crop y=0..1400
    {
        'num': 39,
        'src': os.path.join(FIGURES_DIR, 'hinh_39_ui_debt_payment.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_39_ui_debt_payment.png'),
        'crop_box': (0, 0, 2732, 1400),
    },
    # 10. Stringing & Warranty: 2732x3180, crop y=0..1400
    {
        'num': 40,
        'src': os.path.join(FIGURES_DIR, 'hinh_40_ui_stringing_warranty.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_40_ui_stringing_warranty.png'),
        'crop_box': (0, 0, 2732, 1400),
    },
    # 11. Customer Hub: 2732x5284, crop y=0..1400
    {
        'num': 41,
        'src': os.path.join(FIGURES_DIR, 'hinh_41_ui_customer_hub.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_41_ui_customer_hub.png'),
        'crop_box': (0, 0, 2732, 1400),
    },
    # 12. Technician: 2732x3084, crop y=0..1400
    {
        'num': 42,
        'src': os.path.join(FIGURES_DIR, 'hinh_42_ui_technician.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_42_ui_technician.png'),
        'crop_box': (0, 0, 2732, 1400),
    },
    # 13. Admin Cockpit: 2732x5900, crop y=0..1400
    {
        'num': 43,
        'src': os.path.join(FIGURES_DIR, 'hinh_43_ui_admin_cockpit.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_43_ui_admin_cockpit.png'),
        'crop_box': (0, 0, 2732, 1400),
    },
    # 14. Admin Catalog: 2732x4200, crop y=0..1400
    {
        'num': 44,
        'src': os.path.join(FIGURES_DIR, 'hinh_44_ui_admin_catalog.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_44_ui_admin_catalog.png'),
        'crop_box': (0, 0, 2732, 1400),
    },
    # 15. Admin Orders: 2732x3700, crop y=0..1400
    {
        'num': 45,
        'src': os.path.join(FIGURES_DIR, 'hinh_45_ui_admin_orders.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_45_ui_admin_orders.png'),
        'crop_box': (0, 0, 2732, 1400),
    },
    # 16. Admin Users: 2732x3816, crop y=0..1400
    {
        'num': 46,
        'src': os.path.join(FIGURES_DIR, 'hinh_46_ui_admin_users.png'),
        'dst': os.path.join(FIGURES_DIR, 'hinh_46_ui_admin_users.png'),
        'crop_box': (0, 0, 2732, 1400),
    },
]

TARGET_WIDTH = 1920
TARGET_HEIGHT = 960

os.makedirs('scratch/widescreen_preview', exist_ok=True)

for spec in UI_CROP_SPECS:
    im = Image.open(spec['src'])
    crop = im.crop(spec['crop_box'])
    resized = crop.resize((TARGET_WIDTH, TARGET_HEIGHT), Image.Resampling.LANCZOS)
    
    # Save preview
    prev_path = f"scratch/widescreen_preview/hinh_{spec['num']}_1920x960.png"
    resized.save(prev_path)
    print(f"Hinh {spec['num']}: {spec['crop_box']} -> {resized.size} ({prev_path})")

print("\nAll 16 widescreen previews generated successfully!")
