# -*- coding: utf-8 -*-
import os
import re
from PIL import Image

FIG_DIR = r"docs\Báo Cáo\figures"

print("--- Inspecting the 4 Admin Figures ---")
for num, name, kw in [
    (43, "hinh_43_ui_admin_cockpit.png", "cockpit"),
    (44, "hinh_44_ui_admin_catalog.png", "catalog"),
    (45, "hinh_45_ui_admin_orders.png", "orders"),
    (46, "hinh_46_ui_admin_users.png", "users"),
]:
    p = os.path.join(FIG_DIR, name)
    im = Image.open(p)
    print(f"\nHình {num}: {name} size={im.size}")
    
    # Check sidebar around Thanh toan (y ~ 500-650 in 2534 height, x ~ 20-350)
    # Let's crop this exact region for each
    sb_badge = im.crop((20, 480, 370, 680))
    sb_badge.save(f"scratch/_badge_{num}.png")
    
    # Also save header area (y: 0-400, x: 390-1920)
    hdr = im.crop((390, 0, 1920, 350))
    hdr.save(f"scratch/_hdr_{num}.png")
    
    # Save main table or central area (y: 350-1200, x: 390-1920)
    body = im.crop((390, 350, 1920, 1200))
    body.save(f"scratch/_body_{num}.png")
    
print("\nAll inspection crops saved successfully!")
