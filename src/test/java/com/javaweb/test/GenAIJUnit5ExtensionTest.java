package com.javaweb.test;

import com.javaweb.utils.ValidationUtils;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Nested;
import org.junit.jupiter.api.Tag;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;

import java.math.BigDecimal;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Suite kiểm thử minh chứng thực hành Gen AI trong JUnit 5 (SOF309 - Môn Kiểm thử nâng cao cùng AI).
 * Hiện thực hóa 100% các chuẩn mực giáo trình từ các mục:
 * - 6.2. Quy trình ứng dụng Gen AI trong JUnit (5 bước đề xuất)
 * - 6.3. Prompt mẫu sử dụng ChatGPT để sinh JUnit (@ParameterizedTest & @ValueSource)
 * - 6.4. Prompt AI cho Exception Test (assertThrows & kiểm tra thông báo ngoại lệ)
 */
@Tag("smoke")
@DisplayName("SOF309 - Minh Chứng Thực Hành Ứng Dụng Gen AI Trong JUnit 5 (Mục 6.2 - 6.3 - 6.4)")
public class GenAIJUnit5ExtensionTest {

    // =========================================================================
    // PHẦN A: BÀI HỌC THAM CHIẾU GIÁO TRÌNH (TOY MODELS THEO ẢNH MẪU 6.3 & 6.4)
    // =========================================================================

    public static class App {
        public static boolean isEvenNumber(int input) {
            return input % 2 == 0;
        }

        public static int divide(int a, int b) {
            if (b == 0) {
                throw new IllegalArgumentException("Invalid divisor");
            }
            return a / b;
        }
    }

    @Nested
    @DisplayName("6.3. Bài học tham chiếu: Kiểm thử số chẵn (@ParameterizedTest & @ValueSource)")
    class SampleCurriculumParameterizedTest {

        @ParameterizedTest(name = "Kiểm thử số chẵn hợp lệ (Input = {0})")
        @ValueSource(ints = { -4, -2, 0, 2, 4, 100 })
        @DisplayName("Kiểm tra các số chẵn (âm, 0, dương) phải trả về true")
        void testIsEvenNumber_ValidEvens_ShouldReturnTrue(int input) {
            assertTrue(App.isEvenNumber(input), "Số " + input + " phải là số chẵn");
        }

        @ParameterizedTest(name = "Kiểm thử số lẻ (Input = {0})")
        @ValueSource(ints = { -5, -1, 1, 3, 99 })
        @DisplayName("Kiểm tra các số lẻ (âm, dương) phải trả về false")
        void testIsEvenNumber_Odds_ShouldReturnFalse(int input) {
            assertFalse(App.isEvenNumber(input), "Số " + input + " phải là số lẻ");
        }
    }

    @Nested
    @DisplayName("6.4. Bài học tham chiếu: Exception Test phép chia (assertThrows)")
    class SampleCurriculumExceptionTest {

        @Test
        @DisplayName("1. Kiểm thử phép chia hợp lệ")
        void testDivide_ValidInputs_ShouldReturnQuotient() {
            int result = App.divide(10, 2);
            assertEquals(5, result, "10 chia 2 phải bằng 5");
        }

        @Test
        @DisplayName("2-5. Kiểm thử trường hợp chia cho 0 sử dụng assertThrows() và kiểm tra message")
        void testDivide_DivideByZero_ShouldThrowIllegalArgumentException() {
            // Sử dụng assertThrows kiểm tra đúng kiểu IllegalArgumentException
            IllegalArgumentException exception = assertThrows(
                    IllegalArgumentException.class,
                    () -> App.divide(10, 0),
                    "Phép chia cho 0 bắt buộc phải ném ra IllegalArgumentException"
            );

            // Kiểm tra thông điệp ngoại lệ chính xác
            assertEquals("Invalid divisor", exception.getMessage(),
                    "Thông điệp ngoại lệ phải là 'Invalid divisor'");
        }
    }

    // =========================================================================
    // PHẦN B: HIỆN THỰC HÓA 100% TRÊN HỆ THỐNG THỰC TẾ BADMINTON SHOP
    // =========================================================================

    /**
     * Logic nghiệp vụ tính toán dòng sản phẩm giỏ hàng có ràng buộc ngoại lệ chặt chẽ.
     */
    public static class CartCalculationEngine {
        public static BigDecimal calculateItemSubtotal(BigDecimal unitPrice, int quantity) {
            if (unitPrice == null || unitPrice.compareTo(BigDecimal.ZERO) <= 0) {
                throw new IllegalArgumentException("Đơn giá sản phẩm phải lớn hơn 0");
            }
            if (quantity <= 0) {
                throw new IllegalArgumentException("Số lượng đặt hàng phải lớn hơn 0");
            }
            return unitPrice.multiply(BigDecimal.valueOf(quantity));
        }
    }

    @Nested
    @DisplayName("6.3. Thực tế BadmintonShop: Tham số hóa xác thực số lượng mua hàng (@ParameterizedTest)")
    class RealSystemParameterizedValidationTest {

        @ParameterizedTest(name = "Kiểm thử số lượng hợp lệ [1..99] (Input = {0})")
        @ValueSource(ints = { 1, 2, 5, 10, 50, 99 })
        @DisplayName("Quy tắc BR-CART-01: Số lượng trong khoảng [1..99] phải hợp lệ")
        void testValidQuantities_ShouldReturnTrue(int qty) {
            assertTrue(ValidationUtils.isValidQuantity(qty),
                    "Số lượng mua " + qty + " nằm trong hạn mức cho phép (1 đến 99)");
        }

        @ParameterizedTest(name = "Kiểm thử giá trị biên và bất hợp lệ (Input = {0})")
        @ValueSource(ints = { -10, -1, 0, 100, 999 })
        @DisplayName("Quy tắc BR-CART-01: Số lượng <= 0 hoặc > 99 phải bị từ chối")
        void testInvalidQuantities_ShouldReturnFalse(int qty) {
            assertFalse(ValidationUtils.isValidQuantity(qty),
                    "Số lượng " + qty + " không hợp lệ, hệ thống phải từ chối thêm vào giỏ hàng");
        }
    }

    @Nested
    @DisplayName("6.4. Thực tế BadmintonShop: Exception Test tính tiền giỏ hàng (assertThrows)")
    class RealSystemExceptionTest {

        @Test
        @DisplayName("Kiểm thử tính thành tiền hợp lệ cho vợt Yonex Astrox 100 ZZ")
        void testCalculateItemSubtotal_ValidInputs_ShouldReturnCorrectTotal() {
            BigDecimal price = new BigDecimal("4150000.00");
            int quantity = 2;

            BigDecimal subtotal = CartCalculationEngine.calculateItemSubtotal(price, quantity);
            assertEquals(new BigDecimal("8300000.00"), subtotal,
                    "Tổng tiền 2 cây vợt Yonex (4,150,000 đ) phải là 8,300,000 đ");
        }

        @Test
        @DisplayName("Kiểm thử ngoại lệ khi số lượng mua <= 0 - Bắt buộc ném IllegalArgumentException")
        void testCalculateItemSubtotal_QuantityZeroOrNegative_ShouldThrowException() {
            BigDecimal price = new BigDecimal("4150000.00");

            // Kiểm tra số lượng = 0
            IllegalArgumentException exZero = assertThrows(
                    IllegalArgumentException.class,
                    () -> CartCalculationEngine.calculateItemSubtotal(price, 0),
                    "Số lượng = 0 bắt buộc phải ném IllegalArgumentException"
            );
            assertEquals("Số lượng đặt hàng phải lớn hơn 0", exZero.getMessage());

            // Kiểm tra số lượng âm (-3)
            IllegalArgumentException exNegative = assertThrows(
                    IllegalArgumentException.class,
                    () -> CartCalculationEngine.calculateItemSubtotal(price, -3),
                    "Số lượng âm (-3) bắt buộc phải ném IllegalArgumentException"
            );
            assertEquals("Số lượng đặt hàng phải lớn hơn 0", exNegative.getMessage());
        }

        @Test
        @DisplayName("Kiểm thử ngoại lệ khi đơn giá <= 0 hoặc null - Bắt buộc ném IllegalArgumentException")
        void testCalculateItemSubtotal_InvalidPrice_ShouldThrowException() {
            // Giá âm (-100,000 đ)
            IllegalArgumentException exPriceNeg = assertThrows(
                    IllegalArgumentException.class,
                    () -> CartCalculationEngine.calculateItemSubtotal(new BigDecimal("-100000.00"), 1)
            );
            assertEquals("Đơn giá sản phẩm phải lớn hơn 0", exPriceNeg.getMessage());

            // Giá null
            IllegalArgumentException exPriceNull = assertThrows(
                    IllegalArgumentException.class,
                    () -> CartCalculationEngine.calculateItemSubtotal(null, 1)
            );
            assertEquals("Đơn giá sản phẩm phải lớn hơn 0", exPriceNull.getMessage());
        }
    }
}
