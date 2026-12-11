# -*- coding: utf-8 -*-
import os

img_dir = os.path.abspath(r"src\main\webapp\assets\img")
for root, dirs, files in os.walk(img_dir):
    rel = os.path.relpath(root, img_dir)
    img_files = [f for f in files if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))]
    if img_files:
        print(f"Folder [{rel}]: {len(img_files)} images, e.g. {img_files[:3]}")
