with open('docs/Báo Cáo/apply_toc_fix.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'idx_tbl' in l and 'idx_terms' in l:
        for k in range(i, min(len(lines), i+35)):
            print(f"{k}: {lines[k]}", end="")
        break
