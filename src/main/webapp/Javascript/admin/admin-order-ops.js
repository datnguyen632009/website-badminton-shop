/**
 * ==============================================================================
 * SMASH BADMINTON - LẬP TRÌNH CƠ SỞ VỚI JAVASCRIPT: ADMIN ORDER OPS
 * File: admin-order-ops.js
 * Quản trị quy trình xử lý đơn hàng, in vận đơn nhiệt, cập nhật trạng thái
 * thời gian thực và thống kê danh sách (WEB1044 Bài 2, 5, 6, 8).
 * ==============================================================================
 */

(function (root, factory) {
    if (typeof module !== 'undefined' && module.exports) {
        module.exports = factory();
        return;
    }
    if (root.__SMASH_JS_ADMIN_ORDER_OPS_LOADED__) return;
    root.__SMASH_JS_ADMIN_ORDER_OPS_LOADED__ = true;
    const api = factory();
    if (typeof window !== 'undefined') {
        root.AdminOrderOps = api;
        // Thực thi xử lý cho hàm boot
        const boot = () => { if (!root.SmashAdminOrderOps) root.SmashAdminOrderOps = new api(); };
        if (typeof document !== 'undefined') { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot(); }
    }
})(typeof globalThis !== 'undefined' ? globalThis : (typeof window !== 'undefined' ? window : this), function () {
    'use strict';

class AdminOrderOps {
    // Khởi tạo trạng thái mặc định và nạp cấu hình ban đầu
    constructor() {
        this.statusWorkflow = ['CHO_XAC_NHAN', 'DA_XAC_NHAN', 'DANG_GIAO', 'DA_GIAO', 'DA_HUY'];
        this._pendingOrders = new Set();
        this.init();
    }

    // Khởi chạy module, nạp dữ liệu và gắn các sự kiện DOM
    init() {
        if (typeof document === 'undefined') return;
        this.bindStatusUpdateButtons();
        this.bindPrintSlipButtons();
    }

    // Lọc và tìm kiếm OrdersByStatus
    filterOrdersByStatus(orders = [], targetStatus = 'DA_XAC_NHAN') {
        if (!Array.isArray(orders)) return [];
        return orders.filter(o => o.status === targetStatus);
    }

    // Lọc và tìm kiếm OrdersByCustomer
    filterOrdersByCustomer(orders = [], keyword = '') {
        if (!Array.isArray(orders) || !keyword) return orders || [];
        const clean = keyword.toLowerCase().trim();
        return orders.filter(o => {
            const name = (o.customerName || o.customer?.fullName || '').toLowerCase();
            const phone = (o.phone || o.customer?.phone || '').toLowerCase();
            return name.includes(clean) || phone.includes(clean);
        });
    }

    // Xác định đường dẫn gốc (contextPath) cho các lời gọi API
    _resolveContextPath() {
        if (typeof window !== 'undefined' && window.APP_CONFIG && typeof window.APP_CONFIG.BASE_URL === 'string') {
            return window.APP_CONFIG.BASE_URL;
        }
        if (typeof document !== 'undefined') {
            const meta = document.querySelector('meta[name="context-path"]');
            if (meta && typeof meta.content === 'string') {
                return meta.content.replace(/\/$/, '');
            }
            const scriptEl = document.querySelector('script[src*="/Javascript/"], script[src*="/Javascript/"], script[src*="/js/"], script[src*="/javascript/"], script[src*="/assets/js/"]');
            const rawSrc = scriptEl ? (scriptEl.getAttribute('src') || '') : '';
            const match = rawSrc.match(/^(?:https?:\/\/[^/]+)?(\/[^/?#]+)?\/(?:Javascript|js|javascript|assets)\//);
            if (match) {
                return match[1] || '';
            }
        }
        return (typeof window !== 'undefined' && window.location && window.location.pathname.startsWith('/badmintonshop.vn'))
            ? '/badmintonshop.vn' : '';
    }

    // Trích xuất mã bảo mật CSRF token phục vụ yêu cầu POST/AJAX
    _getCsrfToken() {
        if (typeof window !== 'undefined' && window.ApiService && typeof window.ApiService.getCsrfToken === 'function') {
            return window.ApiService.getCsrfToken();
        }
        if (typeof document !== 'undefined') {
            const input = document.querySelector('input[name="csrfToken"], input[name="_csrf"], meta[name="csrf-token"]');
            if (input) {
                return input.value || input.getAttribute('content') || '';
            }
        }
        return '';
    }

    // Gửi yêu cầu cập nhật trạng thái lên máy chủ và đồng bộ giao diện
    async updateStatus(orderId, newStatus) {
        if (!orderId || !newStatus) return false;
        const lockKey = String(orderId);
        if (this._pendingOrders.has(lockKey)) return false;
        this._pendingOrders.add(lockKey);

        const controller = typeof AbortController !== 'undefined' ? new AbortController() : null;
        const timeoutId = controller ? setTimeout(() => controller.abort(), 15000) : null;
        try {
            const contextPath = this._resolveContextPath();
            const csrfToken = this._getCsrfToken();
            const headers = {
                'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8',
                'X-Requested-With': 'XMLHttpRequest'
            };
            if (csrfToken) {
                headers['X-CSRF-TOKEN'] = csrfToken;
            }
            const params = new URLSearchParams({
                action: 'updateStatus',
                id: String(orderId),
                status: newStatus
            });
            if (csrfToken) {
                params.append('csrfToken', csrfToken);
            }
            const response = await fetch(`${contextPath}/admin/orders`, {
                method: 'POST',
                headers: headers,
                body: params,
                signal: controller ? controller.signal : undefined
            });

            const payload = await response.json().catch(() => null);
            if (response.ok && (!payload || payload.success !== false)) {
                if (window.BadmintonToast) {
                    window.BadmintonToast.success(`Đơn hàng #${orderId} đã chuyển sang trạng thái: ${newStatus}`, 'CẬP NHẬT ĐƠN HÀNG');
                }
                this.updateRowStatusDOM(orderId, newStatus);
                return true;
            } else {
                const msg = (payload && (payload.message || payload.error?.message)) || `HTTP ${response.status}`;
                throw new Error(msg);
            }
        } catch (err) {
            if (window.ErrorHandler) {
                window.ErrorHandler.handle(err, 'AdminOrderOps');
            }
            return false;
        } finally {
            this._pendingOrders.delete(lockKey);
            if (timeoutId) clearTimeout(timeoutId);
        }
    }

    // Cập nhật và đồng bộ RowStatusDOM
    updateRowStatusDOM(orderId, newStatus) {
        const row = document.querySelector(`[data-order-id="${orderId}"]`)?.closest('tr');
        if (row) {
            const badge = row.querySelector('.order-status-badge, .badge');
            if (badge) {
                badge.textContent = newStatus;
                badge.className = `badge ${newStatus === 'DA_HUY' ? 'bg-danger' : newStatus === 'DA_GIAO' ? 'bg-success' : 'bg-primary'}`;
            }
        }
    }

    // Thực thi xử lý cho hàm printPackingSlip
    printPackingSlip(orderData) {
        if (!orderData) return;
        const printWindow = window.open('', '_blank', 'width=800,height=600');
        if (!printWindow) {
            if (window.BadmintonToast) {
                window.BadmintonToast.warning('Trình duyệt đã chặn cửa sổ in phiếu. Vui lòng cho phép popup để in!', 'IN PHIẾU');
            }
            return;
        }

        // Mã hóa ký tự HTML đặc biệt an toàn trước khi đưa vào DOM
        const esc = (v) => String(v ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
        printWindow.document.write(`
            <!DOCTYPE html>
            <html>
            <head>
                <title>Phiếu Giao Hàng - #${esc(orderData.id || 'ORDER')}</title>
                <style>
                    body { font-family: system-ui, -apple-system, sans-serif; padding: 24px; color: #1e293b; }
                    .header { text-align: center; border-bottom: 2px dashed #94a3b8; padding-bottom: 12px; margin-bottom: 16px; }
                    .title { font-size: 1.4rem; font-weight: bold; margin: 0; }
                    .meta-row { display: flex; justify-content: space-between; margin-bottom: 8px; font-size: 0.95rem; }
                    .table { width: 100%; border-collapse: collapse; margin-top: 16px; }
                    .table th, .table td { border: 1px solid #cbd5e1; padding: 8px 12px; text-align: left; }
                    .total { text-align: right; font-size: 1.2rem; font-weight: bold; margin-top: 16px; }
                </style>
            </head>
            <body>
                <div class="header">
                    <h2 class="title">🏸 SMASH BADMINTON SHOP 2026</h2>
                    <p style="margin: 4px 0;">PHIẾU XUẤT KHO & GIAO HÀNG HỎA TỐC</p>
                </div>
                <div class="meta-row"><span>Mã đơn hàng: <strong>#${esc(orderData.id || '')}</strong></span><span>Ngày: <strong>${new Date().toLocaleDateString('vi-VN')}</strong></span></div>
                <div class="meta-row"><span>Khách hàng: <strong>${esc(orderData.customerName || 'Khách vãng lai')}</strong></span><span>SĐT: <strong>${esc(orderData.phone || '')}</strong></span></div>
                <p>Địa chỉ giao hàng: <strong>${esc(orderData.address || 'Tại cửa hàng')}</strong></p>
                <div class="total">Tổng thanh toán: ${new Intl.NumberFormat('vi-VN').format(orderData.total || 0)} đồng</div>
                <script>window.onload = function() { window.print(); };</script>
            </body>
            </html>
        `);
        printWindow.document.close();
    }

    // Gắn sự kiện xử lý cho StatusUpdateButtons
    bindStatusUpdateButtons() {
        document.addEventListener('click', (e) => {
            const btn = e.target.closest('[data-order-action]');
            if (!btn) return;

            e.preventDefault();
            const action = btn.getAttribute('data-order-action');
            const orderId = btn.getAttribute('data-order-id');

            if (action && orderId) {
                this.updateStatus(orderId, action);
            }
        });
    }

    // Gắn sự kiện xử lý cho PrintSlipButtons
    bindPrintSlipButtons() {
        document.addEventListener('click', (e) => {
            const btn = e.target.closest('[data-action="print-order-slip"]');
            if (!btn) return;

            e.preventDefault();
            const orderData = {
                id: btn.getAttribute('data-order-id') || '1001',
                customerName: btn.getAttribute('data-customer') || 'Nguyễn Tiến Đạt',
                phone: btn.getAttribute('data-phone') || '0914340309',
                address: btn.getAttribute('data-address') || 'Đà Nẵng',
                total: Number(btn.getAttribute('data-total')) || 2070000
            };
            this.printPackingSlip(orderData);
        });
    }
}

    AdminOrderOps.AdminOrderOps = AdminOrderOps; AdminOrderOps.default = AdminOrderOps; return AdminOrderOps;
});
