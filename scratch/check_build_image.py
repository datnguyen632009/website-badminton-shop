with open('docs/Báo Cáo/update_java1_full_sync.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'def build_image_and_caption' in l:
        for k in range(i, i+30):
            print(f"{k}: {lines[k]}", end="")
        break
