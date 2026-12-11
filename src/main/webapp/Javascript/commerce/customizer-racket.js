/**
 * ==============================================================================
 * SMASH BADMINTON - LẬP TRÌNH CƠ SỞ VỚI JAVASCRIPT: RACKET CUSTOMIZER PRO
 * File: customizer-racket.js
 * Cấu hình căng cước đa cấp, tính toán chi phí phụ kiện & kiểm soát mức căng
 * an toàn cho khung vợt (WEB1044 Bài 1, 3, 5, 6).
 * ==============================================================================
 */

(function (root, factory) {
    if (typeof module !== 'undefined' && module.exports) {
        module.exports = factory();
        return;
    }
    if (root.__SMASH_JS_CUSTOMIZER_RACKET_LOADED__) return;
    root.__SMASH_JS_CUSTOMIZER_RACKET_LOADED__ = true;
    const api = factory();
    if (typeof window !== 'undefined') {
        root.RacketCustomizer = api;
        // Thực thi xử lý cho hàm boot
        const boot = () => { if (!root.SmashCustomizer) root.SmashCustomizer = new api(); };
        if (typeof document !== 'undefined') { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot(); }
    }
})(typeof globalThis !== 'undefined' ? globalThis : (typeof window !== 'undefined' ? window : this), function () {
    'use strict';

class RacketCustomizer {
    // Khởi tạo trạng thái mặc định và nạp cấu hình ban đầu
    constructor(basePrice = 2000000, maxSafeTension = 12.5) {
        this.basePrice = Math.max(0, Number(basePrice) || 0);
        this.maxSafeTension = Number(maxSafeTension) || 12.5; // Đơn vị: kg
        this.selectedString = { name: 'Yonex BG65 (Bền bỉ)', fee: 120000 };
        this.selectedTension = 10.5; // Mức căng tiêu chuẩn
        this.selectedGrip = { name: 'Quấn cán cao su Yonex AC102EX', fee: 35000 };
        this.hasLogoStencil = true;
        this.stencilFee = 20000;

        this.init();
    }

    // Khởi chạy module, nạp dữ liệu và gắn các sự kiện DOM
    init() {
        if (typeof document === 'undefined') return;
        this.bindCustomizerControls();
        this.calculateAndRender();
    }

    // Tính toán giá trị Total
    calculateTotal() {
        let total = this.basePrice + this.selectedString.fee + this.selectedGrip.fee;
        if (this.hasLogoStencil) {
            total += this.stencilFee;
        }
        return total;
    }

    // Đọc và lấy dữ liệu FormattedTotal
    getFormattedTotal() {
        return new Intl.NumberFormat('vi-VN').format(this.calculateTotal()) + ' đồng';
    }

    // Cập nhật và đồng bộ Tension
    setTension(tensionKg) {
        const val = Number(tensionKg);
        if (isNaN(val) || val < 8.0 || val > 14.0) {
            if (typeof window !== 'undefined' && window.BadmintonToast) {
                window.BadmintonToast.warning('Mức căng cước chỉ cho phép từ 8.0kg đến 14.0kg.', 'CĂNG CƯỚC');
            }
            return false;
        }

        this.selectedTension = val;
        if (val > this.maxSafeTension) {
            if (typeof window !== 'undefined' && window.BadmintonToast) {
                window.BadmintonToast.warning(
                    `Mức căng ${val}kg vượt khuyến nghị an toàn (${this.maxSafeTension}kg). Thợ đan vợt sẽ kiểm tra trợ lực khung trước khi căng!`,
                    'CẢNH BÁO MỨC CĂNG'
                );
            }
        }
        this.calculateAndRender();
        return true;
    }

    // Cập nhật và đồng bộ String
    setString(name, fee) {
        this.selectedString = { name, fee: Math.max(0, Number(fee) || 0) };
        this.calculateAndRender();
    }

    // Cập nhật và đồng bộ Grip
    setGrip(name, fee) {
        this.selectedGrip = { name, fee: Math.max(0, Number(fee) || 0) };
        this.calculateAndRender();
    }

    // Thực thi xử lý cho hàm toggleStencil
    toggleStencil(enabled) {
        this.hasLogoStencil = Boolean(enabled);
        this.calculateAndRender();
    }

    // Gắn sự kiện xử lý cho CustomizerControls
    bindCustomizerControls() {
        const tensionInput = document.getElementById('customTensionRange') || document.querySelector('[name="tension"]');
        if (tensionInput) {
            tensionInput.addEventListener('input', (e) => {
                this.setTension(e.target.value);
            });
        }

        const stringRadios = document.querySelectorAll('input[name="customStringType"]');
        stringRadios.forEach(radio => {
            radio.addEventListener('change', (e) => {
                const name = e.target.getAttribute('data-name') || e.target.value;
                const fee = Number(e.target.getAttribute('data-fee')) || 0;
                this.setString(name, fee);
            });
        });

        const stencilCheckbox = document.getElementById('chkStencilLogo');
        if (stencilCheckbox) {
            stencilCheckbox.addEventListener('change', (e) => {
                this.toggleStencil(e.target.checked);
            });
        }
    }

    // Tính toán giá trị AndRender
    calculateAndRender() {
        if (typeof document === 'undefined') return;
        const totalEl = document.getElementById('customizerTotalPriceDisplay');
        const tensionLabel = document.getElementById('customizerTensionLabel');

        if (totalEl) totalEl.textContent = this.getFormattedTotal();
        if (tensionLabel) tensionLabel.textContent = `${this.selectedTension} kg (${Math.round(this.selectedTension * 2.20462)} lbs)`;
    }
}

    RacketCustomizer.RacketCustomizer = RacketCustomizer; RacketCustomizer.default = RacketCustomizer; return RacketCustomizer;
});
