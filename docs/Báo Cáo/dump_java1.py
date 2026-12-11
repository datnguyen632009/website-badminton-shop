# -*- coding: utf-8 -*-
"""Dump paragraphs, tables, and image relations of Báo Cáo JAVA1.docx."""

import argparse
import os
import tempfile
import zipfile
from docx import Document
from docx.oxml.table import CT_Tbl
from docx.oxml.text.paragraph import CT_P
from docx.table import Table
from docx.text.paragraph import Paragraph

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DOCX = os.path.join(_SCRIPT_DIR, "Báo Cáo JAVA1.docx")
DEFAULT_OUT = os.path.join(tempfile.gettempdir(), "java1_dump.txt")


def dump_docx(src_path=DEFAULT_DOCX, out_path=DEFAULT_OUT):
    if not os.path.isfile(src_path):
        raise FileNotFoundError(f"Report file not found: {src_path}")

    doc = Document(src_path)
    with zipfile.ZipFile(src_path) as z:
        media = [
            (os.path.basename(n), z.getinfo(n).file_size)
            for n in sorted(z.namelist())
            if n.startswith("word/media/") and os.path.basename(n)
        ]

    lines = [
        f"FILE: {src_path} | Size: {os.path.getsize(src_path):,} bytes",
        f"PARAS: {len(doc.paragraphs)} | TABLES: {len(doc.tables)} | SECTIONS: {len(doc.sections)} | MEDIA: {len(media)}",
        "MEDIA LIST: " + ", ".join(f"{n}({sz})" for n, sz in media),
        "",
    ]

    for child in doc.element.body.iterchildren():
        if isinstance(child, CT_P):
            p = Paragraph(child, doc)
            st = p.style.name if p.style else ""
            txt = p.text.strip()
            rids = [
                v
                for b in child.xpath('.//*[local-name()="blip"]')
                for k, v in b.attrib.items()
                if k.endswith("embed")
            ]
            if txt or rids:
                tag = f"[{st}] " if st and st != "Normal" else ""
                img_tag = f" <IMAGE rIds={rids}>" if rids else ""
                lines.append(f"{tag}{txt}{img_tag}")
        elif isinstance(child, CT_Tbl):
            t = Table(child, doc)
            lines.append(f"\n--- TABLE ({len(t.rows)}x{len(t.columns)}) ---")
            for r_i, row in enumerate(t.rows):
                vals = [" ".join(c.text.split()) for c in row.cells]
                lines.append(f"  R{r_i}: " + " | ".join(vals))
            lines.append("--- END TABLE ---\n")

    lines.append("\n=== IMAGE RELS ===")
    for r_id, rel in sorted(doc.part.rels.items()):
        if "image" in rel.reltype:
            lines.append(f"{r_id} -> {rel.target_ref}")

    out_dir = os.path.dirname(os.path.abspath(out_path))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"PARAS={len(doc.paragraphs)} TABLES={len(doc.tables)} SECTIONS={len(doc.sections)} MEDIA={len(media)}")
    print(f"WROTE {len(lines)} lines to {out_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Inspect Báo Cáo JAVA1.docx structure and content.")
    parser.add_argument("--src", default=DEFAULT_DOCX, help="Path to source .docx")
    parser.add_argument("--out", default=DEFAULT_OUT, help="Path to output text dump")
    args = parser.parse_args()
    dump_docx(args.src, args.out)

