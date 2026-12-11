# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, r"docs\Báo Cáo")
import ch2_ui_specs_data as m

print(f"Total screens in ch2_ui_specs_data: {len(m.UI_SCREENS_DATA)}")
for i, s in enumerate(m.UI_SCREENS_DATA, 1):
    fig = 30 + i
    tbl = 34 + i
    print(f"\n--- [{i}] Hình {fig}: {s['title']} ---")
    print(f"  img_rel: {s.get('img_rel')}")
    print(f"  img_cap: {s.get('img_cap')}")
    print(f"  tbl_cap: {s.get('tbl_cap')}")
    print(f"  screen_name: {s.get('screen_name')}")
    print(f"  screen_desc: {s.get('screen_desc')}")
    print(f"  access_desc: {s.get('access_desc')}")
    comp_rows = s.get("comp_rows", [])
    print(f"  comp_rows count: {len(comp_rows)}")
    for c in comp_rows:
        print(f"    - {c[0]}: {c[1]} | {c[2][:60]}...")
