with open('docs/Báo Cáo/update_java1_full_sync.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'm_tbl' in l:
        print(f"Line {i}: {l.strip()}")
        for k in range(i, i+15):
            print(f"  {k}: {lines[k].strip()}")
        break
