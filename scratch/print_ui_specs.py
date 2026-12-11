import importlib
import os
import sys

_doc_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs", "Báo Cáo"))
if _doc_dir not in sys.path:
    sys.path.insert(0, _doc_dir)

_ch2_mod = importlib.import_module("ch2_ui_specs_data")
UI_SCREENS_DATA = _ch2_mod.UI_SCREENS_DATA

for i, s in enumerate(UI_SCREENS_DATA, 1):
    name = s.get("screen_name", s["title"])
    print(f"[{i:02d}] {name}")
    print(f"     Truy cập: {s['access_desc']}")
    print(f"     Mô tả: {s['screen_desc']}")
    for c in s["components"]:
        print(f"       * {c[0]} | {c[1]} | {c[2][:60]}...")

