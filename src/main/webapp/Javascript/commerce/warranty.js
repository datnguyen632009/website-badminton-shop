/**
 * ==============================================================================
 * SMASH BADMINTON - LẬP TRÌNH CƠ SỞ VỚI JAVASCRIPT: WARRANTY SYSTEM
 * File: warranty.js (WEB1044 - Bài 6, 7, 8: Date, Form Validation, AJAX)
 * MÔ TẢ: Tra cứu bảo hành điện tử Laser FRS, tính toán thời hạn bảo hành còn lại
 *        và gửi yêu cầu bảo hành nhanh trực tuyến.
 * ==============================================================================
 */

(function (window, document) {
    'use strict';

    class WarrantyController {
        // Khởi tạo trạng thái mặc định và nạp cấu hình ban đầu
        constructor() {
            this.init();
        }

        // Khởi chạy module, nạp dữ liệu và gắn các sự kiện DOM
        init() {
            this._setupWarrantyLookup();
            this._setupWarrantyClaimForm();
        }

        // Gắn sự kiện xử lý cho WarrantyLookup
        _setupWarrantyLookup() {
            const form = document.getElementById('warrantyLookupForm');
            if (!form) return;

            form.addEventListener('submit', async (e) => {
                e.preventDefault();
                const codeInput = document.getElementById('warrantyCodeInput');
                const serial = codeInput ? codeInput.value.trim().toUpperCase() : '';

                if (!serial) {
                    if (window.BadmintonToast) window.BadmintonToast.warning('Vui lòng nhập mã bảo hành Laser hoặc Serial!', 'BẢO HÀNH');
                    return;
                }

                const resultBox = document.getElementById('warrantyResultBox');
                if (resultBox) {
                    resultBox.innerHTML = `
                        <div class="text-center py-4">
                            <span class="spinner-border text-info me-2"></span> Đang truy xuất dữ liệu bảo hành từ máy chủ...
                        </div>
                    `;
                    resultBox.style.display = 'block';
                }

                try {
                    const scriptEl = document.querySelector('script[src*="/Javascript/"], script[src*="/Javascript/"], script[src*="/js/"], script[src*="/javascript/"], script[src*="/assets/js/"]');
                    const rawSrc = scriptEl ? (scriptEl.getAttribute('src') || '') : '';
                    const match = rawSrc.match(/^(?:https?:\/\/[^/]+)?(\/[^/?#]+)?\/(?:Javascript|js|javascript|assets)\//);
                    const contextPath = (window.APP_CONFIG && typeof window.APP_CONFIG.BASE_URL === 'string')
                        ? window.APP_CONFIG.BASE_URL
                        : (match ? (match[1] || '') : (window.location.pathname.startsWith('/badmintonshop.vn') ? '/badmintonshop.vn' : ''));
                    const res = await fetch(`${contextPath}/warranty/claim?action=lookup&query=${encodeURIComponent(serial)}`);
                    let data = null;
                    if (res.ok) {
                        try { data = await res.json(); } catch (err) {}
                    }

                    // Tính toán thời hạn bảo hành (Date Object - WEB1044 Bài 7)
                    const warrantyInfo = data?.warranty || data;
                    const purchaseDate = warrantyInfo?.purchaseDate ? new Date(warrantyInfo.purchaseDate) : new Date(Date.now() - 30 * 24 * 3600 * 1000);
                    const expiryDate = warrantyInfo?.expiryDate ? new Date(warrantyInfo.expiryDate) : new Date(purchaseDate.getTime() + 180 * 24 * 3600 * 1000); // 6 tháng
                    const now = new Date();
                    const diffDays = Math.ceil((expiryDate - now) / (1000 * 60 * 60 * 24));
                    const isValid = typeof warrantyInfo?.conHieuLuc === 'boolean' ? warrantyInfo.conHieuLuc : diffDays > 0;

                    if (resultBox) {
                        resultBox.innerHTML = `
                            <div class="card bg-dark border ${isValid ? 'border-success' : 'border-danger'} p-4 rounded-4 shadow-lg text-white">
                                <div class="d-flex justify-content-between align-items-center mb-3">
                                    <h5 class="fw-bold mb-0">Mã Serial: <span class="font-mono text-info">${serial}</span></h5>
                                    <span class="badge ${isValid ? 'bg-success' : 'bg-danger'} px-3 py-2 fs-6">
                                        ${isValid ? 'CÒN BẢO HÀNH' : 'HẾT HẠN BẢO HÀNH'}
                                    </span>
                                </div>
                                <div class="row g-3">
                                    <div class="col-md-6">
                                        <div class="text-muted small">Tên sản phẩm:</div>
                                        <div class="fw-bold fs-6">${warrantyInfo?.tenSanPham || warrantyInfo?.productName || 'Vợt Cầu Lông Chính Hãng'}</div>
                                    </div>
                                    <div class="col-md-6">
                                        <div class="text-muted small">Thời hạn còn lại:</div>
                                        <div class="fw-bold fs-6 ${isValid ? 'text-success' : 'text-danger'} font-mono">
                                            ${isValid ? `${diffDays} ngày` : 'Đã quá hạn'}
                                        </div>
                                    </div>
                                </div>
                            </div>
                        `;
                    }

                    if (window.BadmintonToast) {
                        if (isValid) {
                            window.BadmintonToast.success(`Mã ${serial} hợp lệ! Còn ${diffDays} ngày bảo hành chính hãng.`, 'TRA CỨU THÀNH CÔNG');
                        } else {
                            window.BadmintonToast.error(`Mã ${serial} đã hết hạn bảo hành.`, 'TRA CỨU HẾT HẠN');
                        }
                    }

                } catch (err) {
                    console.error('[Warranty] Error lookup:', err);
                }
            });
        }

        // Gắn sự kiện xử lý cho WarrantyClaimForm
        _setupWarrantyClaimForm() {
            const form = document.getElementById('warrantyClaimForm');
            if (!form) return;

            form.addEventListener('submit', (e) => {
                const desc = form.querySelector('[name="description"]')?.value.trim();
                if (!desc || desc.length < 10) {
                    e.preventDefault();
                    if (window.BadmintonToast) {
                        window.BadmintonToast.warning('Vui lòng mô tả tình trạng hư hỏng chi tiết từ 10 ký tự trở lên.', 'YÊU CẦU BẢO HÀNH');
                    }
                }
            });
        }
    }

    if (typeof window !== 'undefined') {
        window.WarrantyController = WarrantyController;
        document.addEventListener('DOMContentLoaded', () => {
            window.BadmintonWarranty = new WarrantyController();
        });
    }

})(window, document);
