import importlib.util
from PIL import Image

spec = importlib.util.spec_from_file_location("ch2_ui_specs_data", r"docs/Báo Cáo/ch2_ui_specs_data.py")
ch2_data = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ch2_data)

UI_SCREENS = ch2_data.UI_SCREENS_DATA
print(f"Total UI screens defined: {len(UI_SCREENS)}")
all_ok = True
for idx, item in enumerate(UI_SCREENS, 31):
    img_path = item['img_rel']
    try:
        im = Image.open(img_path)
        w, h = im.size
        ratio = w / h
        status = "OK" if (w == 1920 and h == 960) else f"MISMATCH ({w}x{h})"
        print(f"Hình {idx}: {img_path} -> {status} (ratio {ratio:.2f}:1)")
        if w != 1920 or h != 960:
            all_ok = False
    except Exception as e:
        print(f"Hình {idx}: {img_path} -> ERROR: {e}")
        all_ok = False

print("\nALL 16 SCREENS 1920x960?", all_ok)
