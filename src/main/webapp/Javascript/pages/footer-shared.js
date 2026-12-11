(function (root, factory) {
    const api = factory(root);
    if (typeof module !== 'undefined' && module.exports) {
        module.exports = api;
        return;
    }
    if (root.__SMASH_FOOTER_SHARED_LOADED__) return;
    root.__SMASH_FOOTER_SHARED_LOADED__ = true;

    if (typeof window !== 'undefined') {
        root.handleNewsletter = api.handleNewsletter;
        root.openGlobalProductFullscreen = api.openGlobalProductFullscreen;
        root.closeGlobalProductFullscreen = api.closeGlobalProductFullscreen;
        root.closeGlobalProductFullscreenOnBackdrop = api.closeGlobalProductFullscreenOnBackdrop;
        root.globalLightboxZoomIn = api.globalLightboxZoomIn;
        root.globalLightboxZoomOut = api.globalLightboxZoomOut;
        root.globalLightboxZoomReset = api.globalLightboxZoomReset;
        root.applyGlobalZoom = api.applyGlobalZoom;

        if (typeof document !== 'undefined') {
            if (document.readyState === 'loading') {
                document.addEventListener('DOMContentLoaded', api.initFooterControls);
            } else {
                api.initFooterControls();
            }
            document.addEventListener('keydown', function (e) {
                const modal = document.getElementById('globalProductLightboxModal');
                if (e.key === 'Escape' && modal && modal.classList.contains('active')) {
                    api.closeGlobalProductFullscreen();
                }
            });
        }
    }
})(typeof globalThis !== 'undefined' ? globalThis : (typeof window !== 'undefined' ? window : this), function (root) {
    'use strict';

    let globalLightboxZoom = 1;

    // Xác định đường dẫn gốc (contextPath) của ứng dụng web
    function resolveContextPath(form) {
        const attr = form && form.getAttribute ? form.getAttribute('data-context-path') : null;
        if (typeof attr === 'string') return attr.replace(/\/$/, '');
        if (root.BadmintonEngine && root.BadmintonEngine.getContextPath) {
            return root.BadmintonEngine.getContextPath();
        }
        const meta = typeof document !== 'undefined' ? document.querySelector('meta[name="context-path"]') : null;
        return meta && meta.content ? meta.content.replace(/\/$/, '') : '';
    }

    // Tạo và cập nhật hiển thị NewsletterSuccessBanner
    function buildNewsletterSuccessBanner(code, doc) {
        const d = doc || (typeof document !== 'undefined' ? document : null);
        if (!d) return null;
        const wrap = d.createElement('div');
        wrap.style.cssText = 'background:linear-gradient(135deg,#10B981,#059669);border-radius:12px;padding:14px 18px;text-align:center;animation:fadeInUp .4s ease;';

        const title = d.createElement('div');
        title.style.cssText = 'font-size:1rem;font-weight:700;color:#fff;margin-bottom:6px;';
        title.textContent = '🎉 Đăng ký thành công!';

        const sub = d.createElement('div');
        sub.style.cssText = 'font-size:.85rem;color:rgba(255,255,255,.9);margin-bottom:8px;';
        sub.append('Mã giảm ', Object.assign(d.createElement('strong'), { textContent: '10%' }), ' cho đơn hàng đầu tiên của bạn:');

        const codeStr = String(code || '').trim();
        const codeBox = d.createElement('div');
        codeBox.className = 'newsletter-voucher-code';
        codeBox.style.cssText = 'display:inline-block;background:#fff;color:#059669;font-size:1.3rem;font-weight:900;letter-spacing:4px;padding:8px 22px;border-radius:8px;cursor:pointer;';
        codeBox.title = 'Click để copy';
        codeBox.textContent = codeStr;
        codeBox.addEventListener('click', function () {
            if (typeof navigator !== 'undefined' && navigator.clipboard && navigator.clipboard.writeText) {
                navigator.clipboard.writeText(codeStr).then(function () {
                    codeBox.textContent = '✔ Đã copy!';
                }).catch(function () {});
            }
        });

        const foot = d.createElement('div');
        foot.style.cssText = 'font-size:.78rem;color:rgba(255,255,255,.8);margin-top:6px;';
        foot.textContent = 'Nhập mã này tại bước thanh toán';

        wrap.append(title, sub, codeBox, foot);
        return wrap;
    }

    // Hiển thị hoặc kích hoạt NewsletterError
    function showNewsletterError(form, message) {
        let errDiv = form.querySelector('.newsletter-error-msg');
        if (!errDiv) {
            errDiv = document.createElement('div');
            errDiv.className = 'newsletter-error-msg text-warning small mt-2 fw-semibold';
            form.appendChild(errDiv);
        }
        errDiv.textContent = '⚠️ ' + (message || 'Có lỗi xảy ra, vui lòng thử lại sau.');
    }

    // Xử lý sự kiện Newsletter
    function handleNewsletter(e) {
        if (e && e.preventDefault) e.preventDefault();
        const form = e && e.target;
        if (!form) return false;
        const input = form.querySelector('input[type=email]');
        const btn = form.querySelector('button');
        if (!input || !input.value.trim()) return false;

        const originalNodes = btn ? Array.from(btn.childNodes).map((n) => n.cloneNode(true)) : [];
        if (btn) {
            const sp = document.createElement('span');
            sp.className = 'spinner-border spinner-border-sm';
            sp.setAttribute('role', 'status');
            sp.setAttribute('aria-hidden', 'true');
            btn.replaceChildren(sp);
            btn.disabled = true;
        }

        const ctx = resolveContextPath(form);
        const csrfInput = document.querySelector('meta[name="csrf-token"], input[name="csrfToken"]');
        const csrfToken = csrfInput ? (csrfInput.content || csrfInput.value || '') : '';
        const controller = typeof AbortController !== 'undefined' ? new AbortController() : null;
        const timeoutId = controller ? setTimeout(() => controller.abort(), 15000) : null;

        const headers = { 'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8', 'X-Requested-With': 'XMLHttpRequest' };
        if (csrfToken) headers['X-CSRF-TOKEN'] = csrfToken;
        const body = new URLSearchParams({ email: input.value.trim() });
        if (csrfToken) body.append('csrfToken', csrfToken);

        fetch(ctx + '/newsletter', {
            method: 'POST',
            headers,
            body: body.toString(),
            signal: controller ? controller.signal : undefined
        })
            .then((res) => { if (!res.ok) throw new Error('HTTP ' + res.status); return res.json(); })
            .then((data) => {
                if (data && data.success) {
                    const banner = buildNewsletterSuccessBanner(data.code);
                    if (banner && form.parentNode) form.parentNode.replaceChild(banner, form);
                } else {
                    showNewsletterError(form, data && data.message);
                    if (btn) { btn.replaceChildren(...originalNodes); btn.disabled = false; }
                }
            })
            .catch(() => {
                if (btn) { btn.replaceChildren(...originalNodes); btn.disabled = false; }
                showNewsletterError(form, 'Có lỗi kết nối, vui lòng thử lại sau.');
            })
            .finally(() => { if (timeoutId) clearTimeout(timeoutId); });

        return false;
    }

    // Khởi tạo thành phần và sự kiện cho FooterControls
    function initFooterControls() {
        const strayAi = document.getElementById('aiChatWidgetContainer');
        if (strayAi && strayAi.parentNode) strayAi.parentNode.removeChild(strayAi);
        const dup = document.getElementById('vipBackToTopBtn');
        if (dup && dup.parentNode) dup.parentNode.removeChild(dup);
        const btn = document.getElementById('btt-btn');
        if (!btn) return;
        window.addEventListener('scroll', function () {
            btn.classList.toggle('visible', window.scrollY > 400);
        }, { passive: true });
        btn.addEventListener('click', function (e) {
            e.preventDefault();
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    // Thực thi xử lý cho hàm applyGlobalZoom
    function applyGlobalZoom() {
        const img = document.getElementById('globalLightboxImg');
        if (img) img.style.transform = 'scale(' + globalLightboxZoom + ')';
    }

    // Hiển thị hoặc kích hoạt GlobalProductFullscreen
    function openGlobalProductFullscreen(src, title, brand, detailUrl) {
        if (!src) return;
        const modal = document.getElementById('globalProductLightboxModal');
        const img = document.getElementById('globalLightboxImg');
        const titleEl = document.getElementById('globalLightboxTitle');
        const brandEl = document.getElementById('globalLightboxBrand');
        const linkEl = document.getElementById('globalLightboxDetailLink');
        if (!modal || !img) return;
        img.src = src;
        globalLightboxZoom = 1;
        img.style.transform = 'scale(1)';
        if (titleEl) titleEl.textContent = title || 'Chi Tiết Sản Phẩm';
        if (brandEl) {
            brandEl.textContent = brand || 'SMASH BADMINTON';
            brandEl.style.display = brand ? 'inline-block' : 'none';
        }
        if (linkEl) {
            if (detailUrl) {
                linkEl.href = detailUrl;
                linkEl.classList.remove('d-none');
                linkEl.classList.add('d-inline-flex');
            } else {
                linkEl.classList.add('d-none');
            }
        }
        modal.style.display = 'flex';
        modal.classList.add('active');
        document.body.style.overflow = 'hidden';
    }

    // Ẩn hoặc đóng GlobalProductFullscreen
    function closeGlobalProductFullscreen() {
        const modal = document.getElementById('globalProductLightboxModal');
        if (modal) {
            modal.classList.remove('active');
            modal.style.display = 'none';
            document.body.style.overflow = '';
        }
    }

    // Ẩn hoặc đóng GlobalProductFullscreenOnBackdrop
    function closeGlobalProductFullscreenOnBackdrop(e) {
        if (e && e.target && e.target.id === 'globalLightboxImg') return;
        closeGlobalProductFullscreen();
    }

    // Thực thi xử lý cho hàm globalLightboxZoomIn
    function globalLightboxZoomIn() { if (globalLightboxZoom < 2.5) { globalLightboxZoom += 0.25; applyGlobalZoom(); } }
    // Thực thi xử lý cho hàm globalLightboxZoomOut
    function globalLightboxZoomOut() { if (globalLightboxZoom > 0.6) { globalLightboxZoom -= 0.25; applyGlobalZoom(); } }
    // Thực thi xử lý cho hàm globalLightboxZoomReset
    function globalLightboxZoomReset() { globalLightboxZoom = 1; applyGlobalZoom(); }

    return {
        handleNewsletter,
        buildNewsletterSuccessBanner,
        initFooterControls,
        openGlobalProductFullscreen,
        closeGlobalProductFullscreen,
        closeGlobalProductFullscreenOnBackdrop,
        globalLightboxZoomIn,
        globalLightboxZoomOut,
        globalLightboxZoomReset,
        applyGlobalZoom
    };
});
