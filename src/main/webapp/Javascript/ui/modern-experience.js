/**
 * ============================================================================
 * SMASH BADMINTON - MODERN EXPERIENCE 2026 JAVASCRIPT SUITE
 * ============================================================================
 * - Production-ready, Ultra-Performance Vanilla ES2024+
 * - Smooth Micro-Interactions, 3D Parallax Tilt, Scroll Reveal Engine
 * - SmashToast Notification System (Icons, Progress Bar, Audio Feedback)
 * - Live Search Autocomplete & Quick Preview Dropdown
 * - Circular Scroll-To-Top Progress Indicator
 * - Cart Bounce Celebration & Dynamic Contrast Guardian
 * ============================================================================
 */

(function () {
    'use strict';

    if (window.__SMASH_MODERN_EXPERIENCE_LOADED__) {
        return;
    }
    window.__SMASH_MODERN_EXPERIENCE_LOADED__ = true;

    // Kiểm tra tùy chọn giảm hiệu ứng chuyển động của hệ điều hành
    function prefersReducedMotion() {
        return !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
    }

    // Mã hóa ký tự HTML đặc biệt để phòng chống XSS
    function escapeHtml(value) {
        return String(value ?? '').replace(/[&<>"']/g, (ch) => (
            { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch]
        ));
    }

    /* ── 1. SMASHTOAST NOTIFICATION ENGINE ── */
    const ToastManager = {
        container: null,
        lastToastTime: 0,
        lastToastMsg: '',

        // Khởi chạy module, nạp dữ liệu và gắn các sự kiện DOM
        init() {
            if (!this.container) {
                let existing = document.getElementById('smashToastContainer');
                if (existing) {
                    this.container = existing;
                } else {
                    this.container = document.createElement('div');
                    this.container.id = 'smashToastContainer';
                    this.container.className = 'smash-toast-container';
                    this.container.setAttribute('aria-live', 'polite');
                    document.body.appendChild(this.container);
                }
            }
        },

        // Hiển thị hoặc kích hoạt thành phần giao diện
        show(message, type = 'success', duration = 3500) {
            this.init();

            // Anti-Spam / Deduplication: Không hiển thị thông báo trùng lặp trong 1.5 giây
            const now = Date.now();
            if (this.lastToastMsg === message && (now - this.lastToastTime) < 1500) {
                return;
            }

            // Kiểm tra nếu thẻ thông báo cùng nội dung đang hiển thị trong container
            if (this.container) {
                const activeToasts = this.container.querySelectorAll('.smash-toast');
                for (let i = 0; i < activeToasts.length; i++) {
                    if (activeToasts[i].textContent && activeToasts[i].textContent.includes(message)) {
                        return;
                    }
                }
                // Giới hạn tối đa 3 toast cùng lúc trên màn hình, tự động dismiss toast cũ nhất
                if (activeToasts.length >= 3) {
                    this.dismiss(activeToasts[0]);
                }
            }

            this.lastToastTime = now;
            this.lastToastMsg = message;

            const toast = document.createElement('div');
            toast.className = `smash-toast toast-${type}`;
            toast.setAttribute('role', 'status');

            const icons = {
                success: '<i class="bi bi-check-circle-fill text-success fs-5"></i>',
                error: '<i class="bi bi-exclamation-triangle-fill text-danger fs-5"></i>',
                info: '<i class="bi bi-info-circle-fill text-primary fs-5"></i>',
                warning: '<i class="bi bi-exclamation-circle-fill text-warning fs-5"></i>'
            };

            const titles = {
                success: 'Thành công',
                error: 'Chú ý',
                info: 'Thông báo',
                warning: 'Cảnh báo'
            };

            toast.innerHTML = `
                <div class="d-flex align-items-center gap-2 flex-grow-1">
                    <span class="toast-icon-wrap">${icons[type] || icons.info}</span>
                    <div style="line-height: 1.35;">
                        <strong class="d-block small toast-title-text" style="font-size: 0.8rem; letter-spacing: 0.2px;">${titles[type] || titles.info}</strong>
                        <span class="toast-message-text" style="font-size: 0.86rem; font-weight: 500;"></span>
                    </div>
                </div>
                <button type="button" class="btn-close ms-2 p-1" style="font-size: 0.7rem;" aria-label="Close"></button>
                <div class="smash-toast-progress" style="animation-duration: ${Number(duration) || 4000}ms;"></div>
            `;
            const msgSpan = toast.querySelector('.toast-message-text');
            if (msgSpan) msgSpan.textContent = String(message ?? '');

            const closeBtn = toast.querySelector('.btn-close');
            closeBtn.addEventListener('click', () => this.dismiss(toast));

            this.container.appendChild(toast);

            // Subtle synthetic audio chime (non-blocking)
            this.playChime(type);

            requestAnimationFrame(() => {
                toast.classList.add('show');
            });

            const timeoutId = setTimeout(() => {
                this.dismiss(toast);
            }, duration);

            toast.addEventListener('mouseenter', () => {
                const prog = toast.querySelector('.smash-toast-progress');
                if (prog) prog.style.animationPlayState = 'paused';
                clearTimeout(timeoutId);
            });

            toast.addEventListener('mouseleave', () => {
                const prog = toast.querySelector('.smash-toast-progress');
                if (prog) prog.style.animationPlayState = 'running';
                setTimeout(() => this.dismiss(toast), 1500);
            });
        },

        // Ẩn hoặc đóng thành phần giao diện
        dismiss(toast) {
            toast.classList.remove('show');
            toast.style.transform = 'translateX(120%)';
            setTimeout(() => {
                if (toast.parentNode) toast.parentNode.removeChild(toast);
            }, 350);
        },

        // Thực thi xử lý cho hàm playChime
        playChime(type) {
            try {
                const AudioCtx = window.AudioContext || window.webkitAudioContext;
                if (!AudioCtx) return;
                const ctx = new AudioCtx();
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();

                osc.type = 'sine';
                const now = ctx.currentTime;
                const freq = type === 'error' ? 280 : (type === 'warning' ? 440 : 680);

                osc.frequency.setValueAtTime(freq, now);
                osc.frequency.exponentialRampToValueAtTime(freq * 1.5, now + 0.12);

                gain.gain.setValueAtTime(0.06, now);
                gain.gain.exponentialRampToValueAtTime(0.001, now + 0.2);

                osc.connect(gain);
                gain.connect(ctx.destination);

                osc.start(now);
                osc.stop(now + 0.2);
            } catch (_) {
                // Ignore audio policy restrictions
            }
        }
    };

    window.SmashToast = {
        success: (msg, duration) => ToastManager.show(msg, 'success', duration),
        error: (msg, duration) => ToastManager.show(msg, 'error', duration),
        info: (msg, duration) => ToastManager.show(msg, 'info', duration),
        warning: (msg, duration) => ToastManager.show(msg, 'warning', duration)
    };

    // Global backwards-compatible shortcut
    window.showToast = function (message, type) {
        ToastManager.show(message, type || 'info');
    };

    /* ── 2. SCROLL REVEAL ENGINE (INTERSECTION OBSERVER) ── */
    function initScrollReveal() {
        const selector = '.product-card-custom, .product-card-mk, .category-card-3d, .explore-tile, .section-title-wrap, .figma-trust-card, .vibe-glass-card';
        const targets = document.querySelectorAll(selector);
        if (!targets.length) return;

        if (prefersReducedMotion() || !('IntersectionObserver' in window)) {
            targets.forEach((el) => {
                el.classList.add('reveal-on-scroll', 'revealed');
                el.style.opacity = '';
                el.style.transform = '';
                el.style.willChange = 'auto';
            });
            return;
        }

        const observer = new IntersectionObserver((entries, obs) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('revealed');
                    entry.target.style.willChange = 'auto';
                    obs.unobserve(entry.target);
                }
            });
        }, {
            threshold: 0.12,
            rootMargin: '0px 0px -40px 0px'
        });

        targets.forEach((el, index) => {
            el.style.opacity = '';
            el.style.transform = '';
            el.classList.add('reveal-on-scroll');
            // Staggered reveal for smooth wave animation
            el.style.transitionDelay = `${(index % 5) * 55}ms`;
            observer.observe(el);
        });
    }

    /* ── 3. 3D PARALLAX CARD TILT INTERACTION ── */
    function init3DCardTilt() {
        // Synchronized with animations.js: CSS GPU hover lift handles hover cleanly without per-frame JS tilt jitter
        return;
    }

    /* ── 4. CIRCULAR SCROLL-TO-TOP BUTTON WITH PROGRESS RING ── */
    function initScrollProgressBtn() {
        const legacyBtn = document.getElementById('vipBackToTopBtn');
        if (legacyBtn && legacyBtn.parentNode) {
            legacyBtn.parentNode.removeChild(legacyBtn);
        }
        const existingBtn = document.getElementById('smashScrollProgressBtn');
        if (existingBtn && existingBtn.parentNode) {
            existingBtn.parentNode.removeChild(existingBtn);
        }
        return;
    }

    // Khởi tạo thành phần và sự kiện cho ScrollProgressBtnLegacyDisabled
    function initScrollProgressBtnLegacyDisabled() {

        // Defer to footer #btt-btn if already rendered on the page to avoid stacked buttons
        if (document.getElementById('btt-btn')) {
            const existingBtn = document.getElementById('smashScrollProgressBtn');
            if (existingBtn && existingBtn.parentNode) {
                existingBtn.parentNode.removeChild(existingBtn);
            }
            return;
        }

        let btn = document.getElementById('smashScrollProgressBtn');
        if (!btn) {
            btn = document.createElement('button');
            btn.id = 'smashScrollProgressBtn';
            btn.className = 'scroll-progress-btn';
            btn.setAttribute('aria-label', 'Cuộn lên đầu trang');
            btn.setAttribute('title', 'Lên đầu trang');
            btn.innerHTML = `
                <svg class="scroll-progress-svg" width="48" height="48" viewBox="0 0 48 48">
                    <circle class="scroll-progress-circle-bg" cx="24" cy="24" r="22"></circle>
                    <circle class="scroll-progress-circle" cx="24" cy="24" r="22"></circle>
                </svg>
                <i class="bi bi-chevron-up scroll-progress-icon"></i>
            `;
            document.body.appendChild(btn);

            btn.addEventListener('click', () => {
                window.scrollTo({
                    top: 0,
                    behavior: prefersReducedMotion() ? 'auto' : 'smooth'
                });
            });
        }

        const circle = btn.querySelector('.scroll-progress-circle');
        const circumference = 2 * Math.PI * 22; // ~138.2
        circle.style.strokeDasharray = `${circumference}`;
        circle.style.strokeDashoffset = `${circumference}`;

        // Cập nhật và đồng bộ Scroll
        function updateScroll() {
            const scrollTotal = document.documentElement.scrollHeight - window.innerHeight;
            const scrollCurrent = window.scrollY || document.documentElement.scrollTop;

            if (scrollCurrent > 240) {
                btn.classList.add('visible');
            } else {
                btn.classList.remove('visible');
            }

            if (scrollTotal > 0) {
                const fraction = Math.min(1, Math.max(0, scrollCurrent / scrollTotal));
                const offset = circumference - (fraction * circumference);
                circle.style.strokeDashoffset = `${offset}`;
            }
        }

        window.addEventListener('scroll', updateScroll, { passive: true });
        updateScroll();
    }

    /* ── 5. SMART LIVE SEARCH & AUTOCOMPLETE PREVIEW ── */
    function initSmartLiveSearch() {
        const searchInput = document.getElementById('headerSearchInput');
        if (!searchInput) return;

        const wrapper = searchInput.closest('.search-input-group') || searchInput.parentElement;
        if (!wrapper) return;

        let dropdown = wrapper.querySelector('.live-search-dropdown');
        if (!dropdown) {
            dropdown = document.createElement('div');
            dropdown.className = 'live-search-dropdown';
            dropdown.setAttribute('role', 'listbox');
            wrapper.appendChild(dropdown);
        }

        let debounceTimer = null;

        searchInput.addEventListener('input', (e) => {
            const query = e.target.value.trim();
            clearTimeout(debounceTimer);

            if (query.length < 2) {
                dropdown.style.display = 'none';
                dropdown.innerHTML = '';
                return;
            }

            debounceTimer = setTimeout(() => {
                fetchSearchResults(query, dropdown);
            }, 260);
        });

        // Close on click outside
        document.addEventListener('click', (e) => {
            if (!wrapper.contains(e.target)) {
                dropdown.style.display = 'none';
            }
        });

        searchInput.addEventListener('focus', () => {
            if (dropdown.children.length > 0) {
                dropdown.style.display = 'block';
            }
        });
    }

    // Đọc và lấy dữ liệu SearchResults
    function fetchSearchResults(query, dropdown) {
        // Collect product cards already rendered on page or call search API
        const contextPath = window.location.pathname.split('/')[1] ? `/${window.location.pathname.split('/')[1]}` : '';
        const searchUrl = `${contextPath}/search?q=${encodeURIComponent(query)}`;

        // Build elegant preview items from DOM or API
        const items = [];
        const productLinks = document.querySelectorAll('.product-title, .product-card-custom .card-title a, .product-title-mk');

        productLinks.forEach(link => {
            const text = link.textContent.trim();
            if (text.toLowerCase().includes(query.toLowerCase()) && items.length < 5) {
                const card = link.closest('.product-card-custom, .product-card-mk, .card');
                const img = card ? card.querySelector('img') : null;
                const price = card ? card.querySelector('.product-price-value, .product-price-mk, .product-price') : null;

                items.push({
                    title: text,
                    url: link.getAttribute('href'),
                    img: img ? img.src : '',
                    price: price ? price.textContent.trim() : ''
                });
            }
        });

        if (items.length > 0) {
            let html = `
                <div class="px-3 py-1.5 border-bottom small fw-bold text-muted d-flex justify-content-between align-items-center">
                    <span>GỢI Ý NHANH</span>
                    <span class="badge bg-light text-dark font-monospace">${items.length} kết quả</span>
                </div>
            `;

            items.forEach(it => {
                const safeTitle = escapeHtml(it.title);
                const safeUrl = escapeHtml(it.url);
                const safeImg = escapeHtml(it.img);
                const safePrice = escapeHtml(it.price);
                html += `
                    <a href="${safeUrl}" class="live-search-item">
                        ${it.img ? `<img src="${safeImg}" class="live-search-thumb" alt="${safeTitle}">` : '<i class="bi bi-box-seam fs-3 text-muted"></i>'}
                        <div class="flex-grow-1 text-truncate">
                            <div class="fw-bold text-truncate" style="font-size: 0.88rem;">${safeTitle}</div>
                            ${it.price ? `<div class="text-success fw-bold small">${safePrice}</div>` : ''}
                        </div>
                        <i class="bi bi-arrow-right text-muted small"></i>
                    </a>
                `;
            });

            const safeQuery = escapeHtml(query);
            html += `
                <div class="pt-2 border-top text-center">
                    <a href="${escapeHtml(searchUrl)}" class="btn btn-sm btn-link text-success fw-bold text-decoration-none">
                        Xem tất cả kết quả cho "${safeQuery}" <i class="bi bi-arrow-right"></i>
                    </a>
                </div>
            `;

            dropdown.innerHTML = html;
            dropdown.style.display = 'block';
        } else {
            dropdown.innerHTML = `
                <div class="p-3 text-center text-muted">
                    <i class="bi bi-search fs-4 d-block mb-1 opacity-50"></i>
                    <span class="small">Bấm Enter để tìm kiếm đầy đủ "<strong>${escapeHtml(query)}</strong>"</span>
                </div>
            `;
            dropdown.style.display = 'block';
        }
    }

    /* ── 6. CART MICRO-INTERACTIONS & CELEBRATION ── */
    function initCartCelebration() {
        const cartForms = document.querySelectorAll('form[action*="/cart"]');

        cartForms.forEach(form => {
            if (form.__cartCelebrationBound) return;
            form.__cartCelebrationBound = true;

            form.addEventListener('submit', function (e) {
                if (typeof form.checkValidity === 'function' && !form.checkValidity()) {
                    return;
                }

                const btn = form.querySelector('button[type="submit"]');
                if (btn) {
                    btn.classList.add('is-submitting');
                    if (!prefersReducedMotion()) {
                        btn.classList.add('cart-bounce');
                        setTimeout(() => btn.classList.remove('cart-bounce'), 450);
                    }
                    setTimeout(() => btn.classList.remove('is-submitting'), 1500);
                }

                if (!prefersReducedMotion()) {
                    const cartBadges = document.querySelectorAll('.action-badge, .action-item-cart');
                    cartBadges.forEach(b => {
                        b.classList.add('cart-bounce');
                        setTimeout(() => b.classList.remove('cart-bounce'), 500);
                    });
                }

                if (window.SmashToast) {
                    window.SmashToast.success('Đã thêm sản phẩm vào giỏ hàng!', 3000);
                }
            });
        });
    }

    /* ── 7. KEYBOARD SHORTCUTS ── */
    function initKeyboardShortcuts() {
        document.addEventListener('keydown', (e) => {
            // Ignore if active in input / textarea
            const tag = document.activeElement ? document.activeElement.tagName.toLowerCase() : '';
            const isInput = tag === 'input' || tag === 'textarea' || tag === 'select';

            // '/' to focus search
            if (e.key === '/' && !isInput) {
                e.preventDefault();
                const search = document.getElementById('headerSearchInput');
                if (search) {
                    search.focus();
                    search.select();
                }
            }

            // 'Esc' closes live search, lightbox, or modals
            if (e.key === 'Escape') {
                const searchDropdown = document.querySelector('.live-search-dropdown');
                if (searchDropdown) searchDropdown.style.display = 'none';
            }

            // 't' or 'T' toggles theme mode
            if ((e.key === 't' || e.key === 'T') && !isInput && !e.ctrlKey && !e.metaKey && !e.altKey) {
                if (typeof window.toggleThemeMode === 'function') {
                    window.toggleThemeMode();
                }
            }
        });
    }

    /* ── 8. READABILITY & ZERO COLOR BLEED GUARDIAN ── */
    function sanitizeContrast() {
        // Enforce high contrast on dropdown items and headers
        const dropdownItems = document.querySelectorAll('.dropdown-item');
        dropdownItems.forEach(item => {
            item.style.setProperty('transition', 'all 0.2s cubic-bezier(0.16, 1, 0.3, 1)', 'important');
        });
    }

    /* ── INITIALIZER ON DOM READY ── */
    function boot() {
        initScrollReveal();
        init3DCardTilt();
        initScrollProgressBtn();
        initSmartLiveSearch();
        initCartCelebration();
        initKeyboardShortcuts();
        sanitizeContrast();
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', boot);
    } else {
        boot();
    }

    // Re-verify on theme change
    window.addEventListener('themeChanged', () => {
        sanitizeContrast();
    });

})();
