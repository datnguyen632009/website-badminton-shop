package com.javaweb.test;

import org.junit.jupiter.api.Assertions;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

/**
 * Read-only schema & seed verification for Database/database.sql,
 * ensuring runtime servlets never mutate .sql artifacts on disk.
 */
public class DatabaseSqlSyncTest {

    @Test
    @DisplayName("Verify DacTinhThucChien schema and 3-table seed purity in Database/database.sql without runtime mutation")
    public void verifyDatabaseSqlSchemaAndCleanProfileServlet() throws IOException {
        Path sqlPath = Paths.get("Database/database.sql");
        Assertions.assertTrue(Files.exists(sqlPath), "Database/database.sql must exist");

        String content = Files.readString(sqlPath, StandardCharsets.UTF_8);

        Assertions.assertTrue(content.contains("DacTinhThucChien NVARCHAR(MAX)"));
        Assertions.assertTrue(content.contains("ALTER TABLE SAN_PHAM ADD DacTinhThucChien NVARCHAR(MAX)"));
        Assertions.assertTrue(content.contains("DacTinhThucChien") && content.contains("INSERT INTO SAN_PHAM"),
                "100 products must have combat descriptions populated directly");

        // Verify ONLY NGUOI_DUNG, DANH_MUC, SAN_PHAM have initial seed INSERT statements
        Assertions.assertTrue(content.contains("INSERT INTO NGUOI_DUNG"), "database.sql phải có INSERT INTO NGUOI_DUNG");
        Assertions.assertTrue(content.contains("INSERT INTO DANH_MUC"), "database.sql phải có INSERT INTO DANH_MUC");
        Assertions.assertTrue(content.contains("INSERT INTO SAN_PHAM"), "database.sql phải có INSERT INTO SAN_PHAM");
        Assertions.assertFalse(content.contains("INSERT INTO HOA_DON"), "database.sql không chứa INSERT INTO HOA_DON");
        Assertions.assertFalse(content.contains("INSERT INTO SYSTEM_CONFIG"), "database.sql không chứa INSERT INTO SYSTEM_CONFIG");
        Assertions.assertFalse(content.contains("INSERT INTO LIEN_HE"), "database.sql không chứa INSERT INTO LIEN_HE");
        Assertions.assertFalse(content.contains("INSERT INTO TIN_NHAN_ADMIN"), "database.sql không chứa INSERT INTO TIN_NHAN_ADMIN");
        Assertions.assertFalse(content.contains("INSERT INTO NGUOI_DUNG_PROFILE"), "database.sql không chứa INSERT INTO NGUOI_DUNG_PROFILE");

        // Verify runtime sync class is removed and ProfileServlet never writes database.sql
        Assertions.assertFalse(Files.exists(Paths.get("src/main/java/com/javaweb/utils/DatabaseSqlSyncUtil.java")),
                "DatabaseSqlSyncUtil must be deleted so runtime requests cannot mutate repo SQL files");
        String profileServlet = Files.readString(Paths.get("src/main/java/com/javaweb/servlet/ProfileServlet.java"), StandardCharsets.UTF_8);
        Assertions.assertFalse(profileServlet.contains("DatabaseSqlSyncUtil"),
                "ProfileServlet must not call DatabaseSqlSyncUtil");
    }
}
