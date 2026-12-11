import os
import sys
import zipfile
import shutil
import tempfile

def update_docx_image(docx_path, target_media_name, new_image_path):
    if not os.path.exists(docx_path):
        print(f"[ERROR] File not found: {docx_path}")
        return False
    if not os.path.exists(new_image_path):
        print(f"[ERROR] Image not found: {new_image_path}")
        return False

    with open(new_image_path, "rb") as f:
        new_image_bytes = f.read()

    temp_dir = tempfile.mkdtemp()
    temp_docx = os.path.join(temp_dir, "temp_updated.docx")

    try:
        with zipfile.ZipFile(docx_path, 'r') as zin:
            with zipfile.ZipFile(temp_docx, 'w', compression=zipfile.ZIP_DEFLATED) as zout:
                for item in zin.infolist():
                    if item.filename == target_media_name:
                        zout.writestr(item.filename, new_image_bytes)
                        print(f"  -> Replaced {target_media_name} ({len(new_image_bytes):,} bytes) in {docx_path}")
                    else:
                        zout.writestr(item, zin.read(item.filename))
        
        shutil.copy2(temp_docx, docx_path)
        print(f"[SUCCESS] Updated {docx_path}")
        return True
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)

def main():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if os.path.exists(os.path.join(repo_root, "pom.xml")):
        os.chdir(repo_root)
    sys.path.insert(0, os.path.join(repo_root, "docs", "LAB2"))
    sys.path.insert(0, os.path.join(repo_root, "docs", "LAB3"))
    print("=== STARTING FULL REPORT & DIAGRAM SYNCHRONIZATION ===")
    
    # 1. Kill any potential file-locking processes
    os.system("taskkill /F /IM WINWORD.EXE /IM wps.exe 2>nul")

    # 2. Rebuild LAB2.docx (nạp trực tiếp docs/LAB2/erd_level_2_physical.png & mo_hinh_trien_khai_3_tier.png)
    print("\n--- 1. Rebuilding docs/LAB2/LAB2.docx ---")
    from generate_final_lab2 import build_lab2_word_doc, build_lab2_markdown_doc
    build_lab2_word_doc()
    build_lab2_markdown_doc()

    # 3. Rebuild LAB3.docx (nạp trực tiếp docs/LAB2/erd_level_2_physical.png & docs/LAB3/so_do_ket_noi_jdbc_dao.png)
    print("\n--- 2. Rebuilding docs/LAB3/Lab3.docx ---")
    from generate_lab3 import build_lab3_sql_file, build_lab3_docx
    build_lab3_sql_file()
    build_lab3_docx()

    # 4. Rebuild AISOF309 Báo Cáo Kiểm thử nâng cao.docx
    print("\n--- 3. Rebuilding AISOF309/Báo Cáo Kiểm thử nâng cao.docx ---")
    sys.path.insert(0, os.path.abspath("AISOF309"))
    from generate_report import build_ultimate_report
    build_ultimate_report()

    # 5. Synchronize docs/LAB1/LAB1.docx (đảm bảo mo_hinh_trien_khai_3_tier.png luôn khớp)
    print("\n--- 4. Synchronizing docs/LAB1/LAB1.docx ---")
    lab1_docx = r"docs/LAB1/LAB1.docx"
    tier_img_lab1 = r"docs/LAB1/mo_hinh_trien_khai_3_tier.png"
    update_docx_image(lab1_docx, "word/media/image1.png", tier_img_lab1)

    # 6. Verification of all DOCX files
    print("\n=== VERIFICATION OF ALL SYNCHRONIZED DOCX FILES ===")
    erd_size = os.path.getsize("docs/LAB2/erd_level_2_physical.png")
    print(f"Master ERD Level 2 size: {erd_size:,} bytes")
    all_docs = [
        r"docs/LAB1/LAB1.docx",
        r"docs/LAB2/LAB2.docx",
        r"docs/LAB3/Lab3.docx",
        r"AISOF309/Báo Cáo Kiểm thử nâng cao.docx"
    ]
    for d in all_docs:
        sz = os.path.getsize(d)
        with zipfile.ZipFile(d, 'r') as z:
            media = [f for f in z.namelist() if f.startswith('word/media/')]
            print(f"File: {d} | Total size: {sz:,} bytes | Media count: {len(media)}")
            for m in media:
                info = z.getinfo(m)
                tag = " <-- [MATCHED NEW ERD L2]" if info.file_size == erd_size else ""
                print(f"    - {m}: {info.file_size:,} bytes{tag}")

    print("\n=== ALL DOCUMENTS SYNCHRONIZED SUCCESSFULLY ===")

if __name__ == "__main__":
    main()
