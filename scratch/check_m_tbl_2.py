with open('docs/Báo Cáo/update_java1_full_sync.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for k in range(1560, min(len(lines), 1605)):
    print(f"  {k}: {lines[k].strip()}")
