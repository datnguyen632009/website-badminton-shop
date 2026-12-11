with open('docs/Báo Cáo/update_java1_full_sync.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines[:60]):
    if 'ch2_ui_specs_data' in l or 'UI_SCREENS_DATA' in l:
        print(f"Line {i}: {l.strip()}")
