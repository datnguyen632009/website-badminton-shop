(function (root, factory) {
    const api = factory(root);
    if (typeof module !== 'undefined' && module.exports) {
        module.exports = api;
        return;
    }
    if (root.__SMASH_CART_PAGE_LOADED__) return;
    root.__SMASH_CART_PAGE_LOADED__ = true;

    root.SmashCartPage = api;
    root.applyCartCouponCode = api.applyCartCouponCode;
    root.showCouponToast5s = api.showCouponToast5s;
    root.hideCouponToast5s = api.hideCouponToast5s;
    root.dismissCartToast5s = api.dismissCartToast5s;
    root.showCartSuccessToast5s = api.showCartSuccessToast5s;
    root.animatePriceNumber = api.animatePriceNumber;
    root.recalculateCartTotals = api.recalculateCartTotals;

    if (typeof document !== 'undefined') {
        // Thực thi xử lý cho hàm boot
        const boot = () => api.init();
        if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
        else boot();
    }
})(typeof globalThis !== 'undefined' ? globalThis : (typeof window !== 'undefined' ? window : this), function (root) {
    'use strict';

    let couponToastTimer = null;
    let isApplyingCoupon = false;
    const SYSTEM_COUPONS = {};

    // Mã hóa ký tự HTML đặc biệt an toàn trước khi đưa vào DOM
    function esc(v) {
        return String(v ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    }

    // Lấy đường dẫn gốc (contextPath) của ứng dụng web
    function getContextPath() {
        if (root.BadmintonEngine && root.BadmintonEngine.getContextPath) return root.BadmintonEngine.getContextPath();
        const meta = typeof document !== 'undefined' ? document.querySelector('meta[name="context-path"]') : null;
        return meta && meta.content ? meta.content.replace(/\/$/, '') : '';
    }

    // Trích xuất mã bảo mật CSRF token từ DOM hoặc meta tag
    function getCsrfToken() {
        const el = typeof document !== 'undefined' ? document.querySelector('input[name="csrfToken"], meta[name="csrf-token"]') : null;
        const wrap = typeof document !== 'undefined' ? document.getElementById('cartServerCouponsDataV1') || document.getElementById('cartServerCouponsDataV2') : null;
        return (el && (el.value || el.content)) || (wrap && wrap.getAttribute('data-csrf-token')) || '';
    }

    // Ẩn hoặc đóng CouponToast5s
    function hideCouponToast5s() {
        const toast = document.getElementById('couponToast5s');
        if (!toast) return;
        toast.style.animation = 'slideOutToast 0.3s cubic-bezier(0.16, 1, 0.3, 1) forwards';
        setTimeout(() => { toast.style.display = 'none'; toast.style.animation = ''; }, 300);
    }

    // Hiển thị hoặc kích hoạt CouponToast5s
    function showCouponToast5s(title, htmlMessage) {
        const toast = document.getElementById('couponToast5s');
        const titleEl = document.getElementById('couponToastTitle');
        const bodyEl = document.getElementById('couponToastBody');
        const fill = document.getElementById('couponToastProgress');
        if (!toast) return;
        if (couponToastTimer) clearTimeout(couponToastTimer);
        if (titleEl) titleEl.textContent = String(title ?? '');
        if (bodyEl) bodyEl.innerHTML = htmlMessage;
        toast.style.display = 'block';
        if (fill) {
            fill.style.animation = 'none';
            void fill.offsetHeight;
            fill.style.animation = 'toastCountdown 5s linear forwards';
        }
        couponToastTimer = setTimeout(hideCouponToast5s, 5000);
    }

    // Thực thi xử lý cho hàm animatePriceNumber
    function animatePriceNumber(element, startVal, endVal, isUp, duration = 380) {
        if (!element) return;
        const diff = endVal - startVal;
        if (diff === 0) return;
        element.classList.remove('price-roll-up', 'price-roll-down');
        void element.offsetWidth;
        element.classList.add(isUp ? 'price-roll-up' : 'price-roll-down');
        const startTime = performance.now();
        // Thực thi xử lý cho hàm formatVN
        const formatVN = (num) => new Intl.NumberFormat('vi-VN').format(Math.round(num)) + ' đồng';
        // Thực thi xử lý cho hàm step
        function step(now) {
            const p = Math.min((now - startTime) / duration, 1);
            const val = startVal + diff * (1 - Math.pow(1 - p, 3));
            element.innerText = formatVN(val);
            if (p < 1) requestAnimationFrame(step);
            else {
                element.innerText = formatVN(endVal);
                setTimeout(() => element.classList.remove('price-roll-up', 'price-roll-down'), 400);
            }
        }
        requestAnimationFrame(step);
    }

    // Tính toán lại tạm tính, chiết khấu và tổng tiền thanh toán
    function recalculateCartTotals(isUp) {
        let subtotal = 0, totalCount = 0;
        document.querySelectorAll('.cart-table-row').forEach((r) => {
            const price = Number(r.querySelector('.item-unit-price')?.getAttribute('data-price')) || 0;
            const qty = Number(r.querySelector('.qty-input')?.value) || 0;
            subtotal += price * qty;
            totalCount += qty;
        });
        const subtotalEl = document.getElementById('cartSubtotalDisplay');
        const oldSub = parseInt(subtotalEl?.innerText.replace(/[^\d]/g, '') || '0', 10);
        animatePriceNumber(subtotalEl, oldSub, subtotal, isUp);

        const pctEl = document.getElementById('cartDiscountPercentDisplay');
        const percent = pctEl && pctEl.innerText ? (parseInt(pctEl.innerText, 10) || 0) : 0;
        let discountAmount = 0;
        if (percent > 0) {
            discountAmount = Math.round(subtotal * (percent / 100));
            const discEl = document.getElementById('cartDiscountAmountDisplay');
            if (discEl) discEl.innerText = '-' + new Intl.NumberFormat('vi-VN').format(discountAmount) + ' đồng';
        }
        const grandEl = document.getElementById('cartGrandTotalDisplay');
        const oldGrand = parseInt(grandEl?.innerText.replace(/[^\d]/g, '') || '0', 10);
        animatePriceNumber(grandEl, oldGrand, Math.max(0, subtotal - discountAmount), isUp);

        document.querySelectorAll('.cart-badge, .header-cart-badge, #cartCountBadge').forEach((b) => {
            b.textContent = totalCount;
            b.style.display = totalCount > 0 ? 'inline-flex' : 'none';
        });
    }

    // Cập nhật và đồng bộ CartQuantityAjax
    async function syncCartQuantityAjax(productId, quantity) {
        const controller = typeof AbortController !== 'undefined' ? new AbortController() : null;
        const timeoutId = controller ? setTimeout(() => controller.abort(), 15000) : null;
        try {
            const csrfToken = getCsrfToken();
            const res = await fetch(getContextPath() + '/cart', {
                method: 'POST',
                headers: { 'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8', 'X-Requested-With': 'XMLHttpRequest', 'X-CSRF-TOKEN': csrfToken },
                body: new URLSearchParams({ action: 'update', productId: String(productId), quantity: String(quantity), csrfToken }),
                signal: controller ? controller.signal : undefined
            });
            if (!res.ok) throw new Error('HTTP ' + res.status);
            return res;
        } catch (e) {
            console.warn('[Cart] Lỗi đồng bộ ngầm:', e);
        } finally {
            if (timeoutId) clearTimeout(timeoutId);
        }
    }

    // Kiểm tra và áp dụng mã giảm giá cho giỏ hàng hiện tại
    async function applyCartCouponCode() {
        if (isApplyingCoupon) return;
        const input = document.getElementById('cartCouponInput');
        if (!input) return;
        const rawCode = input.value.trim().toUpperCase();
        if (!rawCode) {
            showCouponToast5s('⚠️ Thông Báo Voucher', 'Vui lòng nhập mã khuyến mãi để nhận ưu đãi!');
            input.focus();
            return;
        }
        isApplyingCoupon = true;
        let subtotal = parseInt(document.getElementById('cartSubtotalDisplay')?.innerText.replace(/[^\d]/g, '') || '0', 10);
        if (!subtotal || isNaN(subtotal) || subtotal <= 0) {
            const wrap = document.getElementById('cartServerCouponsDataV1') || document.getElementById('cartServerCouponsDataV2');
            subtotal = wrap ? Number(wrap.getAttribute('data-total-price')) || 0 : 0;
        }
        if (!subtotal || isNaN(subtotal) || subtotal <= 0) subtotal = 3300000;

        let discountInfo = null;
        const controller = typeof AbortController !== 'undefined' ? new AbortController() : null;
        const timeoutId = controller ? setTimeout(() => controller.abort(), 15000) : null;
        try {
            const resp = await fetch(getContextPath() + '/cart?action=validate-coupon&code=' + encodeURIComponent(rawCode), {
                signal: controller ? controller.signal : undefined
            });
            if (resp.ok) {
                const data = await resp.json();
                if (data && data.success) discountInfo = data;
                else if (data && !data.success && data.message) { showCouponToast5s('⚠️ Mã Không Hợp Lệ', esc(data.message)); return; }
            }
        } catch (e) {
            console.warn('Live coupon API check fallback to local dictionary:', e);
        } finally {
            if (timeoutId) clearTimeout(timeoutId);
            isApplyingCoupon = false;
        }

        if (!discountInfo && SYSTEM_COUPONS[rawCode]) discountInfo = SYSTEM_COUPONS[rawCode];
        if (!discountInfo) {
            showCouponToast5s('⚠️ Không Tìm Thấy Mã', 'Mã ưu đãi <strong>' + esc(rawCode) + '</strong> không tồn tại trong cơ sở dữ liệu hoặc đã hết hạn!');
            return;
        }
        if (discountInfo.minOrder && discountInfo.minOrder > 0 && subtotal < discountInfo.minOrder) {
            const minFormatted = new Intl.NumberFormat('vi-VN').format(discountInfo.minOrder) + ' đồng';
            showCouponToast5s('⚠️ Chưa Đạt Giá Trị Tối Thiểu', 'Đơn hàng cần đạt tối thiểu <strong>' + esc(minFormatted) + '</strong> để áp dụng mã này!');
            return;
        }

        let percent = 0, discountAmount = 0, newGrandTotal = subtotal;
        if (discountInfo.type === 1 || discountInfo.percent > 0) {
            percent = Math.min(90, Math.max(1, Math.round(discountInfo.percent || discountInfo.value)));
            discountAmount = Math.round(subtotal * (percent / 100));
            newGrandTotal = Math.max(0, subtotal - discountAmount);
        } else {
            discountAmount = Math.min(subtotal, Math.round(discountInfo.value));
            newGrandTotal = Math.max(0, subtotal - discountAmount);
            percent = subtotal > 0 ? Math.round((discountAmount / subtotal) * 100) : 0;
        }
        // Thực thi xử lý cho hàm formatVN
        const formatVN = (num) => new Intl.NumberFormat('vi-VN').format(num) + ' đồng';
        const isDark = document.documentElement.getAttribute('data-theme') === 'dark' || document.documentElement.getAttribute('data-version') === 'v2';

        const discountRow = document.getElementById('cartDiscountRow');
        const codeEl = document.getElementById('cartAppliedCodeDisplay');
        const pctEl = document.getElementById('cartDiscountPercentDisplay');
        const amtEl = document.getElementById('cartDiscountAmountDisplay');
        const grandEl = document.getElementById('cartGrandTotalDisplay');
        if (discountRow) discountRow.style.setProperty('display', 'flex', 'important');
        if (codeEl) codeEl.innerText = rawCode;
        if (pctEl) pctEl.innerText = percent;
        if (amtEl) amtEl.innerText = '-' + formatVN(discountAmount);
        if (grandEl) {
            const oldTotal = parseInt(grandEl.innerText.replace(/[^\d]/g, '') || '0', 10);
            animatePriceNumber(grandEl, oldTotal, newGrandTotal, false);
            grandEl.style.color = isDark ? '#10b981' : '#059669';
        }
        try { sessionStorage.setItem('badminton_applied_coupon', JSON.stringify({ code: rawCode, percent, discountAmount, newGrandTotal })); } catch (_) {}
        showCouponToast5s('🎉 Áp Dụng Mã Ưu Đãi Thành Công! (5 giây)', 'Mã <strong>' + esc(rawCode) + '</strong>: Chiết khấu <strong>' + percent + '%</strong> (-' + formatVN(discountAmount) + ').<br>Tổng thanh toán mới: <strong class="text-success">' + formatVN(newGrandTotal) + '</strong>');
    }

    // Ẩn hoặc đóng CartToast5s
    function dismissCartToast5s() {
        document.querySelectorAll('.cart-floating-toast-5s').forEach((toast) => {
            toast.style.transition = 'all 0.5s cubic-bezier(0.16, 1, 0.3, 1)';
            toast.style.opacity = '0';
            toast.style.transform = 'translateY(-30px) scale(0.92)';
            setTimeout(() => { if (toast && toast.parentNode) toast.parentNode.removeChild(toast); }, 500);
        });
    }

    // Hiển thị hoặc kích hoạt CartSuccessToast5s
    function showCartSuccessToast5s(productTitle) {
        const old = document.getElementById('cartFloatingToast5s');
        if (old && old.parentNode) old.parentNode.removeChild(old);
        const toast = document.createElement('div');
        toast.id = 'cartFloatingToast5s';
        toast.className = 'cart-floating-toast-5s shadow-lg d-flex align-items-center gap-3';
        toast.setAttribute('role', 'alert');

        const iconBox = Object.assign(document.createElement('div'), { className: 'toast-icon-box' });
        iconBox.innerHTML = '<i class="bi bi-check2-circle"></i>';
        const body = Object.assign(document.createElement('div'), { className: 'flex-grow-1 pe-2' });
        const head = Object.assign(document.createElement('div'), { className: 'fw-bold text-white small mb-0.5', textContent: 'Thành Công!' });
        const msg = Object.assign(document.createElement('div'), { className: 'toast-message-text', textContent: 'Đã thêm "' + (productTitle || 'Sản phẩm') + '" vào giỏ hàng thành công!' });
        msg.style.cssText = 'color:#ffffff;font-weight:700;';
        body.append(head, msg);

        const closeBtn = Object.assign(document.createElement('button'), { type: 'button', className: 'btn btn-sm text-white-50 p-0 border-0 bg-transparent', title: 'Đóng' });
        closeBtn.style.fontSize = '1.25rem';
        closeBtn.innerHTML = '<i class="bi bi-x-lg"></i>';
        closeBtn.addEventListener('click', dismissCartToast5s);
        const prog = Object.assign(document.createElement('div'), { className: 'toast-progress-bar-5s' });

        toast.append(iconBox, body, closeBtn, prog);
        document.body.appendChild(toast);
        setTimeout(dismissCartToast5s, 5000);
    }

    // Xử lý sự kiện QtyAdjust
    function handleQtyAdjust(btn, delta) {
        const productId = btn.getAttribute('data-id');
        const row = btn.closest('tr');
        if (!row) return;
        const qtyInput = row.querySelector('.qty-input');
        const currentQty = parseInt(qtyInput ? qtyInput.value : '1', 10);
        const newQty = currentQty + delta;

        // Xóa hoặc làm mới Row
        const removeRow = () => {
            row.style.transition = 'all 0.35s ease';
            row.style.opacity = '0';
            row.style.transform = 'translateX(-30px)';
            setTimeout(() => { row.remove(); recalculateCartTotals(false); }, 350);
            syncCartQuantityAjax(productId, 0);
        };

        if (newQty <= 0) {
            if (typeof root.showConfirmModal === 'function') {
                root.showConfirmModal({ title: 'Xóa sản phẩm', message: 'Bạn có muốn xóa sản phẩm này khỏi giỏ hàng không?', onConfirm: removeRow });
            } else if (root.confirm && root.confirm('Bạn có muốn xóa sản phẩm này khỏi giỏ hàng không?')) {
                removeRow();
            }
            return;
        }
        if (qtyInput) qtyInput.value = newQty;
        const minusBtn = row.querySelector('.btn-qty-minus'), plusBtn = row.querySelector('.btn-qty-plus');
        if (minusBtn) minusBtn.setAttribute('data-qty', newQty - 1);
        if (plusBtn) plusBtn.setAttribute('data-qty', newQty + 1);
        const unitPrice = parseInt(row.querySelector('.item-unit-price')?.getAttribute('data-price') || '0', 10);
        animatePriceNumber(row.querySelector('.item-subtotal-display'), currentQty * unitPrice, newQty * unitPrice, delta > 0);
        recalculateCartTotals(delta > 0);
        syncCartQuantityAjax(productId, newQty);
    }

    // Khởi chạy module, nạp dữ liệu và gắn các sự kiện DOM
    function init() {
        document.querySelectorAll('.server-coupon-item-v1, .server-coupon-item-v2').forEach((el) => {
            const cCode = (el.getAttribute('data-code') || '').toUpperCase();
            if (cCode) SYSTEM_COUPONS[cCode] = { code: el.getAttribute('data-code') || '', type: Number(el.getAttribute('data-type')) || 1, percent: Number(el.getAttribute('data-percent')) || 0, value: Number(el.getAttribute('data-value')) || 0, minOrder: Number(el.getAttribute('data-min-order')) || 0, remaining: Number(el.getAttribute('data-remaining')) || 0 };
        });
        try {
            const saved = sessionStorage.getItem('badminton_applied_coupon');
            const data = saved ? JSON.parse(saved) : null;
            const input = document.getElementById('cartCouponInput');
            if (input && data && data.code) { input.value = data.code; applyCartCouponCode(); }
        } catch (_) {}
        document.querySelectorAll('.btn-qty-minus').forEach((b) => b.addEventListener('click', (e) => { e.preventDefault(); handleQtyAdjust(b, -1); }));
        document.querySelectorAll('.btn-qty-plus').forEach((b) => b.addEventListener('click', (e) => { e.preventDefault(); handleQtyAdjust(b, 1); }));
        if (document.querySelectorAll('.cart-floating-toast-5s').length > 0) setTimeout(dismissCartToast5s, 5000);
    }

    return { init, applyCartCouponCode, showCouponToast5s, hideCouponToast5s, dismissCartToast5s, showCartSuccessToast5s, animatePriceNumber, recalculateCartTotals, syncCartQuantityAjax };
});
