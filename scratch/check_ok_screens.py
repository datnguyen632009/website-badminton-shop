import docx

doc = docx.Document('docs/Báo Cáo/Báo Cáo JAVA1.docx')
titles = [
    "3.5. So sánh",
    "3.6. Giỏ hàng",
    "3.8. Đơn hàng",
    "3.9. Cổng công nợ",
    "3.10. Dịch vụ",
    "3.11. Trung tâm"
]

for t in titles:
    for i, p in enumerate(doc.paragraphs):
        if any(w in p.text for w in t.split()[1:]):
            # count drawings in next 5 paragraphs
            drawings = []
            for j in range(i, min(len(doc.paragraphs), i+5)):
                d = [r for r in doc.paragraphs[j].runs if 'drawing' in r._r.xml]
                if d:
                    drawings.append((j, len(d)))
            print(f"{t}: found at P[{i}], drawings={drawings}")
            break
