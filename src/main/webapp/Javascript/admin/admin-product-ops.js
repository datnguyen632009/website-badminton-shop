/**
 * ==============================================================================
 * SMASH BADMINTON - LẬP TRÌNH CƠ SỞ VỚI JAVASCRIPT: ADMIN PRODUCT OPS
 * File: admin-product-ops.js
 * Quản trị sản phẩm, kéo thả upload ảnh (FileReader API), cảnh báo tồn kho thấp
 * và tính tổng định giá hàng tồn kho (WEB1044 Bài 2, 5, 6, 8).
 * ==============================================================================
 */

(function (root, factory) {
    if (typeof module !== 'undefined' && module.exports) {
        module.exports = factory();
        return;
    }
    if (root.__SMASH_JS_ADMIN_PRODUCT_OPS_LOADED__) return;
    root.__SMASH_JS_ADMIN_PRODUCT_OPS_LOADED__ = true;
    const api = factory();
    if (typeof window !== 'undefined') {
        root.AdminProductOps = api;
        // Thực thi xử lý cho hàm boot
        const boot = () => { if (!root.SmashAdminProductOps) root.SmashAdminProductOps = new api(); };
        if (typeof document !== 'undefined') { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot(); }
    }
})(typeof globalThis !== 'undefined' ? globalThis : (typeof window !== 'undefined' ? window : this), function () {
    'use strict';

class AdminProductOps {
    // Khởi tạo trạng thái mặc định và nạp cấu hình ban đầu
    constructor() {
        this.products = [];
        this.init();
    }

    // Khởi chạy module, nạp dữ liệu và gắn các sự kiện DOM
    init() {
        if (typeof document === 'undefined') return;
        this.bindImageDropzone();
        this.bindStockWatchdog();
        this.bindQuickPriceEditor();
    }

    // Tính toán giá trị TotalInventoryValue
    calculateTotalInventoryValue(productList = []) {
        if (!Array.isArray(productList)) return 0;
        return productList.reduce((sum, p) => {
            const price = Number(p.price) || 0;
            const stock = Number(p.stock) || 0;
            return sum + (price * stock);
        }, 0);
    }

    // Lọc và tìm kiếm LowStockProducts
    filterLowStockProducts(productList = [], threshold = 5) {
        if (!Array.isArray(productList)) return [];
        return productList.filter(p => (Number(p.stock) || 0) <= threshold);
    }

    // Gắn sự kiện xử lý cho ImageDropzone
    bindImageDropzone() {
        const dropzone = document.getElementById('adminImageDropzone');
        const fileInput = document.getElementById('adminProductFileInput');
        const previewImg = document.getElementById('adminProductPreviewImg');

        if (!dropzone || !fileInput) return;

        ['dragenter', 'dragover'].forEach(evt => {
            dropzone.addEventListener(evt, (e) => {
                e.preventDefault();
                dropzone.classList.add('border-primary', 'bg-dark');
            });
        });

        ['dragleave', 'drop'].forEach(evt => {
            dropzone.addEventListener(evt, (e) => {
                e.preventDefault();
                dropzone.classList.remove('border-primary', 'bg-dark');
            });
        });

        dropzone.addEventListener('drop', (e) => {
            const files = e.dataTransfer.files;
            if (files && files[0]) {
                fileInput.files = files;
                this.renderImagePreview(files[0], previewImg);
            }
        });

        fileInput.addEventListener('change', (e) => {
            if (e.target.files && e.target.files[0]) {
                this.renderImagePreview(e.target.files[0], previewImg);
            }
        });
    }

    // Tạo và cập nhật hiển thị ImagePreview
    renderImagePreview(file, imgElement) {
        if (!file || !imgElement) return;
        if (!file.type.startsWith('image/')) {
            if (window.BadmintonToast) window.BadmintonToast.warning('Vui lòng chỉ chọn tệp hình ảnh (.jpg, .png, .webp)!', 'TẢI ẢNH');
            return;
        }

        const reader = new FileReader();
        reader.onload = (e) => {
            imgElement.src = e.target.result;
            imgElement.style.display = 'block';
            if (window.BadmintonToast) window.BadmintonToast.info('Đã tải xem trước hình ảnh vợt thành công!', 'HÌNH ẢNH');
        };
        reader.onerror = () => {
            if (window.BadmintonToast) window.BadmintonToast.error('Không thể đọc tệp hình ảnh. Vui lòng thử lại!', 'LỖI TẢI ẢNH');
        };
        reader.readAsDataURL(file);
    }

    // Gắn sự kiện xử lý cho StockWatchdog
    bindStockWatchdog() {
        const stockCells = document.querySelectorAll('.product-stock-cell, [data-stock]');
        stockCells.forEach(cell => {
            const stockVal = Number(cell.getAttribute('data-stock') || cell.textContent.replace(/[^\d]/g, '')) || 0;
            if (stockVal <= 5) {
                cell.classList.add('text-danger', 'fw-bold');
                cell.innerHTML += ` <span class="badge bg-danger rounded-pill small ms-1">Sắp hết hàng</span>`;
            }
        });
    }

    // Gắn sự kiện xử lý cho QuickPriceEditor
    bindQuickPriceEditor() {
        document.addEventListener('dblclick', (e) => {
            const priceCell = e.target.closest('.quick-editable-price');
            if (!priceCell) return;

            const currentPrice = Number(priceCell.getAttribute('data-price')) || 0;
            const newPriceStr = prompt('Nhập giá bán mới (VND):', currentPrice);
            if (newPriceStr !== null) {
                const newPrice = Number(newPriceStr);
                if (!isNaN(newPrice) && newPrice > 0) {
                    priceCell.setAttribute('data-price', newPrice);
                    priceCell.textContent = new Intl.NumberFormat('vi-VN').format(newPrice) + ' đồng';
                    if (window.BadmintonToast) window.BadmintonToast.success(`Đã cập nhật giá mới: ${newPrice} đồng`, 'CẬP NHẬT GIÁ');
                } else {
                    if (window.BadmintonToast) window.BadmintonToast.warning('Giá bán nhập vào không hợp lệ!', 'LỖI NHẬP LIỆU');
                }
            }
        });
    }
}

    AdminProductOps.AdminProductOps = AdminProductOps; AdminProductOps.default = AdminProductOps; return AdminProductOps;
});
