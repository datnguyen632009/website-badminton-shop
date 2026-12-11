package com.javaweb.utils;

import jakarta.servlet.http.Part;
import java.io.File;
import java.io.IOException;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardCopyOption;
import java.util.Arrays;
import java.util.List;
import java.util.UUID;

/**
 * Tiện ích xử lý lưu trữ tệp tin tải lên (File Upload) an toàn, chống lỗ hổng Path Traversal.
 * Hỗ trợ lưu trữ hình ảnh danh mục, sản phẩm và hóa đơn trong Website Badminton Shop.
 */
public final class FileUtil {

    private static final List<String> ALLOWED_IMAGE_EXTENSIONS = Arrays.asList(".jpg", ".jpeg", ".png", ".webp", ".gif");

    private FileUtil() {
        // Utility class
    }

    /**
     * Trích xuất phần mở rộng của tệp tin (ví dụ: .jpg, .png).
     */
    public static String getExtension(String fileName) {
        if (fileName == null || !fileName.contains(".")) {
            return "";
        }
        return fileName.substring(fileName.lastIndexOf(".")).toLowerCase();
    }

    /**
     * Kiểm tra tệp tin tải lên có phải là định dạng hình ảnh hợp lệ không.
     */
    public static boolean isImageFile(String fileName) {
        String ext = getExtension(fileName);
        return ALLOWED_IMAGE_EXTENSIONS.contains(ext);
    }

    /**
     * Lưu trữ tệp tin Part vào thư mục đích trên máy chủ với tên tệp ngẫu nhiên chống trùng lặp.
     * @return Tên tệp tin đã lưu hoặc null nếu không thành công.
     */
    public static String saveFile(Part part, String uploadDir) throws IOException {
        if (part == null || part.getSize() == 0) {
            return null;
        }

        String submittedFileName = Paths.get(part.getSubmittedFileName()).getFileName().toString();
        String ext = getExtension(submittedFileName);
        if (!isImageFile(submittedFileName)) {
            throw new IllegalArgumentException("Định dạng tệp không được hỗ trợ: " + ext);
        }

        File targetFolder = new File(uploadDir);
        if (!targetFolder.exists()) {
            targetFolder.mkdirs();
        }

        String uniqueFileName = UUID.randomUUID().toString().replace("-", "") + ext;
        Path targetPath = targetFolder.toPath().resolve(uniqueFileName).normalize();

        // Chống lỗ hổng Path Traversal
        if (!targetPath.startsWith(targetFolder.toPath())) {
            throw new SecurityException("Phát hiện nguy cơ tấn công Path Traversal trong tên tệp: " + submittedFileName);
        }

        try (InputStream input = part.getInputStream()) {
            Files.copy(input, targetPath, StandardCopyOption.REPLACE_EXISTING);
        }

        return uniqueFileName;
    }
}
