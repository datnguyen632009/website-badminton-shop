with open('docs/Báo Cáo/update_java1_full_sync.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for j in range(724, len(lines)):
    if lines[j].startswith("def "):
        print("Next def at line:", j, lines[j].strip())
        break
