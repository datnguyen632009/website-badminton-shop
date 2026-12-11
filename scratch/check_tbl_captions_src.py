with open('docs/Báo Cáo/apply_toc_fix.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'tbl_captions' in l:
        for k in range(max(0, i-5), min(len(lines), i+20)):
            print(f"{k}: {lines[k]}", end="")
        break
