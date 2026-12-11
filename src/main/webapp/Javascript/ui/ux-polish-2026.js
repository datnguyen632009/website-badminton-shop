(function (root, factory) {
    if (typeof module === 'object' && module.exports) {
        const api = factory(root);
        module.exports = api;
    } else if (!root.__SMASH_UX_POLISH_2026_LOADED__) {
        root.__SMASH_UX_POLISH_2026_LOADED__ = true;
        factory(root);
    }
})(typeof window !== 'undefined' ? window : globalThis, function (root) {
    'use strict';

    const SPOTLIGHT_SELECTOR = '.product-card-custom, .luxury-product-card, .bento-card, .ux-spotlight-card';
    const BADGE_SELECTOR = '.cart-badge, .badge-cart, #cartBadge, #headerCartBadge, .cart-count';
    const SEARCH_SELECTOR = '#searchQuery, #headerSearchInput, input[name="q"], input[type="search"]';

    // Kiểm tra tùy chọn giảm hiệu ứng chuyển động của hệ điều hành
    function prefersReducedMotion(win) {
        if (!win || typeof win.matchMedia !== 'function') return false;
        return win.matchMedia('(prefers-reduced-motion: reduce)').matches;
    }

    // Hiển thị hoặc kích hoạt CartBadgePop
    function triggerCartBadgePop(doc) {
        if (!doc || typeof doc.querySelectorAll !== 'function') return 0;
        const badges = doc.querySelectorAll(BADGE_SELECTOR);
        let updated = 0;
        badges.forEach((badge) => {
            if (!badge || !badge.classList) return;
            badge.classList.remove('ux-badge-pop');
            void badge.offsetWidth;
            badge.classList.add('ux-badge-pop');
            updated++;
        });
        return updated;
    }

    // Thực thi xử lý cho hàm collectGalleryImages
    function collectGalleryImages(container, doc) {
        const urls = [];
        const scope = container && container.parentElement ? container.parentElement : doc;
        if (!scope || typeof scope.querySelectorAll !== 'function') return urls;
        const candidates = scope.querySelectorAll('.product-thumb img, .thumb-item img, .thumbnail-gallery img');
        candidates.forEach((img) => {
            const src = img.getAttribute('data-full') || img.getAttribute('src') || img.src;
            if (src && !urls.includes(src)) {
                urls.push(src);
            }
        });
        return urls.length >= 2 ? urls : [];
    }

    // Thực thi xử lý cho hàm toggleProduct360View
    function toggleProduct360View(doc, win) {
        const d = doc || root.document;
        const w = win || root;
        if (!d) return false;

        const container = d.getElementById('imageContainer');
        const mainImg = d.getElementById('mainProductImg');
        const stage = d.getElementById('product360StageContainer');
        const btn = d.getElementById('btnToggle360View');
        if (!container || !stage || !btn) return false;

        const nextActive = container.dataset.mode360 !== 'true';
        container.dataset.mode360 = nextActive ? 'true' : 'false';
        btn.classList.toggle('active', nextActive);
        btn.setAttribute('aria-pressed', nextActive ? 'true' : 'false');

        const labelEl = btn.querySelector('span');
        if (labelEl) {
            labelEl.textContent = nextActive ? 'Ảnh tĩnh' : 'Xoay 360°';
        }

        if (mainImg) {
            mainImg.style.display = nextActive ? 'none' : '';
            mainImg.style.transform = 'scale(1)';
            mainImg.style.transformOrigin = 'center center';
        }
        stage.classList.toggle('active', nextActive);

        if (nextActive && stage.dataset.p360Mounted !== 'true') {
            if (typeof w.Product360Viewer === 'function') {
                const images = collectGalleryImages(container, d);
                stage._ux360Instance = new w.Product360Viewer({
                    container: stage,
                    images: images
                });
                stage.dataset.p360Mounted = 'true';
            }
        }
        return nextActive;
    }

    // Khởi tạo thành phần và sự kiện cho Spotlight
    function initSpotlight(doc, win) {
        if (prefersReducedMotion(win)) return;
        if (typeof win.matchMedia === 'function' && !win.matchMedia('(hover: hover) and (pointer: fine)').matches) {
            return;
        }
        let rafPending = false;
        let lastEvent = null;

        doc.addEventListener('pointermove', (event) => {
            lastEvent = event;
            if (rafPending) return;
            rafPending = true;
            const schedule = typeof win.requestAnimationFrame === 'function'
                ? win.requestAnimationFrame.bind(win)
                : (fn) => setTimeout(fn, 16);

            schedule(() => {
                rafPending = false;
                if (!lastEvent || !lastEvent.target || typeof lastEvent.target.closest !== 'function') return;
                const card = lastEvent.target.closest(SPOTLIGHT_SELECTOR);
                if (!card) return;
                const rect = card.getBoundingClientRect();
                card.style.setProperty('--ux-spot-x', (lastEvent.clientX - rect.left) + 'px');
                card.style.setProperty('--ux-spot-y', (lastEvent.clientY - rect.top) + 'px');
            });
        }, { passive: true });
    }

    // Khởi tạo thành phần và sự kiện cho ScrollNavbar
    function initScrollNavbar(doc, win) {
        const navs = doc.querySelectorAll('nav.navbar, header');
        if (!navs.length) return;
        // Cập nhật và đồng bộ trạng thái
        const sync = () => {
            const scrolled = (win.scrollY || win.pageYOffset || 0) > 18;
            navs.forEach((nav) => nav.classList.toggle('ux-nav-scrolled', scrolled));
        };
        sync();
        win.addEventListener('scroll', sync, { passive: true });
    }

    // Tối ưu tải ảnh lười (lazy loading) và giải mã ảnh bất đồng bộ không làm khựng khung hình
    function enhanceLazyImages(doc) {
        const imgs = doc.querySelectorAll('img');
        imgs.forEach((img, idx) => {
            if (!img.getAttribute('decoding')) {
                img.setAttribute('decoding', 'async');
            }
            if (idx > 3 && !img.getAttribute('loading')) {
                img.setAttribute('loading', 'lazy');
            }
            if (!img.complete) {
                img.classList.add('ux-img-loading');
                // Thực thi xử lý cho hàm cleanup
                const cleanup = () => img.classList.remove('ux-img-loading');
                img.addEventListener('load', cleanup, { once: true });
                img.addEventListener('error', cleanup, { once: true });
            }
        });
    }

    // Khởi tạo thành phần và sự kiện cho SearchShortcut
    function initSearchShortcut(doc) {
        doc.addEventListener('keydown', (event) => {
            if (event.key !== '/' || event.ctrlKey || event.metaKey || event.altKey) return;
            const target = event.target;
            const tag = target && target.tagName ? target.tagName.toUpperCase() : '';
            if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (target && target.isContentEditable)) {
                return;
            }
            const input = doc.querySelector(SEARCH_SELECTOR);
            if (!input) return;
            event.preventDefault();
            input.focus();
            if (typeof input.select === 'function') input.select();
        });
    }

    // Cập nhật và đồng bộ BadgeCount
    function updateBadgeCount(doc, bellEl, count) {
        const safeCount = Math.max(0, Number.isFinite(count) ? count : 0);
        const isAdmin = bellEl.classList && bellEl.classList.contains('admin-bell-btn');
        const badgeId = isAdmin ? 'adminNotificationBadge' : 'headerNotificationBadge';
        let badge = doc.getElementById(badgeId);
        if (!badge && safeCount > 0 && typeof doc.createElement === 'function') {
            badge = doc.createElement('span');
            badge.id = badgeId;
            badge.className = isAdmin ? 'admin-bell-badge' : 'action-badge bg-danger';
            bellEl.appendChild(badge);
        }
        if (!badge) return;
        badge.textContent = String(safeCount);
        if (badge.classList) {
            badge.classList.toggle('d-none', safeCount <= 0);
        }
    }

    // Khởi tạo thành phần và sự kiện cho LiveNotificationSync
    function initLiveNotificationSync(doc, win) {
        if (typeof win.fetch !== 'function') return;
        const bellEl = doc.querySelector('#headerNotificationLink[data-notif-url], .admin-bell-btn[data-notif-url]');
        if (!bellEl) return;
        const notifUrl = bellEl.getAttribute('data-notif-url');
        if (!notifUrl) return;

        let lastSyncAt = 0;
        // Cập nhật và đồng bộ trạng thái
        const sync = () => {
            if (doc.visibilityState && doc.visibilityState !== 'visible') return;
            const now = Date.now();
            if (now - lastSyncAt < 3000) return;
            lastSyncAt = now;
            win.fetch(notifUrl, {
                method: 'GET',
                credentials: 'same-origin',
                headers: { 'X-Requested-With': 'XMLHttpRequest', 'Accept': 'application/json' }
            })
                .then((res) => (res && res.ok ? res.json() : null))
                .then((payload) => {
                    if (payload && payload.success && payload.data && typeof payload.data.unreadCount === 'number') {
                        updateBadgeCount(doc, bellEl, payload.data.unreadCount);
                    }
                })
                .catch(() => {});
        };
        doc.addEventListener('visibilitychange', sync);
    }

    // Trì hoãn thực thi hàm để giảm tần suất gọi khi người dùng thao tác liên tục
    function debounce(fn, delay = 220) {
        let timer = null;
        return function (...args) {
            if (timer) clearTimeout(timer);
            timer = setTimeout(() => fn.apply(this, args), delay);
        };
    }

    // Giới hạn tần suất chạy theo khung hình requestAnimationFrame
    function throttleRaf(fn, win) {
        const w = win || root;
        let pending = false;
        return function (...args) {
            if (pending) return;
            pending = true;
            const schedule = typeof w.requestAnimationFrame === 'function'
                ? w.requestAnimationFrame.bind(w)
                : (cb) => setTimeout(cb, 16);
            schedule(() => {
                pending = false;
                fn.apply(this, args);
            });
        };
    }

    // Thực thi xử lý cho hàm restoreLockedButtons
    function restoreLockedButtons(doc) {
        if (!doc || typeof doc.querySelectorAll !== 'function') return;
        doc.querySelectorAll('[data-ux-submit-locked="true"]').forEach((btn) => {
            btn.disabled = false;
            btn.removeAttribute('data-ux-submit-locked');
            if (btn.dataset.uxOrigHtml !== undefined) {
                btn.innerHTML = btn.dataset.uxOrigHtml;
                delete btn.dataset.uxOrigHtml;
            }
        });
    }

    // Khởi tạo thành phần và sự kiện cho DoubleSubmitGuard
    function initDoubleSubmitGuard(doc, win) {
        if (!doc || typeof doc.addEventListener !== 'function') return;
        doc.addEventListener('submit', (event) => {
            const form = event.target;
            if (!form || form.tagName !== 'FORM') return;
            if (event.defaultPrevented) return;
            if (form.hasAttribute('data-no-submit-guard')) return;
            const id = form.id || '';
            if (id === 'aiCopilotForm' || id === 'updateForm' || id === 'fintechPaymentForm') return;
            const method = (form.getAttribute('method') || 'get').toLowerCase();
            if (method !== 'post') return;
            if (typeof form.checkValidity === 'function' && !form.checkValidity()) return;

            const submitBtn = event.submitter || form.querySelector('button[type="submit"], input[type="submit"]');
            if (!submitBtn || submitBtn.disabled || submitBtn.dataset.uxSubmitLocked === 'true') return;

            submitBtn.dataset.uxSubmitLocked = 'true';
            if (submitBtn.tagName === 'BUTTON') {
                submitBtn.dataset.uxOrigHtml = submitBtn.innerHTML;
                submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-1" role="status" aria-hidden="true"></span>Đang xử lý...';
            }
            submitBtn.disabled = true;
            setTimeout(() => restoreLockedButtons(doc), 12000);
        });

        if (win && typeof win.addEventListener === 'function') {
            win.addEventListener('pageshow', () => restoreLockedButtons(doc));
        }
    }

    // Khởi tạo thành phần và sự kiện cho UniversalCopy
    function initUniversalCopy(doc, win) {
        if (!doc || typeof doc.addEventListener !== 'function') return;
        doc.addEventListener('click', (event) => {
            const btn = event.target && typeof event.target.closest === 'function'
                ? event.target.closest('[data-copy]')
                : null;
            if (!btn) return;
            const text = btn.getAttribute('data-copy');
            if (!text) return;

            // Thực thi xử lý cho hàm markCopied
            const markCopied = () => {
                if (btn.dataset.uxCopying === 'true') return;
                btn.dataset.uxCopying = 'true';
                const orig = btn.innerHTML;
                btn.innerHTML = '<i class="bi bi-check2-circle text-success"></i>';
                setTimeout(() => {
                    btn.innerHTML = orig;
                    delete btn.dataset.uxCopying;
                }, 1800);
            };

            const nav = win && win.navigator;
            if (nav && nav.clipboard && typeof nav.clipboard.writeText === 'function') {
                nav.clipboard.writeText(text).then(markCopied).catch(() => {});
            } else if (typeof doc.createElement === 'function' && doc.body) {
                const ta = doc.createElement('textarea');
                ta.value = text;
                ta.style.position = 'fixed';
                ta.style.opacity = '0';
                doc.body.appendChild(ta);
                ta.select();
                try { doc.execCommand('copy'); markCopied(); } catch (_) {}
                doc.body.removeChild(ta);
            }
        });
    }

    // Khởi tạo thành phần và sự kiện cho ScrollToTop
    function initScrollToTop(doc, win) {
        if (!doc || !doc.body || typeof doc.createElement !== 'function') return;
        if (doc.getElementById('uxScrollTopBtn')) return;
        const btn = doc.createElement('button');
        btn.id = 'uxScrollTopBtn';
        btn.type = 'button';
        btn.className = 'ux-scroll-top-btn no-print';
        btn.setAttribute('aria-label', 'Lên đầu trang');
        btn.title = 'Lên đầu trang';
        btn.innerHTML = '<i class="bi bi-arrow-up"></i>';
        doc.body.appendChild(btn);

        const sync = throttleRaf(() => {
            const y = win.scrollY || win.pageYOffset || 0;
            btn.classList.toggle('visible', y > 420);
        }, win);

        win.addEventListener('scroll', sync, { passive: true });
        sync();
        btn.addEventListener('click', () => {
            const behavior = prefersReducedMotion(win) ? 'auto' : 'smooth';
            if (typeof win.scrollTo === 'function') {
                win.scrollTo({ top: 0, behavior });
            }
        });
    }

    // Tải trước (prefetch) nhẹ nhàng các liên kết nội bộ khi người dùng rê chuột để chuyển trang tức thì
    function initLinkPrefetch(doc, win) {
        if (!doc || !doc.head || typeof doc.createElement !== 'function') return;
        const nav = win && win.navigator;
        if (nav && nav.connection && nav.connection.saveData) return;
        const prefetched = new Set();
        const MAX_PREFETCH = 12;

        doc.addEventListener('pointerenter', (event) => {
            if (prefetched.size >= MAX_PREFETCH) return;
            const link = event.target && typeof event.target.closest === 'function'
                ? event.target.closest('a[href]')
                : null;
            if (!link) return;
            const rawHref = link.getAttribute('href') || '';
            if (!rawHref || rawHref.startsWith('#') || rawHref.startsWith('javascript:')) return;
            if (link.hasAttribute('download') || link.target === '_blank') return;
            if (/\/(logout|switch-version|admin|cart\?action=|delete)/i.test(rawHref)) return;

            let url;
            try {
                url = new URL(link.href, win && win.location ? win.location.href : 'http://localhost');
            } catch (_) {
                return;
            }
            if (win && win.location && url.origin !== win.location.origin) return;
            if (prefetched.has(url.href)) return;
            prefetched.add(url.href);

            const hint = doc.createElement('link');
            hint.rel = 'prefetch';
            hint.href = url.href;
            doc.head.appendChild(hint);
        }, { capture: true, passive: true });
    }

    // Khởi tạo toàn bộ tiện ích tương tác cho trang hiện tại
    function initAll(doc, win) {
        const d = doc || root.document;
        const w = win || root;
        if (!d || w.__SMASH_UX_POLISH_INIT__) return;
        const docEl = d.documentElement;
        if (docEl && docEl.dataset && docEl.dataset.uxPolishReady === 'true') return;
        w.__SMASH_UX_POLISH_INIT__ = true;
        if (docEl && docEl.dataset) {
            docEl.dataset.uxPolishReady = 'true';
        }
        initSpotlight(d, w);
        initScrollNavbar(d, w);
        enhanceLazyImages(d);
        initSearchShortcut(d);
        initLiveNotificationSync(d, w);
        initDoubleSubmitGuard(d, w);
        initUniversalCopy(d, w);
        initScrollToTop(d, w);
        initLinkPrefetch(d, w);

        d.addEventListener('badminton:ajax-success', () => triggerCartBadgePop(d));
        d.addEventListener('click', (event) => {
            const el = event.target && typeof event.target.closest === 'function'
                ? event.target.closest('[data-add-cart], .btn-add-to-cart, .btn-buy-now')
                : null;
            if (el) triggerCartBadgePop(d);
        });
    }

    if (typeof root.document !== 'undefined') {
        if (root.document.readyState === 'loading') {
            root.document.addEventListener('DOMContentLoaded', () => initAll(root.document, root), { once: true });
        } else {
            initAll(root.document, root);
        }
    }

    const api = {
        prefersReducedMotion,
        debounce,
        throttleRaf,
        triggerCartBadgePop,
        collectGalleryImages,
        toggleProduct360View,
        initAll
    };

    root.SmashUxPolish = api;
    root.toggleProduct360View = () => toggleProduct360View(root.document, root);
    return api;
});
