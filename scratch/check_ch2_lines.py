with open('docs/Báo Cáo/update_java1_full_sync.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'def rebuild_chapter_2_section_3' in l:
        print("Start line:", i)
        for j in range(i, min(len(lines), i+120)):
            if lines[j].startswith("def "):
                print("End line:", j, lines[j].strip())
                break
        break
