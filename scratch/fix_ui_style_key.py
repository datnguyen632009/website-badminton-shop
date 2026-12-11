with open('docs/Báo Cáo/update_java1_full_sync.py', 'r', encoding='utf-8') as f:
    code = f.read()

code = code.replace('item["ui_design"]', 'item.get("ui_style", item.get("ui_design", ""))')

with open('docs/Báo Cáo/update_java1_full_sync.py', 'w', encoding='utf-8') as f:
    f.write(code)

print("[OK] Fixed ui_style key in update_java1_full_sync.py")
