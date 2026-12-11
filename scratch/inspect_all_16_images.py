import os
import sys
import importlib.util
from PIL import Image

_spec_file = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs", "Báo Cáo", "ch2_ui_specs_data_6col.py"))
if os.path.exists(_spec_file):
    spec = importlib.util.spec_from_file_location("ch2_ui_specs_data_6col", _spec_file)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)

    for i, item in enumerate(m.UI_SCREENS_6COL_DATA, 1):
        path = item["img_rel"]
        if os.path.exists(path):
            im = Image.open(path)
            ratio = im.size[0] / im.size[1]
            title = item.get("title", f"Screen {i}")
            print(f"[{i:2d}] {title[:35]:35s}: {os.path.basename(path):30s} size={im.size} ratio={ratio:.2f}")
