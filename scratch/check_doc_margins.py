from docx import Document

doc = Document('docs/Báo Cáo/Báo Cáo JAVA1.docx')
for i, s in enumerate(doc.sections):
    pw = s.page_width.inches
    ph = s.page_height.inches
    lm = s.left_margin.inches
    rm = s.right_margin.inches
    print(f"Section {i}: page={pw:.2f}x{ph:.2f} in, margins left={lm:.2f}, right={rm:.2f}, printable={pw - lm - rm:.2f} in")
