import os
from PIL import Image

wf_dir = "docs/LAB4/wireframes"
if os.path.exists(wf_dir):
    files = sorted(os.listdir(wf_dir))
    print(f"Total files in {wf_dir}: {len(files)}")
    for f in files:
        if f.endswith(".png"):
            p = os.path.join(wf_dir, f)
            with Image.open(p) as im:
                print(f"  {f}: {im.size[0]}x{im.size[1]} ({os.path.getsize(p):,} bytes)")
else:
    print(f"Directory {wf_dir} does not exist!")
