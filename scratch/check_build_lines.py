with open('docs/Báo Cáo/update_java1_full_sync.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'def build_ui_spec_table' in l:
        print("Start line:", i)
        for j in range(i+1, min(len(lines), i+60)):
            if lines[j].startswith("def "):
                print("End line:", j, lines[j].strip())
                break
        break
