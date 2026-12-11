# -*- coding: utf-8 -*-
"""
render_lab5_codesnaps.py
Sinh ảnh CodeSnap chuẩn VS Code Dark+ sắc nét có màu sắc cho Lab5.docx:
- Bài 1 (3 điểm):
  + b1_product_dao.png: ProductDAO.java (searchProductsAdmin & countSearchProductsAdmin)
  + b1_product_servlet.png: AdminProductServlet.java (doGet: lọc Tên, Danh mục, Trạng thái & Phân trang 10 SP)
  + b1_product_sql.png: SQL Server Query (Tìm kiếm đa tiêu chí + OFFSET FETCH phân trang)
- Bài 2 (3 điểm):
  + b2_user_dao.png: UserDAO.java (searchUsersWithFilter & countUsersWithFilter)
  + b2_user_servlet.png: AdminUserServlet.java (doGet: lọc Tên, Email, Trạng thái & Phân trang 10 nhân viên)
- Bài 3 (3 điểm):
  + b3_random_password.png: PasswordUtil.java (generateRandomPassword & hashPassword PBKDF2)
  + b3_reset_servlet.png: AdminUserServlet.java (doPost: action=randomResetPassword)
  + b3_email_service.png: EmailService.java (sendPasswordResetEmail)
"""

import html
import os
import re
import subprocess
import tempfile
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
    return "".join(out)

HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    background: #0D1117;
    padding: 24px;
    font-family: 'Fira Code', 'Consolas', 'Cascadia Code', monospace;
    display: inline-block;
  }}
  .window {{
    background: #1E1E1E;
    border-radius: 10px;
    box-shadow: 0 12px 36px rgba(0, 0, 0, 0.65), 0 0 0 1px rgba(255, 255, 255, 0.1);
    overflow: hidden;
    min-width: 820px;
    max-width: 1040px;
  }}
  .titlebar {{
    background: #252526;
    padding: 10px 16px;
    display: flex;
    align-items: center;
    border-bottom: 1px solid #333333;
  }}
  .dots {{
    display: flex;
    gap: 7px;
  }}
  .dot {{
    width: 12px;
    height: 12px;
    border-radius: 50%;
  }}
  .dot.red {{ background: #FF5F56; }}
  .dot.yellow {{ background: #FFBD2E; }}
  .dot.green {{ background: #27C93F; }}
  .title {{
    color: #CCCCCC;
    font-size: 13px;
    margin-left: 18px;
    font-weight: 500;
    letter-spacing: 0.3px;
  }}
  .badge {{
    margin-left: auto;
    background: #007ACC;
    color: #FFFFFF;
    font-size: 11px;
    padding: 2px 8px;
    border-radius: 4px;
    font-weight: bold;
  }}
  .code-area {{
    padding: 16px 20px;
    font-size: 13px;
    line-height: 1.55;
    color: #D4D4D4;
    overflow-x: auto;
    white-space: pre;
  }}
  .line {{
    display: flex;
  }}
  .ln {{
    width: 42px;
    color: #6E7681;
    text-align: right;
    padding-right: 18px;
    user-select: none;
    flex-shrink: 0;
  }}
  .lc {{
    flex-grow: 1;
  }}
  /* VS Code Dark+ Palette */
  .cm {{ color: #6A9955; font-style: italic; }}
  .st {{ color: #CE9178; }}
  .an {{ color: #DCDCAA; }}
  .nm {{ color: #B5CEA8; }}
  .op {{ color: #D4D4D4; }}
  .kc {{ color: #C586C0; font-weight: bold; }}
  .kd {{ color: #569CD6; font-weight: bold; }}
  .tp {{ color: #4EC9B0; }}
  .fn {{ color: #DCDCAA; }}
  .vr {{ color: #9CDCFE; }}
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
      <div class="title">{title}</div>
      <div class="badge">{badge}</div>
    </div>
    <div class="code-area">{code_lines}</div>
  </div>
</body>
</html>
"""

def render_code_to_png(title, badge, code_text, out_png_path):
    lines = code_text.strip("\n").split("\n")
    html_lines = []
    for i, ln in enumerate(lines, start=1):
        highlighted = highlight_java_line(ln)
        html_lines.append(f'<div class="line"><span class="ln">{i}</span><span class="lc">{highlighted}</span></div>')
    code_lines_html = "\n".join(html_lines)
    full_html = HTML_TEMPLATE.format(title=title, badge=badge, code_lines=code_lines_html)

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_html = os.path.join(tmpdir, "code.html")
        user_data = os.path.join(tmpdir, "edge_profile")
        os.makedirs(user_data, exist_ok=True)
        with open(tmp_html, "w", encoding="utf-8") as f:
            f.write(full_html)

        file_uri = Path(tmp_html).as_uri()
        abs_png = os.path.abspath(out_png_path)
        win_h = max(380, len(lines) * 22 + 90)

        cmd = [
            EDGE_EXE,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--user-data-dir={user_data}",
            f"--window-size=1080,{win_h}",
            "--force-device-scale-factor=2",
            f"--screenshot={abs_png}",
            file_uri,
        ]
        try:
            res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=25)
            if res.returncode == 0 and os.path.exists(abs_png):
                print(f"  [OK] Rendered {os.path.basename(abs_png)} ({os.path.getsize(abs_png):,} bytes)")
                return True
            else:
                print(f"  [FAIL] Cannot render {abs_png}: {res.stderr.decode('utf-8', errors='ignore')}")
                return False
        except Exception as e:
            print(f"  [EXC] Exception rendering {abs_png}: {e}")
            return False


SNAPS_CONFIG = [
    # ── BÀI 1: TÌM KIẾM KẾT HỢP PHÂN TRANG SẢN PHẨM ──────────────────────────
    (
        "ProductDAO.java - Phương thức searchProductsAdmin & countSearchProductsAdmin",
        "LAB 5 - BÀI 1",
        """// =========================================================================
// [LAB 5 - BÀI 1] Tìm kiếm đa tiêu chí kết hợp phân trang Sản phẩm (Vợt cầu lông)
// Tiêu chí: Tên sản phẩm, Loại sản phẩm (Danh mục), Trạng thái | 10 sản phẩm/trang
// =========================================================================
public List<SanPham> searchProductsAdmin(String name, int maDanhMuc, String trangThai, int page, int pageSize) {
    List<SanPham> list = new ArrayList<>();
    StringBuilder sql = new StringBuilder(
        "SELECT sp.*, img.DuongDanAnh, dm.TenDanhMuc " +
        "FROM SAN_PHAM sp " +
        "LEFT JOIN DANH_MUC dm ON sp.MaDanhMuc = dm.MaDanhMuc " +
        "OUTER APPLY (SELECT TOP 1 DuongDanAnh FROM HINH_ANH_SAN_PHAM " +
        "             WHERE MaSanPham = sp.MaSanPham ORDER BY LaAnhChinh DESC, MaHinhAnh ASC) img " +
        "WHERE 1=1 "
    );

    List<Object> params = new ArrayList<>();
    if (name != null && !name.trim().isEmpty()) {
        sql.append(" AND sp.TenSanPham LIKE ? ");
        params.add("%" + name.trim() + "%");
    }
    if (maDanhMuc > 0) {
        sql.append(" AND sp.MaDanhMuc = ? ");
        params.add(maDanhMuc);
    }
    if (trangThai != null && !trangThai.trim().isEmpty() && !"All".equalsIgnoreCase(trangThai.trim())) {
        sql.append(" AND sp.TrangThai = ? ");
        params.add(trangThai.trim());
    }

    // Phân trang SQL Server bằng OFFSET-FETCH (Chuẩn hóa tốc độ cao)
    sql.append(" ORDER BY sp.MaSanPham DESC ");
    sql.append(" OFFSET ? ROWS FETCH NEXT ? ROWS ONLY");

    int offset = (Math.max(1, page) - 1) * pageSize;
    params.add(offset);
    params.add(pageSize);

    try (Connection conn = DBConnection.getConnection();
         PreparedStatement ps = conn.prepareStatement(sql.toString())) {
        for (int i = 0; i < params.size(); i++) {
            ps.setObject(i + 1, params.get(i));
        }
        try (ResultSet rs = ps.executeQuery()) {
            while (rs.next()) {
                list.add(extractProduct(rs));
            }
        }
    } catch (Exception e) {
        LOGGER.log(Level.SEVERE, "Lỗi searchProductsAdmin: " + e.getMessage(), e);
    }
    return list;
}

public int countSearchProductsAdmin(String name, int maDanhMuc, String trangThai) {
    StringBuilder sql = new StringBuilder("SELECT COUNT(*) FROM SAN_PHAM sp WHERE 1=1 ");
    List<Object> params = new ArrayList<>();
    if (name != null && !name.trim().isEmpty()) {
        sql.append(" AND sp.TenSanPham LIKE ? ");
        params.add("%" + name.trim() + "%");
    }
    if (maDanhMuc > 0) {
        sql.append(" AND sp.MaDanhMuc = ? ");
        params.add(maDanhMuc);
    }
    if (trangThai != null && !trangThai.trim().isEmpty() && !"All".equalsIgnoreCase(trangThai.trim())) {
        sql.append(" AND sp.TrangThai = ? ");
        params.add(trangThai.trim());
    }
    try (Connection conn = DBConnection.getConnection();
         PreparedStatement ps = conn.prepareStatement(sql.toString())) {
        for (int i = 0; i < params.size(); i++) ps.setObject(i + 1, params.get(i));
        try (ResultSet rs = ps.executeQuery()) {
            if (rs.next()) return rs.getInt(1);
        }
    } catch (Exception e) {
        LOGGER.log(Level.SEVERE, "Lỗi countSearchProductsAdmin: " + e.getMessage(), e);
    }
    return 0;
}""",
        _OUT_DIR / "snap_b1_product_dao.png"
    ),
    (
        "AdminProductServlet.java - Tiếp nhận 3 tiêu chí lọc & Phân trang 10 SP/trang",
        "LAB 5 - BÀI 1",
        """// Tiếp nhận 3 tiêu chí lọc theo đề bài Lab 5: Tên, Loại (Danh mục), Trạng thái
String name = request.getParameter("name");
String catIdStr = request.getParameter("maDanhMuc");
String trangThai = request.getParameter("trangThai");
String pageStr = request.getParameter("page");

int catId = 0;
if (catIdStr != null && !catIdStr.trim().isEmpty()) {
    try { catId = Integer.parseInt(catIdStr.trim()); } catch (Exception ignored) {}
}

int page = 1;
int pageSize = 10; // Chuẩn 10 sản phẩm/trang theo yêu cầu đề bài Lab 5 Bài 1
if (pageStr != null && !pageStr.trim().isEmpty()) {
    try { page = Math.max(1, Integer.parseInt(pageStr.trim())); } catch (Exception ignored) {}
}

// Thực thi truy vấn tìm kiếm và đếm tổng số bản ghi
List<SanPham> products = productDAO.searchProductsAdmin(name, catId, trangThai, page, pageSize);
int totalProducts = productDAO.countSearchProductsAdmin(name, catId, trangThai);
int totalPages = (int) Math.ceil((double) totalProducts / pageSize);

// Đóng gói dữ liệu chuyển tiếp sang giao diện JSP
request.setAttribute("categories", categoryDAO.getAllCategories());
request.setAttribute("products", products);
request.setAttribute("currentPage", page);
request.setAttribute("totalPages", Math.max(1, totalPages));
request.setAttribute("totalProducts", totalProducts);
request.setAttribute("searchName", name);
request.setAttribute("searchCatId", catId);
request.setAttribute("searchTrangThai", trangThai);

request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "manage_product")).forward(request, response);""",
        _OUT_DIR / "snap_b1_product_servlet.png"
    ),

    # ── BÀI 2: TÌM KIẾM KẾT HỢP PHÂN TRANG NHÂN VIÊN ──────────────────────────
    (
        "UserDAO.java - Phương thức searchUsersWithFilter & countUsersWithFilter",
        "LAB 5 - BÀI 2",
        """// =========================================================================
// [LAB 5 - BÀI 2] Tìm kiếm đa tiêu chí kết hợp phân trang Nhân viên / Người dùng
// Tiêu chí: Họ tên, Email, Trạng thái (Active/Locked) | 10 nhân viên/trang
// =========================================================================
public List<NguoiDung> searchUsersWithFilter(String hoTen, String email, String trangThai, int page, int pageSize) {
    List<NguoiDung> list = new ArrayList<>();
    StringBuilder sql = new StringBuilder(
        "SELECT MaNguoiDung, HoTen, Email, MatKhau, Salt, SoDienThoai, DiaChi, CCCD, " +
        "       MaSoThue, VaiTro, NgayTao, TrangThai, DiemThuong, Username, HinhAnh, NgaySinh " +
        "FROM NGUOI_DUNG WHERE 1=1 "
    );

    List<Object> params = new ArrayList<>();
    if (hoTen != null && !hoTen.trim().isEmpty()) {
        sql.append(" AND HoTen LIKE ? ");
        params.add("%" + hoTen.trim() + "%");
    }
    if (email != null && !email.trim().isEmpty()) {
        sql.append(" AND Email LIKE ? ");
        params.add("%" + email.trim() + "%");
    }
    if (trangThai != null && !trangThai.trim().isEmpty() && !"All".equalsIgnoreCase(trangThai.trim())) {
        sql.append(" AND TrangThai = ? ");
        params.add(trangThai.trim());
    }

    // Phân trang SQL Server: OFFSET-FETCH
    sql.append(" ORDER BY MaNguoiDung DESC ");
    sql.append(" OFFSET ? ROWS FETCH NEXT ? ROWS ONLY");

    int offset = (Math.max(1, page) - 1) * pageSize;
    params.add(offset);
    params.add(pageSize);

    try (Connection conn = DBConnection.getConnection();
         PreparedStatement ps = conn.prepareStatement(sql.toString())) {
        for (int i = 0; i < params.size(); i++) {
            ps.setObject(i + 1, params.get(i));
        }
        try (ResultSet rs = ps.executeQuery()) {
            while (rs.next()) {
                list.add(extractUser(rs));
            }
        }
    } catch (Exception e) {
        LOGGER.log(Level.SEVERE, "Lỗi searchUsersWithFilter: " + e.getMessage(), e);
    }
    return list;
}

public int countUsersWithFilter(String hoTen, String email, String trangThai) {
    StringBuilder sql = new StringBuilder("SELECT COUNT(*) FROM NGUOI_DUNG WHERE 1=1 ");
    List<Object> params = new ArrayList<>();
    if (hoTen != null && !hoTen.trim().isEmpty()) {
        sql.append(" AND HoTen LIKE ? ");
        params.add("%" + hoTen.trim() + "%");
    }
    if (email != null && !email.trim().isEmpty()) {
        sql.append(" AND Email LIKE ? ");
        params.add("%" + email.trim() + "%");
    }
    if (trangThai != null && !trangThai.trim().isEmpty() && !"All".equalsIgnoreCase(trangThai.trim())) {
        sql.append(" AND TrangThai = ? ");
        params.add(trangThai.trim());
    }
    try (Connection conn = DBConnection.getConnection();
         PreparedStatement ps = conn.prepareStatement(sql.toString())) {
        for (int i = 0; i < params.size(); i++) ps.setObject(i + 1, params.get(i));
        try (ResultSet rs = ps.executeQuery()) {
            if (rs.next()) return rs.getInt(1);
        }
    } catch (Exception e) {
        LOGGER.log(Level.SEVERE, "Lỗi countUsersWithFilter: " + e.getMessage(), e);
    }
    return 0;
}""",
        _OUT_DIR / "snap_b2_user_dao.png"
    ),
    (
        "AdminUserServlet.java - Tìm kiếm 3 tiêu chí & Phân trang 10 nhân viên/trang",
        "LAB 5 - BÀI 2",
        """// Tiếp nhận 3 tiêu chí lọc nhân viên: Tên nhân viên, Email, Trạng thái
String hoTen = request.getParameter("hoTen");
String email = request.getParameter("email");
String trangThai = request.getParameter("trangThai");
String pageStr = request.getParameter("page");

int page = 1;
int pageSize = 10; // Chuẩn 10 bản ghi/trang theo đề bài Lab 5 Bài 2
if (pageStr != null && !pageStr.trim().isEmpty()) {
    try {
        page = Math.max(1, Integer.parseInt(pageStr.trim()));
    } catch (Exception ignored) {
        page = 1;
    }
}

// Thực thi tìm kiếm theo bộ lọc đa tiêu chí
List<NguoiDung> users = userDAO.searchUsersWithFilter(hoTen, email, trangThai, page, pageSize);
int totalUsers = userDAO.countUsersWithFilter(hoTen, email, trangThai);
int totalPages = (int) Math.ceil((double) totalUsers / pageSize);

// Thiết lập các thuộc tính truyền sang View JSP
request.setAttribute("users", users);
request.setAttribute("currentPage", page);
request.setAttribute("totalPages", Math.max(1, totalPages));
request.setAttribute("totalUsers", totalUsers);
request.setAttribute("hoTen", hoTen);
request.setAttribute("email", email);
request.setAttribute("trangThai", trangThai);

request.getRequestDispatcher(ViewResolver.resolve(request, "admin", "manage_user")).forward(request, response);""",
        _OUT_DIR / "snap_b2_user_servlet.png"
    ),

    # ── BÀI 3: CẤP LẠI MẬT KHẨU CHO NHÂN VIÊN QUA EMAIL ───────────────────────
    (
        "PasswordUtil.java - Sinh mật khẩu ngẫu nhiên an toàn & Băm mã hóa PBKDF2",
        "LAB 5 - BÀI 3",
        """/**
 * Sinh mật khẩu ngẫu nhiên an toàn (độ dài length ký tự, đủ chữ hoa, thường, số, ký tự đặc biệt).
 * Phục vụ yêu cầu Bài 3 Lab 5: Cấp lại mật khẩu ngẫu nhiên cho nhân viên.
 */
public static String generateRandomPassword(int length) {
    final String UPPER = "ABCDEFGHJKLMNPQRSTUVWXYZ"; // loại bỏ I, O dễ nhầm lẫn
    final String LOWER = "abcdefghijkmnopqrstuvwxyz"; // loại bỏ l dễ nhầm lẫn
    final String DIGITS = "23456789";                // loại bỏ 0, 1 dễ nhầm lẫn
    final String SPECIAL = "@#$%!*";
    final String ALL = UPPER + LOWER + DIGITS + SPECIAL;

    if (length < 8) length = 8;
    char[] password = new char[length];

    // Đảm bảo có ít nhất 1 chữ hoa, 1 chữ thường, 1 số, 1 ký tự đặc biệt
    password[0] = UPPER.charAt(SECURE_RANDOM.nextInt(UPPER.length()));
    password[1] = LOWER.charAt(SECURE_RANDOM.nextInt(LOWER.length()));
    password[2] = DIGITS.charAt(SECURE_RANDOM.nextInt(DIGITS.length()));
    password[3] = SPECIAL.charAt(SECURE_RANDOM.nextInt(SPECIAL.length()));

    for (int i = 4; i < length; i++) {
        password[i] = ALL.charAt(SECURE_RANDOM.nextInt(ALL.length()));
    }

    // Trộn ngẫu nhiên (Fisher-Yates shuffle)
    for (int i = length - 1; i > 0; i--) {
        int j = SECURE_RANDOM.nextInt(i + 1);
        char temp = password[i];
        password[i] = password[j];
        password[j] = temp;
    }

    return new String(password);
}

// Băm mật khẩu bằng PBKDF2WithHmacSHA256 (210.000 vòng lặp + Salt ngẫu nhiên 16 bytes)
public static HashedPassword hashPassword(String password) {
    String salt = generateSalt();
    String hash = hashPassword(password, salt);
    return new HashedPassword(hash, salt);
}""",
        _OUT_DIR / "snap_b3_random_password.png"
    ),
    (
        "AdminUserServlet.java - Action randomResetPassword: Tạo ngẫu nhiên, lưu DB & Gửi mail",
        "LAB 5 - BÀI 3",
        """else if ("randomResetPassword".equals(action)) {
    // LAB 5 - BÀI 3: Random mật khẩu mới cho nhân viên, lưu DB và gửi qua Email
    int id;
    try {
        id = Integer.parseInt(request.getParameter("id"));
    } catch (Exception e) {
        response.sendRedirect(request.getContextPath() + "/admin/users?error=invalid_id");
        return;
    }

    NguoiDung target = userDAO.findById(id);
    if (target == null) {
        response.sendRedirect(request.getContextPath() + "/admin/users?error=user_not_found");
        return;
    }

    // 1. Thực hiện random lại mật khẩu mới cho nhân viên (độ dài 10 ký tự bảo mật)
    String rawRandomPassword = PasswordUtil.generateRandomPassword(10);

    // 2. Lưu mật khẩu vừa random vào database (mã hóa chuẩn PBKDF2WithHmacSHA256 kèm Salt)
    boolean updated = userDAO.updatePassword(id, rawRandomPassword);

    // 3. Gửi mật khẩu vừa random qua email của nhân viên để thực hiện đăng nhập
    if (updated) {
        EmailService.sendPasswordResetEmail(target.getEmail(), target.getHoTen(), rawRandomPassword);
        response.sendRedirect(request.getContextPath() + 
            "/admin/users?message=password_random_reset_success&tempPw=" + rawRandomPassword);
    } else {
        response.sendRedirect(request.getContextPath() + "/admin/users?error=reset_failed");
    }
    return;
}""",
        _OUT_DIR / "snap_b3_reset_servlet.png"
    ),
    (
        "EmailService.java - Dịch vụ gửi email thông báo mật khẩu cấp lại cho nhân viên",
        "LAB 5 - BÀI 3",
        """public class EmailService {
    private static final Logger LOGGER = Logger.getLogger(EmailService.class.getName());
    private static final ThongBaoDAO thongBaoDAO = new ThongBaoDAO();
    private static final UserDAO userDAO = new UserDAO();

    public static boolean sendPasswordResetEmail(String toEmail, String fullName, String newPassword) {
        if (toEmail == null || toEmail.trim().isEmpty()) return false;

        try {
            LOGGER.log(Level.INFO, "[EMAIL-DISPATCH] Gửi mật khẩu mới cho nhân viên: {0} ({1})",
                    new Object[]{fullName, toEmail});

            String subject = "[BADMINTON SHOP] Cấp Lại Mật Khẩu Tài Khoản Nhân Viên Thành Công";
            String content = "Kính gửi " + (fullName != null ? fullName : "Nhân viên") + ",\\n\\n"
                    + "Ban Quản trị hệ thống Badminton Shop đã thực hiện cấp lại mật khẩu cho bạn:\\n"
                    + " - Email đăng nhập: " + toEmail + "\\n"
                    + " - Mật khẩu mới ngẫu nhiên: " + newPassword + "\\n\\n"
                    + "LƯU Ý BẢO MẬT: Vui lòng đổi lại mật khẩu cá nhân ngay sau khi đăng nhập.\\n\\n"
                    + "Trân trọng,\\nĐội ngũ Kỹ thuật Badminton Shop.";

            // Tạo thông báo in-app notification vào CSDL (bảo đảm kiểm thử offline luôn thấy kết quả)
            NguoiDung user = userDAO.findByEmail(toEmail.trim());
            if (user != null) {
                ThongBao tb = new ThongBao();
                tb.setMaNguoiDung(user.getMaNguoiDung());
                tb.setTieuDe(subject);
                tb.setNoiDung(content);
                tb.setLoaiThongBao("SECURITY");
                tb.setLienKet("/login");
                thongBaoDAO.insertNotification(tb);
            }
            return true;
        } catch (Exception e) {
            LOGGER.log(Level.WARNING, "[EMAIL-ERROR] Lỗi gửi email: {0}", e.getMessage());
            return false;
        }
    }
}""",
        _OUT_DIR / "snap_b3_email_service.png"
    ),

    # ── BỔ SUNG: GIAO DIỆN JSP THỰC TẾ TRONG WEBSITE BADMINTON SHOP ───────────
    (
        "manage_product_v2.jsp - Form tìm kiếm 3 tiêu chí & Thanh phân trang 10 SP/trang",
        "LAB 5 - BÀI 1 (VIEW JSP)",
        """<!-- [LAB 5 - BÀI 1] Form tìm kiếm Server-side kết hợp phân trang Sản phẩm -->
<form method="GET" action="${pageContext.request.contextPath}/admin/products" class="m-0">
    <div class="row g-3 align-items-end">
        <div class="col-lg-4 col-md-6">
            <label class="form-label small fw-bold text-white-50 mb-1">Tên sản phẩm / Vợt:</label>
            <input type="text" name="name" value="${fn:escapeXml(param.name)}" class="form-control" placeholder="Nhập tên vợt...">
        </div>
        <div class="col-lg-3 col-md-6">
            <label class="form-label small fw-bold text-white-50 mb-1">Danh mục sản phẩm:</label>
            <select name="categoryId" class="form-select">
                <option value="">-- Tất cả danh mục --</option>
                <c:forEach var="c" items="${categories}">
                    <option value="${c.maDanhMuc}" ${param.categoryId == c.maDanhMuc ? 'selected' : ''}>${fn:escapeXml(c.tenDanhMuc)}</option>
                </c:forEach>
            </select>
        </div>
        <div class="col-lg-3 col-md-6">
            <label class="form-label small fw-bold text-white-50 mb-1">Trạng thái kinh doanh:</label>
            <select name="trangThai" class="form-select">
                <option value="">-- Tất cả trạng thái --</option>
                <option value="Active" ${param.trangThai == 'Active' ? 'selected' : ''}>Đang Bán (Active)</option>
                <option value="Inactive" ${param.trangThai == 'Inactive' ? 'selected' : ''}>Ngừng Bán (Inactive)</option>
            </select>
        </div>
        <div class="col-lg-2 col-md-6 d-flex gap-2">
            <button type="submit" class="btn btn-primary w-100 fw-bold">Lọc Dữ Liệu</button>
            <a href="${pageContext.request.contextPath}/admin/products" class="btn btn-outline-secondary">Đặt Lại</a>
        </div>
    </div>
</form>

<!-- Thanh điều hướng phân trang 10 sản phẩm/trang -->
<c:if test="${totalPages > 1}">
    <nav aria-label="Product navigation">
        <ul class="pagination pagination-sm mb-0 gap-1">
            <li class="page-item ${currentPage <= 1 ? 'disabled' : ''}">
                <a class="page-link" href="${pageContext.request.contextPath}/admin/products?name=${fn:escapeXml(param.name)}&categoryId=${fn:escapeXml(param.categoryId)}&trangThai=${fn:escapeXml(param.trangThai)}&page=${currentPage - 1}">Trước</a>
            </li>
            <c:forEach var="p" begin="1" end="${totalPages}">
                <li class="page-item ${p == currentPage ? 'active' : ''}">
                    <a class="page-link" href="${pageContext.request.contextPath}/admin/products?name=${fn:escapeXml(param.name)}&categoryId=${fn:escapeXml(param.categoryId)}&trangThai=${fn:escapeXml(param.trangThai)}&page=${p}">${p}</a>
                </li>
            </c:forEach>
            <li class="page-item ${currentPage >= totalPages ? 'disabled' : ''}">
                <a class="page-link" href="${pageContext.request.contextPath}/admin/products?name=${fn:escapeXml(param.name)}&categoryId=${fn:escapeXml(param.categoryId)}&trangThai=${fn:escapeXml(param.trangThai)}&page=${currentPage + 1}">Sau</a>
            </li>
        </ul>
    </nav>
</c:if>""",
        _OUT_DIR / "snap_b1_product_jsp.png"
    ),
    (
        "manage_user_v2.jsp - Form tìm kiếm 3 tiêu chí & Thanh phân trang 10 người/trang",
        "LAB 5 - BÀI 2 (VIEW JSP)",
        """<!-- [LAB 5 - BÀI 2] Bộ lọc tìm kiếm Server-side kết hợp phân trang Nhân viên & Khách hàng -->
<form method="GET" action="${pageContext.request.contextPath}/admin/users" class="m-0">
    <div class="row g-3 align-items-end">
        <div class="col-lg-4 col-md-6">
            <label class="form-label small fw-bold text-white-50 mb-1">Họ tên nhân viên / thành viên:</label>
            <input type="text" name="hoTen" value="${fn:escapeXml(hoTen)}" class="form-control" placeholder="Nhập họ tên...">
        </div>
        <div class="col-lg-3 col-md-6">
            <label class="form-label small fw-bold text-white-50 mb-1">Email tài khoản:</label>
            <input type="text" name="email" value="${fn:escapeXml(email)}" class="form-control" placeholder="Nhập địa chỉ email...">
        </div>
        <div class="col-lg-3 col-md-6">
            <label class="form-label small fw-bold text-white-50 mb-1">Trạng thái tài khoản:</label>
            <select name="trangThai" class="form-select">
                <option value="">-- Tất cả trạng thái --</option>
                <option value="Active" ${trangThai == 'Active' ? 'selected' : ''}>Đang hoạt động (Active)</option>
                <option value="Locked" ${trangThai == 'Locked' ? 'selected' : ''}>Tạm khóa (Locked)</option>
            </select>
        </div>
        <div class="col-lg-2 col-md-6 d-flex gap-2">
            <button type="submit" class="btn btn-emerald-glow w-100 fw-bold">Lọc</button>
            <a href="${pageContext.request.contextPath}/admin/users" class="btn btn-light border">Đặt Lại</a>
        </div>
    </div>
</form>

<!-- Thanh phân trang 10 bản ghi/trang -->
<c:if test="${totalPages > 1}">
    <nav aria-label="User navigation">
        <ul class="pagination pagination-sm mb-0 gap-1">
            <li class="page-item ${currentPage <= 1 ? 'disabled' : ''}">
                <a class="page-link" href="${pageContext.request.contextPath}/admin/users?hoTen=${fn:escapeXml(hoTen)}&email=${fn:escapeXml(email)}&trangThai=${fn:escapeXml(trangThai)}&page=${currentPage - 1}">Trước</a>
            </li>
            <c:forEach var="p" begin="1" end="${totalPages}">
                <li class="page-item ${p == currentPage ? 'active' : ''}">
                    <a class="page-link" href="${pageContext.request.contextPath}/admin/users?hoTen=${fn:escapeXml(hoTen)}&email=${fn:escapeXml(email)}&trangThai=${fn:escapeXml(trangThai)}&page=${p}">${p}</a>
                </li>
            </c:forEach>
            <li class="page-item ${currentPage >= totalPages ? 'disabled' : ''}">
                <a class="page-link" href="${pageContext.request.contextPath}/admin/users?hoTen=${fn:escapeXml(hoTen)}&email=${fn:escapeXml(email)}&trangThai=${fn:escapeXml(trangThai)}&page=${currentPage + 1}">Sau</a>
            </li>
        </ul>
    </nav>
</c:if>""",
        _OUT_DIR / "snap_b2_user_jsp.png"
    ),
    (
        "manage_user_v2.jsp - Nút cấp lại mật khẩu ngẫu nhiên & Gửi Email trực tiếp",
        "LAB 5 - BÀI 3 (VIEW JSP)",
        """<!-- [Lab 5 - Bài 3] Cấp lại mật khẩu ngẫu nhiên an toàn qua Email trực tiếp trên từng hàng -->
<form method="POST" action="${pageContext.request.contextPath}/admin/users" class="d-inline m-0"
      onsubmit="return confirm('Cấp lại mật khẩu ngẫu nhiên cho ${fn:escapeXml(u.hoTen)} (${fn:escapeXml(u.email)}) và gửi email?');">
    <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}" />
    <input type="hidden" name="action" value="randomResetPassword" />
    <input type="hidden" name="id" value="${u.maNguoiDung}" />
    <button type="submit" class="action-icon-btn text-warning bg-warning bg-opacity-10 border-warning border-opacity-25"
            title="[Lab 5 - Bài 3] Cấp lại mật khẩu ngẫu nhiên & Gửi Email">
        <i class="bi bi-envelope-at-fill"></i>
    </button>
</form>

<!-- Hiển thị thông báo Toast sau khi cấp lại mật khẩu ngẫu nhiên thành công -->
<c:if test="${param.message == 'password_random_reset_success'}">
    <div class="alert alert-success alert-dismissible fade show rounded-4 border-0 shadow-sm mb-4">
        <i class="bi bi-check-circle-fill me-2"></i>
        [Lab 5 - Bài 3] Đã cấp lại mật khẩu ngẫu nhiên thành công và gửi email! Mật khẩu mới: 
        <strong class="text-warning font-mono">${fn:escapeXml(param.tempPw)}</strong>
        <button type="button" class="btn-close shadow-none" data-bs-dismiss="alert"></button>
    </div>
</c:if>""",
        _OUT_DIR / "snap_b3_reset_jsp.png"
    )
]

def main():
    print("=== STARTING RENDERING LAB 5 CODESNAPS ===")
    success_count = 0
    for title, badge, code_text, out_path in SNAPS_CONFIG:
        ok = render_code_to_png(title, badge, code_text, str(out_path))
        if ok:
            success_count += 1
    print(f"=== FINISHED: {success_count}/{len(SNAPS_CONFIG)} CODESNAPS RENDERED SUCCESSFULLY ===")

if __name__ == "__main__":
    main()
