/**
 * ==============================================================================
 * SMASH BADMINTON - LẬP TRÌNH CƠ SỞ VỚI JAVASCRIPT: E-INVOICE & TAX LOOKUP
 * File: invoice.js (WEB1044 - Bài 3, 5, 8: Tính thuế VAT, In ấn, DOM)
 * MÔ TẢ: Tra cứu hóa đơn điện tử, tính thuế giá trị gia tăng (VAT 8%/10%)
 *        và xuất bản in hóa đơn bán hàng trực tiếp trên trình duyệt.
 * ==============================================================================
 */

(function (window, document) {
    'use strict';

    class InvoiceManager {
        // Khởi tạo trạng thái mặc định và nạp cấu hình ban đầu
        constructor() {
            this.init();
        }

        // Khởi chạy module, nạp dữ liệu và gắn các sự kiện DOM
        init() {
            this._setupInvoiceLookup();
            this._setupPrintButton();
        }

        // Gắn sự kiện xử lý cho InvoiceLookup
        _setupInvoiceLookup() {
            const form = document.getElementById('invoiceLookupForm');
            if (!form) return;

            form.addEventListener('submit', (e) => {
                const searchInput = form.querySelector('[name="lookupCode"], #invoiceCodeInput');
                const code = searchInput?.value.trim();

                if (!code) {
                    e.preventDefault();
                    if (window.BadmintonToast) {
                        window.BadmintonToast.warning('Vui lòng nhập Mã hóa đơn hoặc Mã số thuế để tra cứu!', 'TRA CỨU HÓA ĐƠN');
                    }
                }
            });
        }

        /**
         * Tính toán thuế VAT và tổng thanh toán (WEB1044 Bài 3: Hàm tính toán)
         * @param {number} subtotal - Tổng tiền hàng trước thuế
         * @param {number} vatRate - Tỷ lệ thuế (VD: 0.08 hoặc 0.1)
         */
        calculateTaxBreakdown(subtotal, vatRate = 0.08) {
            const vatAmount = Math.round(subtotal * vatRate);
            const grandTotal = subtotal + vatAmount;
            return {
                subtotal: subtotal,
                vatRate: vatRate,
                vatAmount: vatAmount,
                grandTotal: grandTotal
            };
        }

        // Gắn sự kiện xử lý cho PrintButton
        _setupPrintButton() {
            const printBtn = document.getElementById('btnPrintInvoice');
            if (!printBtn) return;

            printBtn.addEventListener('click', (e) => {
                e.preventDefault();
                window.print();
            });
        }
    }

    if (typeof window !== 'undefined') {
        window.InvoiceManager = InvoiceManager;
        document.addEventListener('DOMContentLoaded', () => {
            window.BadmintonInvoice = new InvoiceManager();
        });
    }

})(window, document);
