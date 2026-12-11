# Y5 & Y6 — TÍCH HỢP GITHUB ACTIONS CI/CD & MINH CHỨNG AI (SOF309)

> Tài liệu bổ sung cho giai đoạn **Y5** (và bảng minh chứng **Y6** phần GitHub Actions), giữ nguyên hoàn toàn file báo cáo Giai đoạn 1 (`SOF309_AssignmentGD1_TD1666.docx` từ Y1 đến Y4).

---

## 1. Thành phần đã triển khai cho Y5 trong dự án

1. **Cấu hình `.gitignore`** (`d:\website badminton\.gitignore`):
   - Loại trừ thư mục build (`target/`), file IDE (`.idea/`, `.vscode/`, `.settings/`), log và file tạm (`*.log`, `~$*.docx`, `screenshots/`, `test-output/`) trước khi đưa toàn bộ mã nguồn lên GitHub.
2. **Phân nhóm Smoke Test (`@Tag("smoke")`) trong JUnit 5**:
   - Gắn nhãn `@Tag("smoke")` cho 6 lớp Unit Test cốt lõi chạy nhanh, không phụ thuộc SQL Server cục bộ hay trình duyệt:
     - `CartCalculationTest.java`
     - `PasswordUtilTest.java`
     - `FlashSaleDiscountTest.java`
     - `CSRFUtilsTest.java`
     - `SecurityValidationTest.java`
     - `GenAIJUnit5ExtensionTest.java`
   - Hỗ trợ chạy riêng nhóm smoke bằng lệnh: `mvn test -B -Dgroups=smoke`.
3. **Tích hợp ExtentReports 5 tự động xuất báo cáo HTML**:
   - Bổ sung dependency `com.aventstack:extentreports:5.1.2` trong `pom.xml`.
   - Tạo `ExtentReportListener.java` (`src/test/java/com/javaweb/test/ExtentReportListener.java`) và đăng ký SPI qua `src/test/resources/META-INF/services/org.junit.platform.launcher.TestExecutionListener`.
   - Mỗi lần chạy `mvn test` tự động sinh `target/extent-report/ExtentReport.html` song song với `target/surefire-reports/`.
4. **GitHub Actions Workflow** (`.github/workflows/ci-tests.yml`):
   - **Tự động chạy khi `push` hoặc `pull_request`** vào nhánh `main`, `master`, `develop`.
   - **Hỗ trợ chạy theo nhóm `smoke`** qua `-Dgroups=smoke` và `workflow_dispatch` (chọn `smoke` hoặc `all-unit`).
   - **Upload Report lên GitHub Actions Artifacts** (`actions/upload-artifact@v4`, `if: always()`) bao gồm `target/extent-report/ExtentReport.html` và `target/surefire-reports/`.

---

## 2. Minh chứng sử dụng AI cho GitHub Actions (Y6)

- **Prompt sử dụng**:
  > *"Viết GitHub Actions workflow cho dự án Java 21 Maven (JUnit 5 + Maven Surefire + ExtentReports) với 3 yêu cầu: (1) tự động chạy test khi push/pull_request vào main/master/develop; (2) hỗ trợ chạy nhóm smoke bằng JUnit 5 `@Tag("smoke")` qua `-Dgroups=smoke` và `workflow_dispatch`; (3) upload báo cáo Extent Report (`target/extent-report/`) và Surefire (`target/surefire-reports/`) lên GitHub Actions Artifacts bằng `actions/upload-artifact@v4`."*
- **Giải thích luồng Workflow (`.github/workflows/ci-tests.yml`)**:
  - `on: [push, pull_request, workflow_dispatch]`: Kích hoạt tự động khi có mã mới hoặc khi người dùng chạy tay trên tab Actions của GitHub.
  - Job `smoke-tests` (trên `ubuntu-latest`, JDK 21 Temurin, bật cache Maven): chạy `mvn test -B -Dgroups=smoke` để kiểm tra nhanh các luồng cốt lõi, sau đó upload `badmintonshop-smoke-test-reports`.
  - Job `build-and-offline-unit-tests` (`needs: smoke-tests`): đóng gói WAR và chạy các Unit Test không phụ thuộc SQL Server cục bộ / Tomcat, sau đó upload `badmintonshop-full-unit-reports`.

---

## 3. Hướng dẫn đưa toàn bộ source code lên GitHub

Vì thư mục dự án cục bộ chưa khởi tạo Git repository và chưa gắn remote GitHub, thực hiện các bước sau tại `d:\website badminton`:

```powershell
git init
git add .
git commit -m "feat(ci): add Y5 GitHub Actions workflow, smoke tags, and ExtentReports"
git branch -M main
git remote add origin https://github.com/<TEN_TAI_KHOAN>/<TEN_REPO>.git
git push -u origin main
```

Sau khi push, vào tab **Actions** trên GitHub để xem workflow `BadmintonShop CI/CD Automated Testing (SOF309 Y5)` tự động chạy và tải báo cáo tại mục **Artifacts** (`badmintonshop-smoke-test-reports` / `badmintonshop-full-unit-reports`).
