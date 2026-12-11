import os
import zipfile
import re
from docx import Document

def verify_lab4():
    path = "docs/LAB4/Lab4.docx"
    print(f"=== VERIFYING {path} ===")
    if not os.path.exists(path):
        print(f"ERROR: {path} not found!")
        return
    size = os.path.getsize(path)
    print(f"File size: {size:,} bytes ({size / 1024 / 1024:.2f} MB)")
    
    doc = Document(path)
    text = " ".join(p.text for p in doc.paragraphs)
    for t in doc.tables:
        text += " " + " ".join(c.text for row in t.rows for c in row.cells)

    
    # Check student names
    students = ["Nguyễn Tiến Đạt", "Nguyễn Tấn Hưng", "Nguyễn Văn Phong"]
    for s in students:
        if s in text:
            print(f"  [PASS] Student name found: {s}")
        else:
            print(f"  [FAIL] Missing student name: {s}")
            
    # Check Bai 1 to Bai 5
    for b in ["BÀI 1", "BÀI 2", "BÀI 3", "BÀI 4", "BÀI 5"]:
        if b in text:
            print(f"  [PASS] Section found: {b}")
        else:
            print(f"  [FAIL] Missing section: {b}")
            
    # Check Wireframes 5.1 to 5.13
    wf_count = 0
    for i in range(1, 14):
        header_tag = f"5.{i}."
        if header_tag in text:
            wf_count += 1
    print(f"  [INFO] Found {wf_count}/13 wireframe subsections (5.1 - 5.13)")
    
    # Check images in zip
    with zipfile.ZipFile(path, 'r') as z:
        media = [name for name in z.namelist() if name.startswith('word/media/')]
        print(f"  [INFO] Total embedded images in Lab4.docx: {len(media)}")

def verify_java1():
    path = "docs/Báo Cáo/Báo Cáo JAVA1.docx"
    print(f"\n=== VERIFYING {path} ===")
    if not os.path.exists(path):
        print(f"ERROR: {path} not found!")
        return
    size = os.path.getsize(path)
    print(f"File size: {size:,} bytes ({size / 1024 / 1024:.2f} MB)")
    
    doc = Document(path)
    text = " ".join(p.text for p in doc.paragraphs)
    for t in doc.tables:
        text += " " + " ".join(c.text for row in t.rows for c in row.cells)

    
    # Check student names
    students = ["Nguyễn Tiến Đạt", "Nguyễn Tấn Hưng", "Nguyễn Văn Phong"]
    for s in students:
        if s in text:
            print(f"  [PASS] Student name found: {s}")
        else:
            print(f"  [FAIL] Missing student name: {s}")
            
    # Check chapters
    chapters = ["CHƯƠNG I:", "CHƯƠNG II:", "CHƯƠNG III:", "CHƯƠNG IV:", "CHƯƠNG V:", "CHƯƠNG VI:"]
    for c in chapters:
        if c in text:
            print(f"  [PASS] Chapter found: {c}")
        else:
            print(f"  [FAIL] Missing chapter: {c}")
            
    # Check UI screens 3.1 to 3.16
    ui_count = 0
    for i in range(1, 17):
        header_tag = f"3.{i}."
        if header_tag in text:
            ui_count += 1
    print(f"  [INFO] Found {ui_count}/16 UI screens in Chapter II.3 (3.1 - 3.16)")
    
    # Check tables count
    print(f"  [INFO] Total tables in Báo Cáo JAVA1.docx: {len(doc.tables)}")
    
    # Check embedded images
    with zipfile.ZipFile(path, 'r') as z:
        media = [name for name in z.namelist() if name.startswith('word/media/')]
        print(f"  [INFO] Total embedded images in Báo Cáo JAVA1.docx: {len(media)}")
        
        xml = z.read('word/document.xml').decode('utf-8')
        bms = re.findall(r'w:bookmarkStart[^>]+w:name="([^"]+)"', xml)
        hl_anchors = re.findall(r'w:hyperlink[^>]+w:anchor="([^"]+)"', xml)
        print(f"  [INFO] Bookmarks: {len(bms)}, Hyperlinks: {len(hl_anchors)}")
        missing = [a for a in hl_anchors if a not in bms]
        if missing:
            print(f"  [WARN] Hyperlinks missing bookmarks: {len(missing)}")
        else:
            print(f"  [PASS] 100% hyperlinks match internal bookmarks!")

if __name__ == "__main__":
    verify_lab4()
    verify_java1()
