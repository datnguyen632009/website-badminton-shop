import importlib.util
import os

spec = importlib.util.spec_from_file_location(
    "ch2_ui_specs_data",
    os.path.abspath("docs/Báo Cáo/ch2_ui_specs_data.py")
)
ch2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ch2)

for i, item in enumerate(ch2.UI_SCREENS_DATA, 1):
    print(f"[{item['sec']}] {item['title']}")
    print(f"    img_rel: {item['img_rel']}")
