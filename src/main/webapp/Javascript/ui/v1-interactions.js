/**
 * Tương tác giao diện V1: Thông báo Toast, modal xác nhận xóa, đồng bộ giỏ hàng
 */
(function (window, document) {
    'use strict';

    if (window.__SMASH_V1_INTERACTIONS_LOADED__) {
        return;
    }
    window.__SMASH_V1_INTERACTIONS_LOADED__ = true;

    // Mã hóa ký tự HTML đặc biệt để phòng chống XSS
    function escapeHtml(text) {
        return String(text || '')
            .replace(/&/g, '&amp;')
            .replace(/</g, '&lt;')
            .replace(/>/g, '&gt;')
            .replace(/"/g, '&quot;')
            .replace(/'/g, '&#39;');
    }

    // Hiển thị hoặc kích hoạt Toast
    function showToast(message, type = 'success') {
        if (window.SmashToast && typeof window.SmashToast[type] === 'function') {
            window.SmashToast[type](message);
            return;
        }

        let container = document.getElementById('toast-container');
        if (!container) {
            container = document.createElement('div');
            container.id = 'toast-container';
            container.className = 'toast-container-fixed';
            document.body.appendChild(container);
        }

        const toast = document.createElement('div');
        toast.className = `custom-toast toast-${type}`;

        let icon = '✔';
        if (type === 'error') icon = '✖';
        if (type === 'warning') icon = '⚠';
        if (type === 'info') icon = 'ℹ';

        const contentDiv = document.createElement('div');
        contentDiv.className = 'toast-content';
        const iconSpan = document.createElement('span');
        iconSpan.className = 'toast-badge-icon';
        iconSpan.textContent = icon;
        const msgSpan = document.createElement('span');
        msgSpan.className = 'toast-text';
        msgSpan.textContent = String(message || '');
        contentDiv.append(iconSpan, msgSpan);

        const closeBtn = document.createElement('button');
        closeBtn.type = 'button';
        closeBtn.className = 'toast-close-btn';
        closeBtn.setAttribute('aria-label', 'Đóng');
        closeBtn.textContent = '×';
        closeBtn.onclick = () => {
            toast.classList.add('toast-fade-out');
            setTimeout(() => toast.remove(), 300);
        };

        toast.append(contentDiv, closeBtn);
        container.appendChild(toast);

        setTimeout(() => {
            if (toast.parentElement) {
                toast.classList.add('toast-fade-out');
                setTimeout(() => toast.remove(), 400);
            }
        }, 3500);
    }

// Cập nhật và đồng bộ NavbarCartBadge
function updateNavbarCartBadge() {
    if (!window.cartManager) return;
    const totalQty = window.cartManager.getTotalQuantity();
    const badges = document.querySelectorAll('.cart-badge-count, #nav-cart-count, .cart-count-pill');
    badges.forEach(badge => {
        badge.innerText = totalQty;
        badge.style.display = totalQty > 0 ? 'inline-block' : 'none';
        badge.classList.remove('cart-bounce');
        void badge.offsetWidth;
        badge.classList.add('cart-bounce');
    });
}

// Tạo và cập nhật hiển thị CartUI
function renderCartUI() {
    const container = document.getElementById('cart-items-container');
    if (!container || !window.cartManager) return;

    const items = window.cartManager.items;
    const badgeCount = document.getElementById('cart-badge-count');
    if (badgeCount) {
        badgeCount.innerText = `${items.length} loại sản phẩm trong giỏ`;
    }

    if (items.length === 0) {
        container.innerHTML = `
            <tr>
                <td colspan="5" style="text-align: center; padding: 60px 20px;">
                    <div style="font-size: 3.5rem; margin-bottom: 15px;">🛒</div>
                    <h3 style="color: #0f172a; font-weight: 800; margin-bottom: 10px;">Giỏ hàng của bạn đang trống!</h3>
                    <p style="color: #64748b; font-size: 0.95rem; max-width: 450px; margin: 0 auto 20px auto;">
                        Chưa có sản phẩm nào được chọn. Hãy khám phá ngay các mẫu vợt cầu lông đỉnh cao và phụ kiện chính hãng nhé!
                    </p>
                    <a href="products" style="display: inline-block; background: #059669; color: #ffffff; padding: 12px 24px; border-radius: 10px; font-weight: 700; text-decoration: none;">
                        Khám Phá Sản Phẩm Ngay
                    </a>
                </td>
            </tr>
        `;
        updateSummaryBox();
        updateNavbarCartBadge();
        return;
    }

    container.innerHTML = items.map(item => {
        const itemTotal = item.product.price * item.qty;
        const safeName = escapeHtml(item.product.name);
        const safeBrand = escapeHtml(item.product.brand || 'LI-NING');
        const safeCategory = escapeHtml(item.product.category || 'Vợt Cầu Lông');
        const safeBalance = escapeHtml(item.product.balance || 'Cân bằng');
        const safeWeight = escapeHtml(item.product.weight || '3U/4U');
        const safeStiffness = escapeHtml(item.product.stiffness || 'Trung bình');
        const safeImage = escapeHtml(item.product.image);
        const safeStock = Number(item.product.inStock) || 90;
        return `
            <tr class="cart-row-item" data-name="${encodeURIComponent(item.product.name)}">
                <td style="padding: 18px 20px;">
                    <div style="display: flex; align-items: center; gap: 16px;">
                        <div style="width: 80px; height: 80px; border-radius: 12px; background: #ffffff; border: 1.5px solid #e2e8f0; padding: 4px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; box-shadow: 0 4px 10px rgba(0,0,0,0.05);">
                            <img src="${safeImage}" alt="${safeName}" style="max-width: 100%; max-height: 100%; object-fit: contain;" onerror="this.src='https://placehold.co/80x80/0f172a/10b981?text=RACKET'">
                        </div>
                        <div>
                            <div style="display: flex; gap: 6px; margin-bottom: 4px;">
                                <span style="background: #ef4444; color: #ffffff; font-size: 0.7rem; font-weight: 800; padding: 2px 8px; border-radius: 4px;">${safeBrand}</span>
                                <span style="background: #f1f5f9; color: #475569; font-size: 0.7rem; font-weight: 600; padding: 2px 8px; border-radius: 4px;">${safeCategory}</span>
                            </div>
                            <h4 style="font-size: 1.05rem; font-weight: 800; color: #0f172a; margin: 0 0 6px 0; line-height: 1.3;">${safeName}</h4>
                            <div style="display: flex; flex-wrap: wrap; gap: 6px;">
                                <span style="background: #fef3c7; color: #92400e; font-size: 0.75rem; padding: 2px 8px; border-radius: 4px; font-weight: 600;">⚡ ${safeBalance}</span>
                                <span style="background: #e0f2fe; color: #0369a1; font-size: 0.75rem; padding: 2px 8px; border-radius: 4px; font-weight: 600;">🏸 ${safeWeight}</span>
                                <span style="background: #f3e8ff; color: #6b21a8; font-size: 0.75rem; padding: 2px 8px; border-radius: 4px; font-weight: 600;">🔨 ${safeStiffness}</span>
                                <span style="background: #dcfce7; color: #166534; font-size: 0.75rem; padding: 2px 8px; border-radius: 4px; font-weight: 600;">📦 Kho: ${safeStock}</span>
                            </div>
                        </div>
                    </div>
                </td>
                <td style="text-align: center; padding: 18px 20px;">
                    <span style="font-size: 1rem; font-weight: 700; color: #334155;">${item.product.price.toLocaleString('vi-VN')} đồng</span>
                </td>
                <td style="text-align: center; padding: 18px 20px;">
                    <div style="display: inline-flex; align-items: center; border: 1.5px solid #cbd5e1; border-radius: 10px; overflow: hidden; background: #ffffff;">
                        <button type="button" onclick="changeProductQty('${encodeURIComponent(item.product.name)}', -1)" style="width: 34px; height: 34px; border: none; background: transparent; font-size: 1.1rem; font-weight: 800; cursor: pointer; color: #0f172a;">−</button>
                        <span style="width: 40px; text-align: center; font-weight: 800; font-size: 0.95rem; color: #0f172a;">${item.qty}</span>
                        <button type="button" onclick="changeProductQty('${encodeURIComponent(item.product.name)}', 1)" style="width: 34px; height: 34px; border: none; background: transparent; font-size: 1.1rem; font-weight: 800; cursor: pointer; color: #0f172a;">+</button>
                    </div>
                </td>
                <td style="text-align: center; padding: 18px 20px;">
                    <span style="font-size: 1.1rem; font-weight: 800; color: #059669;">${itemTotal.toLocaleString('vi-VN')} đồng</span>
                </td>
                <td style="text-align: center; padding: 18px 20px;">
                    <button type="button" onclick="confirmDeleteProduct('${encodeURIComponent(item.product.name)}')" title="Xóa khỏi giỏ hàng" style="background: #fee2e2; border: none; width: 36px; height: 36px; border-radius: 8px; color: #ef4444; cursor: pointer; display: inline-flex; align-items: center; justify-content: center; transition: all 0.2s;">
                        <svg style="width: 18px; height: 18px;" viewBox="0 0 24 24" fill="currentColor">
                            <path d="M6 19c0 1.1.9 2 2 2h8c1.1 0 2-.9 2-2V7H6v12zM19 4h-3.5l-1-1h-5l-1 1H5v2h14V4z"/>
                        </svg>
                    </button>
                </td>
            </tr>
        `;
    }).join('');

    updateSummaryBox();
    updateNavbarCartBadge();
}

// Cập nhật và đồng bộ SummaryBox
function updateSummaryBox() {
    if (!window.cartManager) return;
    const subTotal = window.cartManager.getSubTotal();
    const discount = window.cartManager.getDiscountAmount();
    const total = window.cartManager.getTotal();
    const totalQty = window.cartManager.getTotalQuantity();

    const elSubTotal = document.getElementById('summary-subtotal');
    const elDiscount = document.getElementById('summary-discount');
    const elTotal = document.getElementById('summary-total');
    const elSubCount = document.getElementById('summary-subcount');

    if (elSubTotal) elSubTotal.innerText = `${subTotal.toLocaleString('vi-VN')} đồng`;
    if (elDiscount) elDiscount.innerText = `- ${discount.toLocaleString('vi-VN')} đồng`;
    if (elTotal) elTotal.innerText = `${total.toLocaleString('vi-VN')} đồng`;
    if (elSubCount) elSubCount.innerText = `(${totalQty} sản phẩm)`;
}

// Thực thi xử lý cho hàm changeProductQty
function changeProductQty(encodedName, delta) {
    const productName = decodeURIComponent(encodedName);
    const item = window.cartManager.findProductByName(productName);
    if (!item) return;

    const newQty = item.qty + delta;
    if (newQty <= 0) {
        confirmDeleteProduct(encodedName);
    } else {
        window.cartManager.updateProductQuantity(productName, newQty);
        renderCartUI();
        showToast(`Đã cập nhật số lượng ${productName} thành ${newQty}`, 'info');
    }
}

// Thực thi xử lý cho hàm confirmDeleteProduct
function confirmDeleteProduct(encodedName) {
    const productName = decodeURIComponent(encodedName);
    const modal = document.getElementById('confirm-delete-modal');
    const modalText = document.getElementById('modal-delete-text');
    const confirmBtn = document.getElementById('modal-btn-confirm-delete');

    if (modal && modalText && confirmBtn) {
        modalText.textContent = '';
        modalText.append('Bạn có chắc chắn muốn xóa sản phẩm ');
        const strong = document.createElement('strong');
        strong.textContent = `"${productName}"`;
        modalText.append(strong, ' khỏi giỏ hàng?');
        modal.classList.add('modal-active');

        confirmBtn.onclick = () => {
            window.cartManager.removeProduct(productName);
            modal.classList.remove('modal-active');
            renderCartUI();
            showToast(`Đã xóa ${productName} khỏi giỏ hàng!`, 'success');
        };
    } else {
        if (confirm(`Bạn có chắc chắn muốn xóa "${productName}" khỏi giỏ hàng?`)) {
            window.cartManager.removeProduct(productName);
            renderCartUI();
            showToast(`Đã xóa ${productName} khỏi giỏ hàng!`, 'success');
        }
    }
}

// Ẩn hoặc đóng Modal
function closeModal() {
    const modal = document.getElementById('confirm-delete-modal');
    if (modal) modal.classList.remove('modal-active');
}

// Xóa hoặc làm mới AllCart
function clearAllCart() {
    if (window.cartManager.items.length === 0) {
        showToast('Giỏ hàng hiện tại đang trống!', 'warning');
        return;
    }
    if (confirm('Bạn có chắc chắn muốn làm sạch toàn bộ giỏ hàng?')) {
        window.cartManager.clearCart();
        renderCartUI();
        showToast('Đã làm sạch giỏ hàng thành công!', 'success');
    }
}

document.addEventListener('DOMContentLoaded', () => {
    if (window.__SMASH_V1_INTERACTIONS_INIT__) return;
    window.__SMASH_V1_INTERACTIONS_INIT__ = true;

    if (!window.cartManager && typeof CartManager !== 'undefined') {
        window.cartManager = new CartManager();
    }

    if (document.getElementById('cart-items-container')) {
        renderCartUI();
    }

    const applyVoucherBtn = document.getElementById('btn-apply-voucher');
    const voucherInput = document.getElementById('voucher-code-input');
    if (applyVoucherBtn && voucherInput) {
        applyVoucherBtn.addEventListener('click', () => {
            const code = voucherInput.value.trim();
            if (!code) {
                showToast('Vui lòng nhập mã ưu đãi trước khi áp dụng!', 'warning');
                return;
            }
            const res = window.cartManager.applyVoucher(code);
            if (res.success) {
                showToast(res.message, 'success');
                updateSummaryBox();
            } else {
                showToast(res.message, 'error');
            }
        });
    }

    const checkoutBtn = document.getElementById('btn-proceed-checkout');
    if (checkoutBtn) {
        checkoutBtn.addEventListener('click', () => {
            if (window.cartManager.items.length === 0) {
                showToast('Giỏ hàng rỗng! Vui lòng chọn sản phẩm trước khi thanh toán.', 'error');
                return;
            }
            showToast('Đang chuyển hướng tới trang thanh toán an toàn...', 'info');
            setTimeout(() => {
                window.location.href = 'checkout';
            }, 600);
        });
    }

    updateNavbarCartBadge();
    window.addEventListener('cartUpdated', updateNavbarCartBadge);
});

    if (!window.showToast) window.showToast = showToast;
    window.updateNavbarCartBadge = updateNavbarCartBadge;
    window.renderCartUI = renderCartUI;
    window.updateSummaryBox = updateSummaryBox;
    window.changeProductQty = changeProductQty;
    window.confirmDeleteProduct = confirmDeleteProduct;
    window.closeModal = closeModal;
    window.clearAllCart = clearAllCart;
})(window, document);
