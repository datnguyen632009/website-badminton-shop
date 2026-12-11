# -*- coding: utf-8 -*-
import os
import shutil
import urllib.request
import re

REPO_ROOT = os.path.abspath(r"d:\website badminton")
SRC_IMG = os.path.join(REPO_ROOT, "src", "main", "webapp", "assets", "img")
TARGET_IMG = os.path.join(REPO_ROOT, "target", "Java_web_mvc-1.0-SNAPSHOT", "assets", "img")

# Source template image
template_img = os.path.join(SRC_IMG, "default-racket.png")
if not os.path.exists(template_img):
    template_img = os.path.join(SRC_IMG, "Vợt Cầu Lông Apacs", "SP1_Apacs Z Ziggler.png")

print(f"Using template image: {template_img}")

# Fetch all products from /products
html = urllib.request.urlopen("http://localhost:8080/badmintonshop.vn/products").read().decode('utf-8', errors='ignore')
matches = re.findall(r'href=["\'][^"\']*product[/-]detail\?id=(\d+)["\'][^>]*>([^<]+)<', html)

brand_map = {
    "yonex": "Vợt Cầu Lông Yonex",
    "victor": "Vợt Cầu Lông Victor",
    "li-ning": "Vợt Cầu Lông Li-Ning",
    "lining": "Vợt Cầu Lông Li-Ning",
    "mizuno": "Vợt Cầu Lông Mizuno",
    "apacs": "Vợt Cầu Lông Apacs",
}

seen_ids = set()
count = 0
for pid_str, name in matches:
    name_clean = name.strip()
    if not name_clean or pid_str in seen_ids:
        continue
    seen_ids.add(pid_str)
    
    # Determine brand folder
    name_lower = name_clean.lower()
    folder_name = "Vợt Cầu Lông Yonex" # default
    for b_key, b_folder in brand_map.items():
        if b_key in name_lower:
            folder_name = b_folder
            break
            
    # File name format: SP{id}_{name}.png
    # Clean filename of illegal chars
    safe_name = re.sub(r'[\\/*?:"<>|]', "", name_clean)
    fname = f"SP{pid_str}_{safe_name}.png"
    
    for base in [SRC_IMG, TARGET_IMG]:
        if os.path.exists(base):
            dest_dir = os.path.join(base, folder_name)
            os.makedirs(dest_dir, exist_ok=True)
            dest_file = os.path.join(dest_dir, fname)
            if not os.path.exists(dest_file):
                shutil.copyfile(template_img, dest_file)
                count += 1

print(f"Successfully populated {count} racket image files across brands!")
