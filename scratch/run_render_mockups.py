import importlib
import os
import sys

_doc_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs", "Báo Cáo"))
if _doc_dir not in sys.path:
    sys.path.insert(0, _doc_dir)

_render_mod = importlib.import_module("render_ch2_ch3_visuals")
render_ui_mockups = getattr(_render_mod, "render_ui_mockups")

if __name__ == "__main__":
    print("Starting render_ui_mockups...")
    render_ui_mockups()
    print("Completed render_ui_mockups!")
