import importlib
import os
import sys
from docx import Document

_doc_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs", "Báo Cáo"))
if _doc_dir not in sys.path:
    sys.path.insert(0, _doc_dir)

_ch2_mod = importlib.import_module("ch2_ui_specs_data")
UI_SCREENS_DATA = getattr(_ch2_mod, "UI_SCREENS_DATA")

doc_path = os.path.join(_doc_dir, "Báo Cáo JAVA1.docx")
doc = Document(doc_path)
doc_text = [p.text.strip() for p in doc.paragraphs]

all_found = True
for idx, item in enumerate(UI_SCREENS_DATA, 1):
    found = any(item['title'] in t for t in doc_text)
    status = "PASS" if found else "FAIL"
    print(f"[{status}] 3.{idx}. {item['title']}")
    if not found:
        all_found = False

print(f"\nAll 16 UI screen titles found in doc: {all_found}")

# Also check for figures Hinh 31 to 46
fig_found = 0
for i in range(31, 47):
    cap = f"Hình {i}:"
    found = any(cap in t for t in doc_text)
    if found:
        fig_found += 1
print(f"Figures Hinh 31 to 46 found: {fig_found}/16")

# Also check for tables Bang 35 to 50
tbl_found = 0
for i in range(35, 51):
    cap = f"Bảng {i}:"
    found = any(cap in t for t in doc_text)
    if found:
        tbl_found += 1
print(f"Tables Bang 35 to 50 found: {tbl_found}/16")
