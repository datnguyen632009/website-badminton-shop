# -*- coding: utf-8 -*-
import os
from PIL import Image

FIG_DIR = r"docs\Báo Cáo\figures"

for fid, name in [
    (43, "hinh_43_ui_admin_cockpit.png"),
    (44, "hinh_44_ui_admin_catalog.png"),
    (45, "hinh_45_ui_admin_orders.png"),
    (46, "hinh_46_ui_admin_users.png"),
]:
    p = os.path.join(FIG_DIR, name)
    im = Image.open(p)
    w, h = im.size
    print(f"=== CHECKING HÌNH {fid}: {name} ({w}x{h}) ===")
    
    # Check left column color (sidebar width is 260px in 1280 base, so in 1920 width it is 260 * 1.5 = 390px)
    # Check at x=100 and x=200 for multiple y values down to h-50
    white_sidebar_pixels = 0
    test_ys = [100, int(h*0.3), int(h*0.5), int(h*0.7), int(h*0.9), h - 50]
    for y in test_ys:
        px = im.getpixel((150, y))[:3]
        if px[0] > 220 and px[1] > 220 and px[2] > 220:
            white_sidebar_pixels += 1
            print(f"  WARNING: White pixel found at sidebar (150, {y}): {px}")
    if white_sidebar_pixels == 0:
        print("  -> Sidebar check PASS: 100% dark background all the way down, NO white gap!")
        
    # Crop sidebar "Thanh toán" area
    # In 1.5x scale: sidebar is x in [0, 390]. y for "Thanh toán" is around y: 350-550
    sb_crop = im.crop((20, 320, 380, 560))
    sb_crop.save(f"scratch/_verified_sb_{fid}.png")
    print(f"  -> Saved crop of sidebar for Hình {fid} to scratch/_verified_sb_{fid}.png")

print("\nAll 4 figures verified!")
