import re

with open('docs/Báo Cáo/update_java1_full_sync.py', 'r', encoding='utf-8') as f:
    text = f.read()

m = re.search(r'def rebuild_chapter_3\(doc\):.*?(?=\ndef rebuild_chapter_4)', text, re.DOTALL)
if m:
    ch3_code = m.group(0)
    print("Length of rebuild_chapter_3:", len(ch3_code))
    # print all subblocks added
    headings = re.findall(r'add_ch3_subblock\(\s*\"([^\"]+)\"', ch3_code)
    print("Headings in Chapter 3:")
    for h in headings:
        print("  -", h)
else:
    print("Not found rebuild_chapter_3")
