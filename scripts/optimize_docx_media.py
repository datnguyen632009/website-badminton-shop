# -*- coding: utf-8 -*-
import os
import sys
import io
import zipfile
import shutil
import tempfile
from PIL import Image

def optimize_docx_images(docx_path):
    if not os.path.isfile(docx_path):
        raise FileNotFoundError(f"File not found: {docx_path}")

    # 1. Close any file locks
    os.system("taskkill /F /IM wps.exe /IM WINWORD.EXE 2>nul")

    orig_size = os.path.getsize(docx_path)
    temp_dir = tempfile.mkdtemp()
    temp_docx = os.path.join(temp_dir, "optimized.docx")

    opt_count = 0
    total_saved_bytes = 0

    try:
        with zipfile.ZipFile(docx_path, "r") as zin:
            with zipfile.ZipFile(temp_docx, "w", compression=zipfile.ZIP_DEFLATED) as zout:
                for item in zin.infolist():
                    name = item.filename
                    raw = zin.read(name)

                    if name.startswith("word/media/") and not name.endswith("/"):
                        try:
                            im = Image.open(io.BytesIO(raw))
                            if len(raw) > 50 * 1024 and im.mode == "RGB":
                                buf = io.BytesIO()
                                im_p = im.convert("P", palette=Image.Palette.ADAPTIVE, colors=256)
                                im_p.save(buf, format="PNG", optimize=True)
                                new_bytes = buf.getvalue()

                                if len(new_bytes) < len(raw):
                                    zout.writestr(item, new_bytes)
                                    saved = len(raw) - len(new_bytes)
                                    total_saved_bytes += saved
                                    opt_count += 1
                                    continue
                        except Exception as e:
                            pass

                    # Keep exact original bytes for XML and non-optimized assets
                    zout.writestr(item, raw)

        # Verify integrity of output zip
        with zipfile.ZipFile(temp_docx, "r") as zcheck:
            bad = zcheck.testzip()
            if bad is not None:
                raise zipfile.BadZipFile(f"Corrupted zip entry: {bad}")

        new_size = os.path.getsize(temp_docx)

        # Replace original
        shutil.copy2(temp_docx, docx_path)
        print(f"[SUCCESS] Optimized {opt_count} images.")
        print(f"Original size: {orig_size:,} bytes ({orig_size/(1024*1024):.2f} MB)")
        print(f"New size:      {new_size:,} bytes ({new_size/(1024*1024):.2f} MB)")
        print(f"Saved:         {orig_size - new_size:,} bytes ({(orig_size - new_size)/(1024*1024):.2f} MB, {(1 - new_size/orig_size)*100:.1f}% reduction)")

    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)

if __name__ == "__main__":
    docx_file = r"docs\Báo Cáo\Báo Cáo JAVA1.docx"
    optimize_docx_images(docx_file)
