package com.javaweb.test;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.stream.Collectors;
import java.util.stream.Stream;

import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * Full-Site Automated Audit Test verifying:
 * 1. Zero broken routes across all JSP href/action links against ALL @WebServlet patterns across src/main/java.
 * 2. Zero duplicate @WebServlet url-patterns across all packages (prevents Tomcat context startup failure).
 * 3. NewsServlet (/news) & WishlistServlet (/wishlist) in com.javaweb.controller wire DAO + ViewResolver + Dual-Mode AJAX.
 * 4. Zero missing csrfToken on state-changing POST forms (including Admin Warranty V1 & V2).
 */
public class FullSiteNavigationAndCsrfAuditTest {

    private static final Path JAVA_SRC_DIR = Paths.get("src/main/java");
    private static final Path CONTROLLER_DIR = Paths.get("src/main/java/com/javaweb/controller");
    private static final Path WEBAPP_DIR = Paths.get("src/main/webapp");

    private static final Pattern WEB_SERVLET_PATTERN = Pattern.compile("@WebServlet\\s*\\([^)]*\\)", Pattern.DOTALL);
    private static final Pattern URL_LITERAL_PATTERN = Pattern.compile("\"(/[^\"]*)\"");
    private static final Pattern JSP_ROUTE_PATTERN = Pattern.compile(
            "(?:href|action)=\"\\$\\{pageContext\\.request\\.contextPath\\}(/[^\"?#\\$\\{'\\s]*)\"");
    private static final Pattern POST_FORM_PATTERN = Pattern.compile(
            "<form\\b[^>]*method\\s*=\\s*[\"']POST[\"'][^>]*>.*?</form>",
            Pattern.CASE_INSENSITIVE | Pattern.DOTALL);
    private static final Pattern CSRF_INPUT_PATTERN = Pattern.compile(
            "name\\s*=\\s*[\"'](?:csrfToken|_csrf)[\"']",
            Pattern.CASE_INSENSITIVE);

    @Test
    @DisplayName("AUDIT-01: Controller NewsServlet (/news) and WishlistServlet (/wishlist) exist with full DAO, ViewResolver & AJAX toggle support")
    void testNewsAndWishlistControllersComplete() throws IOException {
        Path newsServlet = CONTROLLER_DIR.resolve("NewsServlet.java");
        Path wishlistServlet = CONTROLLER_DIR.resolve("WishlistServlet.java");

        assertTrue(Files.exists(newsServlet), "controller/NewsServlet.java must exist");
        assertTrue(Files.exists(wishlistServlet), "controller/WishlistServlet.java must exist");

        assertFalse(Files.exists(Paths.get("src/main/java/com/javaweb/servlet/NewsServlet.java")),
                "Duplicate servlet/NewsServlet.java must NOT exist");
        assertFalse(Files.exists(Paths.get("src/main/java/com/javaweb/servlet/WishlistServlet.java")),
                "Duplicate servlet/WishlistServlet.java must NOT exist");

        String newsSrc = readUtf8(newsServlet);
        assertTrue(newsSrc.contains("\"/news\""), "NewsServlet must map /news");
        assertTrue(newsSrc.contains("TinTucDAO"), "NewsServlet must use TinTucDAO");

        String wishSrc = readUtf8(wishlistServlet);
        assertTrue(wishSrc.contains("\"/wishlist\""), "WishlistServlet must map /wishlist");
        assertTrue(wishSrc.contains("SanPhamYeuThichDAO"), "WishlistServlet must use SanPhamYeuThichDAO");
        assertTrue(wishSrc.contains("\"toggle\""), "WishlistServlet must support action=toggle");
        assertTrue(wishSrc.contains("AjaxResponseUtil.writeSuccess"), "WishlistServlet must support Dual-Mode AJAX JSON");
    }

    @Test
    @DisplayName("AUDIT-02: Zero broken href/action routes across ALL JSP files compared to ALL @WebServlet mappings")
    void testZeroBrokenRoutesAcrossAllJsps() throws IOException {
        Set<String> servletPatterns = collectAllServletPatterns();
        List<String> broken = new ArrayList<>();

        for (Path jsp : collectFilesWithExtension(WEBAPP_DIR, ".jsp")) {
            String content = readUtf8(jsp);
            Matcher matcher = JSP_ROUTE_PATTERN.matcher(content);
            while (matcher.find()) {
                String route = matcher.group(1);
                if (!matchesAnyPattern(route, servletPatterns)) {
                    broken.add(WEBAPP_DIR.relativize(jsp) + " -> " + route);
                }
            }
        }

        assertTrue(broken.isEmpty(), "Found broken JSP navigation routes with no matching Servlet: " + broken);
    }

    @Test
    @DisplayName("AUDIT-03: Zero POST forms missing csrfToken across ALL views (including manage_warranty V1 & V2)")
    void testZeroPostFormsMissingCsrfToken() throws IOException {
        List<String> missingCsrf = new ArrayList<>();

        for (Path jsp : collectFilesWithExtension(WEBAPP_DIR.resolve("views"), ".jsp")) {
            String content = readUtf8(jsp);
            Matcher matcher = POST_FORM_PATTERN.matcher(content);
            while (matcher.find()) {
                String formHtml = matcher.group();
                if (!CSRF_INPUT_PATTERN.matcher(formHtml).find()) {
                    missingCsrf.add(WEBAPP_DIR.relativize(jsp).toString());
                }
            }
        }

        assertTrue(missingCsrf.isEmpty(), "Found POST forms missing csrfToken hidden input: " + missingCsrf);
    }

    @Test
    @DisplayName("AUDIT-04: Wishlist AJAX heart toggle in product_list V1/V2 attaches CSRF token and news V1/V2 guard against null noiDung")
    void testWishlistCsrfFetchAndNewsNullSafety() throws IOException {
        List<String> productListJsps = Arrays.asList(
                "views/client/product_list_v1.jsp",
                "views/client/product_list_v2.jsp"
        );
        for (String listJsp : productListJsps) {
            String src = readUtf8(WEBAPP_DIR.resolve(listJsp));
            assertTrue(src.contains("X-CSRF-TOKEN"), listJsp + " must send X-CSRF-TOKEN header on /wishlist POST");
            assertTrue(src.contains("X-Requested-With"), listJsp + " must send X-Requested-With header on /wishlist POST");
        }

        List<String> newsJsps = Arrays.asList(
                "views/client/news_v1.jsp",
                "views/client/news_v2.jsp"
        );
        for (String newsJsp : newsJsps) {
            String src = readUtf8(WEBAPP_DIR.resolve(newsJsp));
            assertTrue(src.contains("test=\"${not empty item.noiDung}\""),
                    newsJsp + " must guard item.noiDung against null before calling replaceAll/substring");
        }
    }

    @Test
    @DisplayName("AUDIT-05: Zero duplicate @WebServlet url-patterns across ALL Java packages (prevents Tomcat startup failure)")
    void testZeroDuplicateServletUrlMappings() throws IOException {
        Map<String, String> ownerByPattern = new HashMap<>();
        List<String> duplicates = new ArrayList<>();

        for (Path javaFile : collectFilesWithExtension(JAVA_SRC_DIR, ".java")) {
            String src = readUtf8(javaFile);
            Matcher annMatcher = WEB_SERVLET_PATTERN.matcher(src);
            while (annMatcher.find()) {
                Matcher urlMatcher = URL_LITERAL_PATTERN.matcher(annMatcher.group());
                while (urlMatcher.find()) {
                    String pat = urlMatcher.group(1);
                    String rel = JAVA_SRC_DIR.relativize(javaFile).toString();
                    String prev = ownerByPattern.putIfAbsent(pat, rel);
                    if (prev != null && !prev.equals(rel)) {
                        duplicates.add(pat + " -> [" + prev + " AND " + rel + "]");
                    }
                }
            }
        }

        assertTrue(duplicates.isEmpty(), "Found duplicate @WebServlet URL patterns that break Tomcat startup: " + duplicates);
    }

    private Set<String> collectAllServletPatterns() throws IOException {
        Set<String> patterns = new HashSet<>();
        for (Path javaFile : collectFilesWithExtension(JAVA_SRC_DIR, ".java")) {
            String src = readUtf8(javaFile);
            Matcher annMatcher = WEB_SERVLET_PATTERN.matcher(src);
            while (annMatcher.find()) {
                Matcher urlMatcher = URL_LITERAL_PATTERN.matcher(annMatcher.group());
                while (urlMatcher.find()) {
                    patterns.add(urlMatcher.group(1));
                }
            }
        }
        return patterns;
    }

    private List<Path> collectFilesWithExtension(Path rootDir, String extension) throws IOException {
        try (Stream<Path> stream = Files.walk(rootDir)) {
            return stream
                    .filter(p -> p.toString().endsWith(extension))
                    .collect(Collectors.toList());
        }
    }

    private String readUtf8(Path path) throws IOException {
        return new String(Files.readAllBytes(path), StandardCharsets.UTF_8);
    }

    private boolean matchesAnyPattern(String route, Set<String> patterns) {
        if (route == null || route.isEmpty() || "/".equals(route)) {
            return true;
        }
        if (route.startsWith("/assets/") || route.startsWith("/Javascript/") || route.startsWith("/js/") || route.startsWith("/css/")
                || route.startsWith("/images/") || route.startsWith("/uploads/")) {
            return true;
        }
        if (Files.exists(WEBAPP_DIR.resolve(route.substring(1)))) {
            return true;
        }
        for (String pat : patterns) {
            if (route.equals(pat)) {
                return true;
            }
            if (pat.endsWith("/*")) {
                String prefix = pat.substring(0, pat.length() - 2);
                if (route.equals(prefix) || route.startsWith(prefix + "/")) {
                    return true;
                }
            }
        }
        return false;
    }
}
