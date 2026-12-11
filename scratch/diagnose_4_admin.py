# -*- coding: utf-8 -*-
import os
import re
from PIL import Image

FIG_DIR = r"docs\Báo Cáo\figures"

for num, name in [
    (43, "hinh_43_ui_admin_cockpit.png"),
    (44, "hinh_44_ui_admin_catalog.png"),
    (45, "hinh_45_ui_admin_orders.png"),
    (46, "hinh_46_ui_admin_users.png")
]:
    p = os.path.join(FIG_DIR, name)
    im = Image.open(p)
    w, h = im.size
    print(f"=== {num}: {name} (size {w}x{h}) ===")
    # Check sidebar color at x=100
    sb_colors = [im.getpixel((100, y))[:3] for y in [200, 500, 800, 1100, 1500]]
    # Check main content area at x=1000
    main_colors = [im.getpixel((1000, y))[:3] for y in [200, 500, 800, 1100, 1500]]
    print(f"  Sidebar at x=100: {sb_colors}")
    print(f"  Main at x=1000: {main_colors}")
