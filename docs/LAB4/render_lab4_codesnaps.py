# -*- coding: utf-8 -*-
"""
render_lab4_codesnaps.py
Sinh ảnh CodeSnap chuẩn VS Code Dark+ có đầy đủ màu sắc rực rỡ cho Lab4.docx:
- Bài 1: AuthUtil.java, ParamUtil.java, FileUtil.java
- Bài 2: Utf8Filter.java, AuthFilter.java
- Bài 3: UserDAO.findByEmail, AuthServlet.java (doPost login, doGet logout)
- Bài 4: DanhMuc.java, CategoryDAO.java (Full CRUD), AdminCategoryServlet.java
"""

import html
import os
import re
import subprocess
import tempfile
import pathlib
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _SCRIPT_DIR.parent.parent
_OUT_DIR = _SCRIPT_DIR / "codesnaps"
_OUT_DIR.mkdir(parents=True, exist_ok=True)

EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.isfile(EDGE_EXE):
    EDGE_EXE = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"

KW_CTRL = {
    "if", "else", "for", "while", "do", "return", "throw", "throws",
    "try", "catch", "finally", "switch", "case", "break", "continue",
    "instanceof", "assert"
}
KW_DECL = {
    "public", "protected", "private", "static", "final", "abstract",
    "synchronized", "volatile", "transient", "native", "class", "interface",
    "enum", "record", "extends", "implements", "package", "import", "void",
    "new", "this", "super", "default"
}
JAVA_PRIMITIVES = {
    "int", "boolean", "double", "float", "long", "byte", "short", "char"
}

_TOKEN_RE = re.compile(
    r'(?P<comment>//[^\n]*|/\*[\s\S]*?\*/)'
    r'|(?P<string>"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\')'
    r'|(?P<anno>@\w+)'
    r'|(?P<num>\b\d+(?:\.\d+)?[fFdDlL]?\b)'
    r'|(?P<word>\b[A-Za-z_$][A-Za-z0-9_$]*\b)'
    r'|(?P<op>->|==|!=|<=|>=|\&\&|\|\||[=+\-*/<>!&|?:%]+)'
)

def highlight_java_line(line_text):
    out = []
    pos = 0
    for m in _TOKEN_RE.finditer(line_text):
        if m.start() > pos:
            out.append(html.escape(line_text[pos:m.start()]))
        tok = m.group(0)
        kind = m.lastgroup
        esc = html.escape(tok)
        if kind == "comment":
            out.append(f'<span class="cm">{esc}</span>')
        elif kind == "string":
            out.append(f'<span class="st">{esc}</span>')
        elif kind == "anno":
            out.append(f'<span class="an">{esc}</span>')
        elif kind == "num":
            out.append(f'<span class="nm">{esc}</span>')
        elif kind == "op":
            out.append(f'<span class="op">{esc}</span>')
        elif kind == "word":
            if tok in KW_CTRL:
                out.append(f'<span class="kc">{esc}</span>')
            elif tok in KW_DECL:
                out.append(f'<span class="kd">{esc}</span>')
            elif tok in JAVA_PRIMITIVES or (tok[0].isupper() and any(c.islower() for c in tok)):
                out.append(f'<span class="tp">{esc}</span>')
            elif m.end() < len(line_text) and line_text[m.end()] == '(':
                out.append(f'<span class="fn">{esc}</span>')
            else:
                out.append(f'<span class="vr">{esc}</span>')
        pos = m.end()
    if pos < len(line_text):
        out.append(html.escape(line_text[pos:]))
    return "".join(out) or "&nbsp;"


def render_html_to_png(html_str, out_png, width=1180, height=800):
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmpdir:
        html_path = os.path.join(tmpdir, "page.html")
        user_data = os.path.join(tmpdir, "profile")
        os.makedirs(user_data, exist_ok=True)
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html_str)
        file_uri = pathlib.Path(html_path).as_uri()
        abs_png = os.path.abspath(out_png)
        cmd = [
            EDGE_EXE,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--user-data-dir={user_data}",
            f"--window-size={width},{height}",
            "--force-device-scale-factor=2",
            f"--screenshot={abs_png}",
            file_uri,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if res.returncode != 0:
            raise RuntimeError(f"Edge screenshot failed: {res.stderr}")


def build_codesnap_html(title, filename, code_lines, badge_text="JAVA 21 / JAKARTA 6.0"):
    body_rows = []
    for line_no, raw_line in code_lines:
        hl_code = highlight_java_line(raw_line)
        row = f"""<tr>
            <td class="ln">{line_no}</td>
            <td class="code">{hl_code}</td>
        </tr>"""
        body_rows.append(row)

    rows_html = "\n".join(body_rows)
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
    background: #12131a;
    padding: 20px;
    font-family: 'Cascadia Code', 'Fira Code', 'Consolas', monospace;
    display: flex;
    justify-content: center;
    align-items: flex-start;
}}
.window {{
    width: 100%;
    max-width: 1100px;
    background: #1e1e1e;
    border-radius: 10px;
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.7), 0 0 0 1px rgba(255, 255, 255, 0.1);
    overflow: hidden;
}}
.titlebar {{
    background: #252526;
    height: 38px;
    display: flex;
    align-items: center;
    padding: 0 16px;
    border-bottom: 1px solid #333333;
    position: relative;
}}
.dots {{
    display: flex;
    gap: 8px;
}}
.dot {{
    width: 12px;
    height: 12px;
    border-radius: 50%;
}}
.dot.red {{ background: #ff5f56; }}
.dot.yellow {{ background: #ffbd2e; }}
.dot.green {{ background: #27c93f; }}
.title-text {{
    position: absolute;
    left: 50%;
    transform: translateX(-50%);
    color: #e2e8f0;
    font-size: 12.5px;
    font-weight: 600;
    letter-spacing: 0.3px;
    font-family: 'Cascadia Code', Consolas, monospace;
}}
.badge {{
    margin-left: auto;
    background: #0f172a;
    border: 1px solid #38bdf8;
    color: #38bdf8;
    font-size: 10.5px;
    font-weight: 700;
    padding: 2px 10px;
    border-radius: 99px;
    letter-spacing: 0.5px;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}}
.editor {{
    padding: 14px 18px 16px 10px;
    overflow-x: hidden;
    background: #1e1e1e;
}}
table {{
    border-collapse: collapse;
    width: 100%;
}}
td.ln {{
    width: 42px;
    color: #5c6370;
    text-align: right;
    padding-right: 14px;
    user-select: none;
    font-size: 13px;
    line-height: 20px;
    vertical-align: top;
    border-right: 1px solid #2d3139;
    font-family: 'Cascadia Code', Consolas, monospace;
}}
td.code {{
    padding-left: 14px;
    color: #d4d4d4;
    font-size: 13.5px;
    line-height: 20px;
    white-space: pre-wrap;
    word-break: break-all;
    font-family: 'Cascadia Code', 'Fira Code', 'Consolas', monospace;
}}
/* VS Code Dark+ Syntax Colors */
.kc {{ color: #c586c0; font-weight: 600; }}
.kd {{ color: #569cd6; font-weight: 600; }}
.tp {{ color: #4ec9b0; font-weight: 500; }}
.fn {{ color: #dcdcaa; }}
.vr {{ color: #9cdcfe; }}
.st {{ color: #ce9178; }}
.cm {{ color: #6a9955; font-style: italic; }}
.an {{ color: #dcdcaa; font-weight: 600; }}
.nm {{ color: #b5cea8; }}
.op {{ color: #d4d4d4; }}
</style>
</head>
<body>
<div class="window">
    <div class="titlebar">
        <div class="dots">
            <div class="dot red"></div>
            <div class="dot yellow"></div>
            <div class="dot green"></div>
        </div>
        <div class="title-text">{html.escape(filename)} — {html.escape(title)}</div>
        <div class="badge">{html.escape(badge_text)}</div>
    </div>
    <div class="editor">
        <table>
            <tbody>
                {rows_html}
            </tbody>
        </table>
    </div>
</div>
</body>
</html>"""


def read_file_ranges(rel_path, ranges):
    full_path = _REPO_ROOT / rel_path
    if not full_path.exists():
        raise FileNotFoundError(f"Missing file: {full_path}")
    lines = full_path.read_text(encoding="utf-8", errors="ignore").splitlines()
    result = []
    for r in ranges:
        if isinstance(r, tuple):
            s, e = r
            s = max(1, s)
            e = min(len(lines), e)
            for idx in range(s, e + 1):
                result.append((idx, lines[idx - 1]))
        elif isinstance(r, int):
            if 1 <= r <= len(lines):
                result.append((r, lines[r - 1]))
    return result


def main():
    print("=== RENDERING LAB 4 CODESNAPS (VIVID VS CODE DARK+) ===")
    specs = [
        # BÀI 1: Tiện ích AuthUtil, ParamUtil, FileUtil
        {
            "rel_path": "src/main/java/com/javaweb/utils/AuthUtil.java",
            "ranges": [(14, 42)],
            "title": "Quản lý Phiên & Phân quyền RBAC",
            "filename": "AuthUtil.java",
            "badge": "JAVA 21 • UTILS",
            "out": "lab4_b1_authutil.png",
        },
        {
            "rel_path": "src/main/java/com/javaweb/utils/ParamUtil.java",
            "ranges": [(15, 45)],
            "title": "Đọc & Ép kiểu Tham số An toàn",
            "filename": "ParamUtil.java",
            "badge": "JAKARTA 6.0 • UTILS",
            "out": "lab4_b1_paramutil.png",
        },
        {
            "rel_path": "src/main/java/com/javaweb/utils/FileUtil.java",
            "ranges": [(16, 43)],
            "title": "Lưu Tệp An toàn & Chống Traversal",
            "filename": "FileUtil.java",
            "badge": "JAVA NIO • UTILS",
            "out": "lab4_b1_fileutil.png",
        },

        # BÀI 2: Bộ lọc Utf8Filter, AuthFilter
        {
            "rel_path": "src/main/java/com/javaweb/filter/Utf8Filter.java",
            "ranges": [(13, 39)],
            "title": "Chuẩn hóa Ký tự Tiếng Việt UTF-8",
            "filename": "Utf8Filter.java",
            "badge": "FILTER • URL: /*",
            "out": "lab4_b2_utf8filter.png",
        },
        {
            "rel_path": "src/main/java/com/javaweb/filter/AuthFilter.java",
            "ranges": [(18, 48)],
            "title": "Xác thực & Phân quyền Truy cập",
            "filename": "AuthFilter.java",
            "badge": "FILTER • /admin/*, /manager/*",
            "out": "lab4_b2_authfilter.png",
        },

        # BÀI 3: Xác thực Người dùng & Phiên Session
        {
            "rel_path": "src/main/java/com/javaweb/dao/UserDAO.java",
            "ranges": [(28, 55)],
            "title": "Truy vấn Người dùng theo Email",
            "filename": "UserDAO.java",
            "badge": "JDBC • SQL SERVER 2022",
            "out": "lab4_b3_findbyemail.png",
        },
        {
            "rel_path": "src/main/java/com/javaweb/servlet/AuthServlet.java",
            "ranges": [(40, 68)],
            "title": "Xử lý Đăng nhập & Tạo Phiên Session",
            "filename": "AuthServlet.java",
            "badge": "SERVLET • METHOD: POST",
            "out": "lab4_b3_authservlet_login.png",
        },
        {
            "rel_path": "src/main/java/com/javaweb/servlet/AuthServlet.java",
            "ranges": [(23, 37)],
            "title": "Xử lý Đăng xuất & Hủy Phiên",
            "filename": "AuthServlet.java",
            "badge": "SERVLET • METHOD: GET",
            "out": "lab4_b3_authservlet_logout.png",
        },

        # BÀI 4: Quản lý Danh mục (CRUD)
        {
            "rel_path": "src/main/java/com/javaweb/model/DanhMuc.java",
            "ranges": [(1, 22)],
            "title": "Lớp Thực thể Danh mục Hàng hóa",
            "filename": "DanhMuc.java",
            "badge": "MODEL • ENTITY",
            "out": "lab4_b4_danhmuc_model.png",
        },
        {
            "rel_path": "src/main/java/com/javaweb/dao/CategoryDAO.java",
            "ranges": [(20, 52)],
            "title": "Phương thức Đọc & Thêm mới Danh mục",
            "filename": "CategoryDAO.java",
            "badge": "DAO • READ & CREATE",
            "out": "lab4_b4_categorydao_crud.png",
        },
        {
            "rel_path": "src/main/java/com/javaweb/dao/CategoryDAO.java",
            "ranges": [(55, 88)],
            "title": "Phương thức Cập nhật & Xóa Danh mục",
            "filename": "CategoryDAO.java",
            "badge": "DAO • UPDATE & DELETE",
            "out": "lab4_b4_categorydao_update_delete.png",
        },
        {
            "rel_path": "src/main/java/com/javaweb/servlet/AdminCategoryServlet.java",
            "ranges": [(25, 58)],
            "title": "Controller Điều hướng Thao tác Danh mục",
            "filename": "AdminCategoryServlet.java",
            "badge": "SERVLET • /admin/category",
            "out": "lab4_b4_category_servlet.png",
        },
    ]

    for sp in specs:
        code_lines = read_file_ranges(sp["rel_path"], sp["ranges"])
        doc_html = build_codesnap_html(sp["title"], sp["filename"], code_lines, badge_text=sp["badge"])
        out_path = _OUT_DIR / sp["out"]
        # Calculate dynamic window height so it hugs code tightly
        line_count = len(code_lines)
        win_h = max(380, line_count * 22 + 90)
        render_html_to_png(doc_html, str(out_path), width=1180, height=win_h)
        print(f" -> Rendered: {sp['out']} ({line_count} lines, height: {win_h}px)")

    print("ALL LAB 4 CODESNAPS RENDERED SUCCESSFULLY!")

if __name__ == "__main__":
    main()
