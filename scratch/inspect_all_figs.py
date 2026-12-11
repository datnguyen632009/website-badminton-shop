import os
from PIL import Image

for i in range(32, 47):
    fn = f'docs/Báo Cáo/figures/hinh_{i}_ui_'
    matches = [os.path.join('docs/Báo Cáo/figures', f) for f in os.listdir('docs/Báo Cáo/figures') if f.startswith(f'hinh_{i}_ui_') and f.endswith('.png')]
    if matches:
        im = Image.open(matches[0])
        w, h = im.size
        print(f"Hinh {i}: {os.path.basename(matches[0])} -> size={w}x{h}, H/W={h/w:.2f}")
