from docx import Document

doc = Document(r"docs/Báo Cáo/Báo Cáo JAVA1.docx")

print("=== CHECKING ALL 16 UI FIGURES IN CHƯƠNG II (P > 200) ===")
found_count = 0
for fig_num in range(31, 47):
    cap_text = f"Hình {fig_num}:"
    for i, p in enumerate(doc.paragraphs):
        if i > 200 and cap_text in p.text:
            found_count += 1
            prev_p = doc.paragraphs[i-1]
            draws = prev_p._p.xpath('.//wp:extent')
            if draws:
                cx = int(draws[0].get('cx', 0)) / 914400
                cy = int(draws[0].get('cy', 0)) / 914400
                print(f"{cap_text} at P[{i}]: Drawing={cx:.2f} x {cy:.2f} in | Ratio={cx/cy:.2f}:1 -> PASS")
            else:
                print(f"{cap_text} at P[{i}]: NO DRAWING IN P[{i-1}] -> FAIL")
            break

print(f"\nTotal verified UI figures in Chapter II: {found_count}/16")
