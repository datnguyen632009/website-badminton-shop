# -*- coding: utf-8 -*-
"""Kiểm tra cấu trúc trang bìa và nội dung của cả 4 tệp Lab1, Lab2, Lab3, Lab4"""
import os
import sys
from pathlib import Path
from docx import Document

labs = [
    ("LAB 1", Path("docs/LAB1/LAB1.docx")),
    ("LAB 2", Path("docs/LAB2/LAB2.docx")),
    ("LAB 3", Path("docs/LAB3/Lab3.docx")),
    ("LAB 4", Path("docs/LAB4/Lab4.docx"))
]

print("=== KIỂM TRA SỰ TỒN TẠI VÀ DUNG LƯỢNG 4 BÁO CÁO LAB ===")
for name, p in labs:
    if not p.exists():
        print(f"[FAIL] {name}: Tệp không tồn tại ({p})")
        continue
    size = p.stat().st_size
    doc = Document(str(p))
    
    # Đếm số đoạn văn, số bảng, số section
    num_paras = len(doc.paragraphs)
    num_tables = len(doc.tables)
    num_sections = len(doc.sections)
    
    # Kiểm tra trang bìa: tìm thông tin thành viên
    full_text = "\n".join(p.text for p in doc.paragraphs)
    for t in doc.tables:
        for row in t.rows:
            full_text += "\n" + " | ".join(c.text.strip() for c in row.cells)
            
    has_dat = "Nguyễn Tiến Đạt" in full_text and "TD 01666" in full_text
    has_hung = "Nguyễn Tấn Hưng" in full_text and "TD 01725" in full_text
    has_phong = "Nguyễn Văn Phong" in full_text and "TD 01722" in full_text
    has_city_date = "TP. HỒ CHÍ MINH, THÁNG 11 NĂM 2026" in full_text
    
    print(f"\n{name} ({p.name}) - Kích thước: {size:,} bytes")
    print(f"  • Số đoạn văn: {num_paras}, Số bảng: {num_tables}, Số section: {num_sections}")
    print(f"  • Nhóm trưởng Nguyễn Tiến Đạt (TD 01666): {'[OK]' if has_dat else '[FAIL]'}")
    print(f"  • Thành viên Nguyễn Tấn Hưng (TD 01725): {'[OK]' if has_hung else '[FAIL]'}")
    print(f"  • Thành viên Nguyễn Văn Phong (TD 01722): {'[OK]' if has_phong else '[FAIL]'}")
    print(f"  • Địa danh & Ngày tháng (TP. HCM, 11/2026): {'[OK]' if has_city_date else '[FAIL]'}")

print("\n=== HOÀN TẤT KIỂM TRA TOÀN DIỆN ===")
