with open('docs/Báo Cáo/apply_toc_fix.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'TBL_JSON' in l and i > 25:
        for k in range(max(0, i-2), min(len(lines), i+15)):
            print(f"{k}: {lines[k]}", end="")
        break
