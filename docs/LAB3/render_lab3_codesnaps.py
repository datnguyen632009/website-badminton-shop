# -*- coding: utf-8 -*-
"""
Sinh ảnh CodeSnap (VS Code Dark+) cho toàn bộ mã nguồn trong Lab3.docx:
- Bài 1: SQL Server 2022 (Mục 1.2 DDL các bảng & Mục 1.3 Indexes, Triggers, Procedures, Seed Data)
- Bài 2: 9 Entity POJO Model (com.javaweb.model)
- Bài 3: DBConnection, DBConnectionPoolListener, CategoryDAO
- Bài 4: Full CRUD DAO (ProductDAO, UserDAO, OrderDAO, CartDAO, ThanhToanDAO)
- Đảm bảo 100% cú pháp highlight có màu sắc rực rỡ, chuẩn VS Code Dark+, font Cascadia Code / Consolas.
"""

import html
import json
import math
import re
import sys
from html import escape
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _SCRIPT_DIR.parent.parent
_REPORT_DIR = _REPO_ROOT / "docs" / "Báo Cáo"
_OUT_DIR = _SCRIPT_DIR / "codesnaps"

if str(_REPORT_DIR) not in sys.path:
    sys.path.insert(0, str(_REPORT_DIR))

from render_ch2_ch3_visuals import highlight_java_line, render_html_to_png  # noqa: E402

SQL_KEYWORDS_CTRL = {
    'SELECT', 'INSERT', 'UPDATE', 'DELETE', 'FROM', 'WHERE', 'JOIN', 'LEFT', 'RIGHT',
    'INNER', 'OUTER', 'APPLY', 'ON', 'AND', 'OR', 'NOT', 'IN', 'LIKE', 'IS', 'NULL',
    'ORDER', 'BY', 'GROUP', 'HAVING', 'TOP', 'OFFSET', 'ROWS', 'FETCH', 'NEXT', 'ONLY',
    'VALUES', 'AS', 'SET', 'CASE', 'WHEN', 'THEN', 'ELSE', 'END', 'INTO', 'GO', 'USE',
    'EXEC', 'BEGIN', 'IF', 'EXISTS'
}

SQL_KEYWORDS_DECL = {
    'CREATE', 'ALTER', 'DROP', 'TABLE', 'DATABASE', 'VIEW', 'PROCEDURE', 'TRIGGER',
    'INDEX', 'NONCLUSTERED', 'CLUSTERED', 'CONSTRAINT', 'PRIMARY', 'KEY', 'FOREIGN',
    'REFERENCES', 'CHECK', 'UNIQUE', 'DEFAULT', 'IDENTITY', 'CASCADE', 'RETURNS', 'RETURN'
}

SQL_TYPES = {
    'INT', 'BIGINT', 'SMALLINT', 'TINYINT', 'BIT', 'DECIMAL', 'NUMERIC', 'MONEY',
    'FLOAT', 'REAL', 'VARCHAR', 'NVARCHAR', 'CHAR', 'NCHAR', 'TEXT', 'NTEXT',
    'DATE', 'TIME', 'DATETIME', 'DATETIME2', 'VARBINARY', 'IMAGE'
}

SQL_FUNCS = {
    'GETDATE', 'COUNT', 'SUM', 'AVG', 'MIN', 'MAX', 'ISNULL', 'COALESCE',
    'DATEDIFF', 'DATEADD', 'YEAR', 'MONTH', 'DAY', 'CONVERT', 'CAST', 'SYSUTCDATETIME'
}

_SQL_TOKEN_RE = re.compile(
    r'(?P<comment>--.*?$)|'
    r'(?P<string>\'(?:[^\']|\'\')*\')|'
    r'(?P<num>\b\d+(?:\.\d+)?\b)|'
    r'(?P<word>\b[A-Za-z_][A-Za-z0-9_]*\b)',
    re.MULTILINE
)


def highlight_sql_line(line_text: str) -> str:
    out = []
    pos = 0
    for m in _SQL_TOKEN_RE.finditer(line_text):
        if m.start() > pos:
            out.append(html.escape(line_text[pos:m.start()]))
        tok = m.group(0)
        kind = m.lastgroup
        esc = html.escape(tok)
        if kind == 'comment':
            out.append(f'<span class="cm">{esc}</span>')
        elif kind == 'string':
            out.append(f'<span class="st">{esc}</span>')
        elif kind == 'num':
            out.append(f'<span class="nm">{esc}</span>')
        elif kind == 'word':
            upper = tok.upper()
            if upper in SQL_KEYWORDS_CTRL:
                out.append(f'<span class="kc">{esc}</span>')
            elif upper in SQL_KEYWORDS_DECL:
                out.append(f'<span class="kd">{esc}</span>')
            elif upper in SQL_TYPES:
                out.append(f'<span class="tp">{esc}</span>')
            elif upper in SQL_FUNCS:
                out.append(f'<span class="fn">{esc}</span>')
            else:
                out.append(esc)
        pos = m.end()
    if pos < len(line_text):
        out.append(html.escape(line_text[pos:]))
    return ''.join(out) or '&nbsp;'


LAB3_SNAP_TEMPLATE = """<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: {width}px;
    height: {height}px;
    overflow: hidden;
    background: linear-gradient(135deg, #1b2845 0%, #274060 45%, #3a6073 100%);
    font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 18px 22px;
  }}
  .window {{
    width: 100%;
    background: #1e1e1e;
    border-radius: 12px;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.55), 0 0 0 1px rgba(255, 255, 255, 0.08);
    overflow: hidden;
  }}
  .titlebar {{
    height: 36px;
    background: #252526;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 14px;
    border-bottom: 1px solid #2d2d30;
  }}
  .dots {{ display: flex; gap: 7px; align-items: center; }}
  .dot {{ width: 11px; height: 11px; border-radius: 50%; }}
  .dot.red {{ background: #ff5f56; }}
  .dot.yellow {{ background: #ffbd2e; }}
  .dot.green {{ background: #27c93f; }}
  .filename {{
    color: #cbd5e1;
    font-size: 12px;
    font-weight: 600;
    font-family: "Cascadia Code", "Consolas", monospace;
    letter-spacing: 0.2px;
  }}
  .badge {{
    color: #93c5fd;
    background: rgba(59, 130, 246, 0.16);
    border: 1px solid rgba(59, 130, 246, 0.35);
    padding: 2px 9px;
    border-radius: 999px;
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.3px;
  }}
  .code-body {{
    padding: 12px 16px 14px 12px;
    font-family: "Cascadia Code", "Consolas", "Courier New", monospace;
    font-size: 12.6px;
    line-height: 1.48;
    color: #d4d4d4;
  }}
  .line {{ display: flex; align-items: flex-start; min-height: 18.5px; }}
  .ln {{
    width: 44px;
    min-width: 44px;
    text-align: right;
    padding-right: 13px;
    color: #6b7280;
    user-select: none;
    font-size: 11.4px;
  }}
  .code {{
    flex: 1;
    white-space: pre-wrap;
    word-break: break-word;
    overflow-wrap: anywhere;
  }}
  .gap-sep {{
    margin: 4px 0 4px 44px;
    padding: 2px 10px;
    font-size: 11px;
    color: #94a3b8;
    background: rgba(148, 163, 184, 0.08);
    border-left: 2px solid #475569;
  }}
  /* VS Code Dark+ full color styles */
  .cm, .tok-cmt {{ color: #6a9955; font-style: italic; }}
  .st, .tok-str {{ color: #ce9178; }}
  .an, .tok-ann {{ color: #dcdcaa; }}
  .nm, .tok-num {{ color: #b5cea8; }}
  .kc, .tok-kw-ctrl {{ color: #c586c0; font-weight: 600; }}
  .kd, .tok-kw-decl {{ color: #569cd6; font-weight: 600; }}
  .tp, .tok-type {{ color: #4ec9b0; }}
  .fn {{ color: #dcdcaa; }}
</style>
</head>
<body>
  <div class="window">
    <div class="titlebar">
      <div class="dots">
        <span class="dot red"></span>
        <span class="dot yellow"></span>
        <span class="dot green"></span>
      </div>
      <div class="filename">{title}</div>
      <div class="badge">{badge}</div>
    </div>
    <div class="code-body">{lines_html}</div>
  </div>
</body>
</html>
"""


def load_lines(rel_path: str) -> list[str]:
    p = _REPO_ROOT / rel_path
    return p.read_text(encoding="utf-8").splitlines()


def extract_line_items(
    all_lines: list[str],
    ranges: list[tuple[int, int]],
    collapse_blank_runs: bool = True,
) -> list[tuple[int, str]]:
    items: list[tuple[int, str]] = []
    prev_blank = False
    for idx_range, (start_ln, end_ln) in enumerate(ranges):
        if idx_range > 0:
            items.append((-1, ""))
            prev_blank = False
        s = max(1, start_ln)
        e = min(len(all_lines), end_ln)
        for ln_no in range(s, e + 1):
            raw = all_lines[ln_no - 1].rstrip()
            is_blank = (raw.strip() == "")
            if collapse_blank_runs and is_blank and prev_blank:
                continue
            items.append((ln_no, raw))
            prev_blank = is_blank
    return items


def chunk_items(items: list[tuple[int, str]], max_visual_lines: int = 52) -> list[list[tuple[int, str]]]:
    chunks: list[list[tuple[int, str]]] = []
    cur: list[tuple[int, str]] = []
    cur_v = 0
    for ln_no, raw in items:
        v_cost = 1 if ln_no == -1 else max(1, math.ceil(max(1, len(raw)) / 98))
        if cur and cur_v + v_cost > max_visual_lines:
            if cur[-1][0] == -1:
                cur.pop()
            chunks.append(cur)
            cur = []
            cur_v = 0
            if ln_no == -1:
                continue
        cur.append((ln_no, raw))
        cur_v += v_cost
    if cur:
        while cur and cur[-1][0] == -1:
            cur.pop()
        if cur:
            chunks.append(cur)
    return chunks


def render_chunk(
    rel_path: str,
    chunk: list[tuple[int, str]],
    badge: str,
    out_png: Path,
    part_idx: int,
    part_total: int,
    lang: str = "java",
) -> None:
    lines_html: list[str] = []
    visual_lines = 0
    real_nos = [ln for ln, _ in chunk if ln > 0]
    start_ln = real_nos[0] if real_nos else 1
    end_ln = real_nos[-1] if real_nos else 1

    for ln_no, raw in chunk:
        if ln_no == -1:
            lines_html.append('<div class="gap-sep">// ... (Các phương thức / khối lệnh khác) ...</div>')
            visual_lines += 2
            continue
        v_cost = max(1, math.ceil(max(1, len(raw)) / 98))
        visual_lines += v_cost
        hl = highlight_sql_line(raw) if lang == "sql" else highlight_java_line(raw)
        lines_html.append(
            f'<div class="line"><span class="ln">{ln_no}</span><span class="code">{hl}</span></div>'
        )

    fname = Path(rel_path).name
    part_tag = f" &bull; Phần {part_idx}/{part_total}" if part_total > 1 else ""
    title_str = f"{escape(fname)}  <span style='color:#64748b'>({escape(rel_path)} &bull; Dòng {start_ln}-{end_ln}{part_tag})</span>"
    win_w = 1180
    win_h = max(240, 122 + visual_lines * 20)
    html_doc = LAB3_SNAP_TEMPLATE.format(
        width=win_w,
        height=win_h,
        title=title_str,
        badge=escape(badge),
        lines_html="".join(lines_html),
    )
    render_html_to_png(html_doc, out_png, width=win_w, height=win_h)


def generate_for_spec(
    spec_key: str,
    rel_path: str,
    badge: str,
    ranges: list[tuple[int, int]] | None = None,
    max_visual_lines: int = 52,
    collapse_blank_runs: bool = True,
    lang: str = "java",
) -> list[dict]:
    all_lines = load_lines(rel_path)
    if ranges is None:
        ranges = [(1, len(all_lines))]
    items = extract_line_items(all_lines, ranges, collapse_blank_runs=collapse_blank_runs)
    chunks = chunk_items(items, max_visual_lines=max_visual_lines)
    results = []
    fname = Path(rel_path).name
    for i, ch in enumerate(chunks, start=1):
        out_name = f"{spec_key}_p{i:02d}.png"
        out_png = _OUT_DIR / out_name
        render_chunk(rel_path, ch, badge, out_png, i, len(chunks), lang=lang)
        real_nos = [ln for ln, _ in ch if ln > 0]
        s_ln, e_ln = real_nos[0], real_nos[-1]
        part_note = f" - Phần {i}/{len(chunks)}" if len(chunks) > 1 else ""
        results.append({
            "path": str(out_png),
            "filename": out_name,
            "start_line": s_ln,
            "end_line": e_ln,
            "caption_suffix": f"{fname} (Dòng {s_ln}-{e_ln}{part_note})",
        })
    return results


def main() -> None:
    _OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old_png in _OUT_DIR.glob("*.png"):
        old_png.unlink()

    manifest: dict[str, list[dict]] = {}

    specs = [
        # =====================================================================
        # BÀI 1: SQL SERVER 2022 DDL, INDEXES, TRIGGERS & PROCEDURES (MỤC 1.2 & 1.3)
        # =====================================================================
        (
            "b1_sql_part1",
            "Database/database.sql",
            "SQL SERVER 2022 DDL",
            [(12, 24), (99, 147), (155, 253)],
            50,
            True,
            "sql"
        ),
        (
            "b1_sql_part2",
            "Database/database.sql",
            "SQL SERVER 2022 DDL",
            [(345, 417), (429, 454), (474, 514)],
            50,
            True,
            "sql"
        ),
        (
            "b1_sql_part3",
            "Database/database.sql",
            "INDEXES & PROCEDURES",
            [(614, 653), (701, 732), (768, 802), (814, 839)],
            50,
            True,
            "sql"
        ),

        # =====================================================================
        # BÀI 2: 9 ENTITY CLASSES (PACKAGE com.javaweb.model - FULL CODE 100%)
        # =====================================================================
        ("b2_danhmuc", "src/main/java/com/javaweb/model/DanhMuc.java", "ENTITY MODEL", None, 56, True, "java"),
        ("b2_sanpham", "src/main/java/com/javaweb/model/SanPham.java", "ENTITY MODEL", None, 50, True, "java"),
        ("b2_nguoidung", "src/main/java/com/javaweb/model/NguoiDung.java", "ENTITY MODEL", None, 54, True, "java"),
        ("b2_donhang", "src/main/java/com/javaweb/model/DonHang.java", "ENTITY MODEL", None, 48, True, "java"),
        ("b2_chitietdonhang", "src/main/java/com/javaweb/model/ChiTietDonHang.java", "ENTITY MODEL", None, 55, True, "java"),
        ("b2_giohang", "src/main/java/com/javaweb/model/GioHang.java", "ENTITY MODEL", None, 56, True, "java"),
        ("b2_chitietgiohang", "src/main/java/com/javaweb/model/ChiTietGioHang.java", "ENTITY MODEL", None, 56, True, "java"),
        ("b2_thanhtoan", "src/main/java/com/javaweb/model/ThanhToan.java", "ENTITY MODEL", None, 60, True, "java"),
        ("b2_magiamgia", "src/main/java/com/javaweb/model/MaGiamGia.java", "ENTITY MODEL", None, 52, True, "java"),

        # =====================================================================
        # BÀI 3: JDBC CONNECTION & CATEGORY DAO (FULL CODE 100%)
        # =====================================================================
        ("b3_dbconnection", "src/main/java/com/javaweb/connect/DBConnection.java", "HIKARICP POOL", None, 54, True, "java"),
        ("b3_poollistener", "src/main/java/com/javaweb/connect/DBConnectionPoolListener.java", "SERVLET LISTENER", None, 54, True, "java"),
        ("b3_categorydao", "src/main/java/com/javaweb/dao/CategoryDAO.java", "DAO CRUD", None, 52, True, "java"),

        # =====================================================================
        # BÀI 4: FULL CRUD DAO CLASSES (LỌC ĐÚNG PHƯƠNG THỨC CRUD KÈM CHÚ THÍCH TIẾNG VIỆT)
        # =====================================================================
        (
            "b4_productdao",
            "src/main/java/com/javaweb/dao/ProductDAO.java",
            "PRODUCT DAO CRUD",
            [(70, 89), (91, 153), (222, 241), (285, 313), (412, 440), (441, 455)],
            52,
            True,
            "java"
        ),
        (
            "b4_userdao",
            "src/main/java/com/javaweb/dao/UserDAO.java",
            "USER DAO CRUD",
            [(466, 560), (911, 959), (971, 1040), (1180, 1225), (1280, 1338), (1420, 1440)],
            52,
            True,
            "java"
        ),
        (
            "b4_orderdao",
            "src/main/java/com/javaweb/dao/OrderDAO.java",
            "ORDER DAO CRUD",
            [(20, 56), (59, 88), (102, 185), (336, 372), (413, 450)],
            52,
            True,
            "java"
        ),
        (
            "b4_cartdao",
            "src/main/java/com/javaweb/dao/CartDAO.java",
            "CART DAO CRUD",
            [(1, 76)],
            50,
            True,
            "java"
        ),
        (
            "b4_thanhtoandao",
            "src/main/java/com/javaweb/dao/ThanhToanDAO.java",
            "THANHTOAN DAO CRUD",
            [(20, 48), (112, 140), (141, 160), (161, 208), (209, 224)],
            52,
            True,
            "java"
        ),
    ]

    total_imgs = 0
    for item in specs:
        key, rel, badge, ranges, max_vl, collapse, lang = item
        res = generate_for_spec(
            key, rel, badge,
            ranges=ranges,
            max_visual_lines=max_vl,
            collapse_blank_runs=collapse,
            lang=lang,
        )
        manifest[key] = res
        total_imgs += len(res)
        print(f"RENDERED {key} [{lang.upper()}]: {len(res)} image(s) from {rel}")

    manifest_path = _OUT_DIR / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"CODESNAP_LAB3_COMPLETE total_images={total_imgs} manifest={manifest_path}")


if __name__ == "__main__":
    main()
