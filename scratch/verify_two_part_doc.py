from docx import Document
import os

doc_path = 'docs/Báo Cáo/Báo Cáo JAVA1.docx'
doc = Document(doc_path)
text = " ".join(p.text for p in doc.paragraphs)
tbl_text = " ".join(c.text for tbl in doc.tables for r in tbl.rows for c in r.cells)
all_text = text + " " + tbl_text

print(f"File size: {os.path.getsize(doc_path):,} bytes")
print(f"Total paragraphs: {len(doc.paragraphs)}, Total tables: {len(doc.tables)}")

# Check student names
for name in ["Nguyễn Tiến Đạt", "Nguyễn Tấn Hưng", "Nguyễn Văn Phong"]:
    print(f"Student: {name} -> {'PASS' if name in all_text else 'FAIL'}")

# Check Chapters
for ch in ["CHƯƠNG I:", "CHƯƠNG II:", "CHƯƠNG III:", "CHƯƠNG IV:", "CHƯƠNG V:", "CHƯƠNG VI:"]:
    print(f"Chapter: {ch} -> {'PASS' if ch in text else 'FAIL'}")

# Check UI Figures in Chapter II
print("\n=== VERIFYING TWO-PART UI FIGURES (31a/b to 46a/b) ===")
total_parts_found = 0
for fig_num in range(31, 47):
    cap_a = f"Hình {fig_num}a:"
    cap_b = f"Hình {fig_num}b:"
    
    # find cap_a
    found_a = False
    for i, p in enumerate(doc.paragraphs):
        if i > 200 and cap_a in p.text:
            prev_p = doc.paragraphs[i-1]
            draws = prev_p._p.xpath('.//wp:extent')
            if draws:
                cx = int(draws[0].get('cx', 0)) / 914400
                cy = int(draws[0].get('cy', 0)) / 914400
                found_a = True
                total_parts_found += 1
                print(f"Hình {fig_num}a: {cx:.2f} x {cy:.2f} in -> PASS")
            break
    if not found_a:
        print(f"Hình {fig_num}a: NOT FOUND -> FAIL")
        
    # find cap_b
    found_b = False
    for i, p in enumerate(doc.paragraphs):
        if i > 200 and cap_b in p.text:
            prev_p = doc.paragraphs[i-1]
            draws = prev_p._p.xpath('.//wp:extent')
            if draws:
                cx = int(draws[0].get('cx', 0)) / 914400
                cy = int(draws[0].get('cy', 0)) / 914400
                found_b = True
                total_parts_found += 1
                print(f"Hình {fig_num}b: {cx:.2f} x {cy:.2f} in -> PASS")
            break
    if not found_b:
        print(f"Hình {fig_num}b: NOT FOUND -> FAIL")

print(f"\nTotal verified UI parts: {total_parts_found}/32")
