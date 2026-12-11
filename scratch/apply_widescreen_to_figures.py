import shutil
import os

FIGURES_DIR = 'docs/Báo Cáo/figures'
PREVIEW_DIR = 'scratch/widescreen_preview'

for i in range(31, 47):
    src = os.path.join(PREVIEW_DIR, f"hinh_{i}_1920x960.png")
    
    # Map to destination filename in figures:
    dst_files = [f for f in os.listdir(FIGURES_DIR) if f.startswith(f"hinh_{i}_ui_") and f.endswith(".png")]
    if dst_files:
        dst = os.path.join(FIGURES_DIR, dst_files[0])
    elif i == 31:
        dst = os.path.join(FIGURES_DIR, 'hinh_31_ui_home.png')
    else:
        print(f"Warning: no matching dst for {i}")
        continue
        
    shutil.copy2(src, dst)
    print(f"Copied {src} -> {dst}")

print("\nSuccessfully updated all 16 UI figures in docs/Báo Cáo/figures/!")
