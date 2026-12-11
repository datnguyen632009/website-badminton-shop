import os
from PIL import Image

fig_dir = r"docs/Báo Cáo/figures"
for idx in range(31, 47):
    # Find matching file
    files = [f for f in os.listdir(fig_dir) if f.startswith(f"hinh_{idx}_")]
    if files:
        f = files[0]
        p = os.path.join(fig_dir, f)
        im = Image.open(p)
        ratio = im.size[0] / im.size[1]
        print(f"Hình {idx}: {f:30s} {im.size} (aspect: {ratio:.2f})")
    else:
        print(f"Hình {idx}: NOT FOUND")
