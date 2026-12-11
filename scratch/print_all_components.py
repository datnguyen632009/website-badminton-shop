# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, r"docs\Báo Cáo")
import ch2_ui_specs_data as m

for i, s in enumerate(m.UI_SCREENS_DATA, 1):
    fig = 30 + i
    tbl = 34 + i
    print(f"\n=======================================================")
    print(f"[{i}] HÌNH {fig}: {s['title']} -> BẢNG {tbl}: {s['tbl_cap']}")
    print(f"    Giao diện: {s.get('screen_name')}")
    print(f"    Mô tả: {s.get('screen_desc')}")
    print(f"    Truy cập: {s.get('access_desc')}")
    comps = s.get("components", [])
    print(f"    Thành phần ({len(comps)} mục):")
    for c in comps:
        print(f"      * {c[0]}: [{c[1]}] -> {c[2]}")
