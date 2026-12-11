/* ============================================================
   ENTERPRISE ANIMATIONS & INTERACTIONS - JavaScript Suite
   Version: 3.0 Enterprise
   ============================================================ */

(function () {
    'use strict';

    if (window.__SMASH_ANIMATIONS_LOADED__) {
        return;
    }
    window.__SMASH_ANIMATIONS_LOADED__ = true;

    // Kiểm tra tùy chọn giảm hiệu ứng chuyển động của hệ điều hành
    function prefersReducedMotion() {
        return !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
    }

    // Theme Initializer (instant, before first paint)
    (function initThemeInstant() {
        const isV2 = document.documentElement.getAttribute('data-version') === 'v2' ||
                     document.documentElement.getAttribute('data-theme') === 'dark' ||
                     (document.body && (document.body.classList.contains('cyber-body') || document.body.classList.contains('cyber-admin-body')));
        const saved = localStorage.getItem('smash_theme');
        const sysDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
        const theme = isV2 ? 'dark' : (saved || (sysDark ? 'dark' : 'light'));
        document.documentElement.setAttribute('data-theme', theme);
        if (document.body) {
            document.body.setAttribute('data-theme', theme);
        }
    })();

    // Expose toggleThemeMode globally so onclick="toggleThemeMode()" in JSP works
    window.toggleThemeMode = function () {
        const isV2 = document.documentElement.getAttribute('data-version') === 'v2' ||
                     (document.body && (document.body.classList.contains('cyber-body') || document.body.classList.contains('cyber-admin-body')));
        if (isV2) {
            document.documentElement.setAttribute('data-theme', 'dark');
            if (document.body) document.body.setAttribute('data-theme', 'dark');
            return;
        }
        const cur = document.documentElement.getAttribute('data-theme') || 'light';
        const next = cur === 'dark' ? 'light' : 'dark';
        document.documentElement.setAttribute('data-theme', next);
        if (document.body) {
            document.body.setAttribute('data-theme', next);
        }
        localStorage.setItem('smash_theme', next);
        _updateThemeUI(next);
        const btns = document.querySelectorAll('#themeToggleBtn, .theme-toggle-btn');
        btns.forEach(function (b) {
            b.style.transform = 'scale(0.8) rotate(180deg)';
            b.style.transition = 'transform 0.35s cubic-bezier(0.16, 1, 0.3, 1)';
            setTimeout(function () { b.style.transform = ''; }, 350);
        });
        window.dispatchEvent(new CustomEvent('themeChanged', { detail: { theme: next } }));
    };

    // Cập nhật và đồng bộ ThemeUI
    function _updateThemeUI(theme) {
        const label = theme === 'dark' ? 'Sáng' : 'Tối';
        const title = theme === 'dark' ? 'Chuyển sang giao diện Sáng' : 'Chuyển sang giao diện Tối';
        const desktopBtn = document.getElementById('themeToggleBtn');
        if (desktopBtn) {
            desktopBtn.textContent = '';
            const iEl = document.createElement('i');
            iEl.className = theme === 'dark' ? 'bi bi-sun-fill text-warning' : 'bi bi-moon-stars-fill text-primary';
            const sp = document.createElement('span');
            sp.className = 'd-none d-xl-inline ms-1';
            sp.textContent = label;
            desktopBtn.append(iEl, ' ', sp);
            desktopBtn.setAttribute('title', title);
        }
        document.querySelectorAll('.theme-toggle-btn').forEach(function (btn) {
            btn.textContent = '';
            const iEl = document.createElement('i');
            iEl.className = theme === 'dark' ? 'bi bi-sun-fill text-warning' : 'bi bi-moon-stars-fill';
            btn.append(iEl, ' ' + label);
            btn.setAttribute('title', title);
        });
    }

    // Cleanup any lingering legacy cursor elements
    (function cleanUpLegacyCursor() {
        const existingDot = document.querySelector('.custom-cursor-dot');
        if (existingDot) existingDot.remove();
        const existingGlow = document.querySelector('.custom-cursor-glow');
        if (existingGlow) existingGlow.remove();
    })();

    // Confetti Cannon
    window.triggerConfetti = function () {
        if (prefersReducedMotion()) return;
        const canvas = document.createElement('canvas');
        canvas.style.cssText = 'position:fixed;top:0;left:0;width:100vw;height:100vh;pointer-events:none;z-index:9999999;';
        document.body.appendChild(canvas);
        const ctx = canvas.getContext('2d');
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
        const colors = ['#2563eb','#38bdf8','#fbbf24','#ef4444','#10b981','#8b5cf6','#ec4899','#f97316'];
        const pieces = [];
        for (let i = 0; i < 180; i++) {
            pieces.push({
                x: canvas.width / 2, y: canvas.height * 0.3,
                w: Math.random() * 12 + 6, h: Math.random() * 8 + 4,
                color: colors[Math.floor(Math.random() * colors.length)],
                vx: (Math.random() - 0.5) * 28,
                vy: (Math.random() - 0.8) * 30,
                rot: Math.random() * 360,
                rs: (Math.random() - 0.5) * 14,
                op: 1
            });
        }
        let raf;
        // Thực thi xử lý cho hàm frame
        function frame() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            let alive = 0;
            pieces.forEach(function (p) {
                p.x += p.vx; p.y += p.vy;
                p.vy += 0.5; p.vx *= 0.98;
                p.rot += p.rs; p.op -= 0.008;
                if (p.op > 0) {
                    alive++;
                    ctx.save();
                    ctx.translate(p.x, p.y);
                    ctx.rotate(p.rot * Math.PI / 180);
                    ctx.globalAlpha = Math.max(0, p.op);
                    ctx.fillStyle = p.color;
                    ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h);
                    ctx.restore();
                }
            });
            if (alive > 0) raf = requestAnimationFrame(frame);
            else { cancelAnimationFrame(raf); canvas.remove(); }
        }
        frame();
    };

    // Web Audio API Micro-Chime Sound Generator
    function playAudioChime(type) {
        try {
            const AudioCtx = window.AudioContext || window.webkitAudioContext;
            if (!AudioCtx) return;
            const ctx = new AudioCtx();
            if (ctx.state === 'suspended') {
                ctx.resume();
            }
            const osc = ctx.createOscillator();
            const gain = ctx.createGain();
            osc.connect(gain);
            gain.connect(ctx.destination);

            const now = ctx.currentTime;
            if (type === 'success') {
                osc.type = 'sine';
                osc.frequency.setValueAtTime(587.33, now); // D5
                osc.frequency.exponentialRampToValueAtTime(880, now + 0.12); // A5
                gain.gain.setValueAtTime(0.08, now);
                gain.gain.exponentialRampToValueAtTime(0.001, now + 0.28);
                osc.start(now);
                osc.stop(now + 0.28);
            } else if (type === 'error') {
                osc.type = 'triangle';
                osc.frequency.setValueAtTime(329.63, now); // E4
                osc.frequency.setValueAtTime(261.63, now + 0.08); // C4
                gain.gain.setValueAtTime(0.12, now);
                gain.gain.exponentialRampToValueAtTime(0.001, now + 0.25);
                osc.start(now);
                osc.stop(now + 0.25);
            } else {
                osc.type = 'sine';
                osc.frequency.setValueAtTime(523.25, now); // C5
                gain.gain.setValueAtTime(0.06, now);
                gain.gain.exponentialRampToValueAtTime(0.001, now + 0.2);
                osc.start(now);
                osc.stop(now + 0.2);
            }
        } catch (e) {
            // Audio context restricted by browser autoplay policy
        }
    }

    // Upgraded Toast Notification System (Luxury 2026 Edition)
    window.showToast = function (message, type, duration) {
        type = type || 'success';
        duration = duration || 3600;
        const colors = {
            success: { bg: 'linear-gradient(135deg, #10b981 0%, #047857 100%)', bar: '#6ee7b7', icon: 'bi-check-circle-fill', glow: 'rgba(16, 185, 129, 0.4)' },
            error:   { bg: 'linear-gradient(135deg, #ef4444 0%, #b91c1c 100%)', bar: '#fca5a5', icon: 'bi-exclamation-octagon-fill', glow: 'rgba(239, 68, 68, 0.4)' },
            warning: { bg: 'linear-gradient(135deg, #f59e0b 0%, #b45309 100%)', bar: '#fde68a', icon: 'bi-exclamation-triangle-fill', glow: 'rgba(245, 158, 11, 0.4)' },
            info:    { bg: 'linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%)', bar: '#93c5fd', icon: 'bi-info-circle-fill', glow: 'rgba(59, 130, 246, 0.4)' }
        };
        const c = colors[type] || colors.success;
        playAudioChime(type);

        const container = document.getElementById('toast-container') || (function () {
            const cEl = document.createElement('div');
            cEl.id = 'toast-container';
            cEl.style.cssText = 'position:fixed;top:28px;right:28px;z-index:9999999;display:flex;flex-direction:column;gap:12px;max-width:380px;pointer-events:none;';
            document.body.appendChild(cEl);
            return cEl;
        })();

        const toast = document.createElement('div');
        toast.className = 'vip-toast-item';
        toast.style.cssText = 'pointer-events:auto;background:' + c.bg + ';color:#ffffff;padding:14px 18px;border-radius:16px;display:flex;align-items:center;gap:12px;font-size:0.9rem;font-weight:600;box-shadow:0 20px 40px -10px ' + c.glow + ', 0 0 0 1px rgba(255,255,255,0.15);transform:translateX(120%) scale(0.9);opacity:0;transition:all 0.4s cubic-bezier(0.16, 1, 0.3, 1);position:relative;overflow:hidden;min-width:300px;backdrop-filter:blur(8px);';

        const iconBox = document.createElement('div');
        iconBox.style.cssText = 'width:34px;height:34px;border-radius:50%;background:rgba(255,255,255,0.2);display:flex;align-items:center;justify-content:center;flex-shrink:0;';
        const iconEl = document.createElement('i');
        iconEl.className = 'bi ' + c.icon;
        iconEl.style.fontSize = '1.15rem';
        iconBox.appendChild(iconEl);

        const textEl = document.createElement('div');
        textEl.style.cssText = 'flex-grow:1;line-height:1.4;';
        textEl.textContent = String(message || '');

        const closeBtn = document.createElement('button');
        closeBtn.type = 'button';
        closeBtn.style.cssText = 'background:none;border:none;color:rgba(255,255,255,0.7);cursor:pointer;padding:4px;font-size:1rem;line-height:1;transition:color 0.2s;';
        closeBtn.addEventListener('mouseenter', function () { closeBtn.style.color = '#fff'; });
        closeBtn.addEventListener('mouseleave', function () { closeBtn.style.color = 'rgba(255,255,255,0.7)'; });
        const closeIcon = document.createElement('i');
        closeIcon.className = 'bi bi-x-lg';
        closeBtn.appendChild(closeIcon);

        const progressBar = document.createElement('div');
        progressBar.style.cssText = 'position:absolute;bottom:0;left:0;height:3px;background:' + c.bar + ';width:100%;transition:width ' + (duration / 1000) + 's linear;';

        toast.append(iconBox, textEl, closeBtn, progressBar);
        container.appendChild(toast);

        // Ẩn hoặc đóng Toast
        function dismissToast() {
            toast.style.transform = 'translateX(130%) scale(0.85)';
            toast.style.opacity = '0';
            // Cập nhật và đồng bộ Timeout
            setTimeout(function () {
                if (toast.parentNode) toast.parentNode.removeChild(toast);
            }, 420);
        }

        closeBtn.addEventListener('click', dismissToast);

        // Thực thi xử lý cho hàm requestAnimationFrame
        requestAnimationFrame(function () {
            // Thực thi xử lý cho hàm requestAnimationFrame
            requestAnimationFrame(function () {
                toast.style.transform = 'translateX(0) scale(1)';
                toast.style.opacity = '1';
                progressBar.style.width = '0%';
            });
        });

        setTimeout(dismissToast, duration);
    };

    // Scroll Reveal with IntersectionObserver (skip elements already managed by modern-experience.js)
    function initScrollReveal() {
        const els = document.querySelectorAll('.scroll-reveal:not(.reveal-on-scroll),.bento-card:not(.reveal-on-scroll),.card-premium:not(.reveal-on-scroll)');
        if (!els.length) return;
        if (prefersReducedMotion() || !window.IntersectionObserver) {
            els.forEach(function (el) {
                el.classList.add('in-view');
                el.style.opacity = '';
                el.style.transform = '';
            });
            return;
        }
        const obs = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add('in-view');
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                    entry.target.style.willChange = 'auto';
                    obs.unobserve(entry.target);
                }
            });
        }, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });
        els.forEach(function (el) {
            el.style.opacity = '0';
            el.style.transform = 'translateY(28px)';
            el.style.transition = 'opacity 0.55s cubic-bezier(0.16,1,0.3,1), transform 0.55s cubic-bezier(0.16,1,0.3,1)';
            el.style.willChange = 'opacity, transform';
            obs.observe(el);
        });
    }

    // Sticky Navbar scroll effect
    function initNavbar() {
        const nav = document.getElementById('mainNav') || document.querySelector('.nav-main');
        if (!nav) return;
        let ticking = false;
        window.addEventListener('scroll', function () {
            if (!ticking) {
                // Thực thi xử lý cho hàm requestAnimationFrame
                requestAnimationFrame(function () {
                    nav.classList.toggle('scrolled', window.scrollY > 80);
                    ticking = false;
                });
                ticking = true;
            }
        }, { passive: true });
    }

    // Input focus ring glow (Badminton Emerald)
    function initInputGlow() {
        const inputs = document.querySelectorAll('input:not([type=hidden]),select,textarea');
        inputs.forEach(function (inp) {
            inp.addEventListener('focus', function () {
                this.style.boxShadow = '0 0 0 4px rgba(5,150,105,0.18)';
                this.style.borderColor = '#059669';
            });
            inp.addEventListener('blur', function () {
                this.style.boxShadow = '';
                this.style.borderColor = '';
            });
        });
    }

    // Button click ripple
    function initButtonRipple() {
        if (prefersReducedMotion()) return;
        document.addEventListener('click', function (e) {
            const btn = e.target.closest('.btn, button:not(#themeToggleBtn):not(.theme-toggle-btn)');
            if (!btn || btn.classList.contains('no-ripple')) return;
            const r = document.createElement('span');
            const rect = btn.getBoundingClientRect();
            const size = Math.max(rect.width, rect.height);
            r.style.cssText = 'position:absolute;border-radius:50%;transform:scale(0);animation:_ripple 0.5s linear;pointer-events:none;background:rgba(255,255,255,0.3);width:' + size + 'px;height:' + size + 'px;left:' + (e.clientX - rect.left - size / 2) + 'px;top:' + (e.clientY - rect.top - size / 2) + 'px;';
            if (getComputedStyle(btn).position === 'static') btn.style.position = 'relative';
            btn.style.overflow = 'hidden';
            btn.appendChild(r);
            setTimeout(function () { if (r.parentNode) r.parentNode.removeChild(r); }, 520);
        });
        if (!document.getElementById('_rippleKF')) {
            const s = document.createElement('style');
            s.id = '_rippleKF';
            s.textContent = '@keyframes _ripple{to{transform:scale(4);opacity:0}}';
            document.head.appendChild(s);
        }
    }

    // ============================================================
    // UNIVERSAL BOOTSTRAP 5 CONFIRMATION MODAL SYSTEM
    // Thay thế 100% browser confirm() nguyên thủy bằng Modal VIP
    // ============================================================
    function ensureConfirmModal() {
        let modalEl = document.getElementById('globalConfirmModal');
        if (!modalEl) {
            modalEl = document.createElement('div');
            modalEl.id = 'globalConfirmModal';
            modalEl.className = 'modal fade';
            modalEl.tabIndex = -1;
            modalEl.setAttribute('aria-hidden', 'true');
            modalEl.innerHTML =
                '<div class="modal-dialog modal-dialog-centered" style="max-width:440px;">' +
                    '<div class="modal-content border-0 shadow-lg" style="border-radius:24px;overflow:hidden;background:var(--surface,#fff);">' +
                        '<div class="modal-header border-0 pb-0 pt-4 px-4">' +
                            '<div class="d-flex align-items-center gap-3">' +
                                '<div id="globalConfirmIconWrap" class="rounded-circle d-flex align-items-center justify-content-center" ' +
                                     'style="width:52px;height:52px;background:rgba(239,68,68,0.12);color:#ef4444;font-size:1.6rem;flex-shrink:0;">' +
                                    '<i id="globalConfirmIcon" class="bi bi-shield-exclamation"></i>' +
                                '</div>' +
                                '<div>' +
                                    '<h5 class="modal-title fw-bold mb-0" id="globalConfirmTitle" style="color:var(--text,#0f172a);font-size:1.15rem;">Xác nhận hành động</h5>' +
                                    '<small class="text-muted" style="font-size:0.8rem;">Vui lòng kiểm tra kỹ trước khi tiếp tục</small>' +
                                '</div>' +
                            '</div>' +
                            '<button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>' +
                        '</div>' +
                        '<div class="modal-body px-4 py-3" id="globalConfirmMessage" style="color:var(--text-2,#475569);font-size:0.95rem;line-height:1.6;">' +
                            'Bạn có chắc chắn muốn thực hiện hành động này?' +
                        '</div>' +
                        '<div class="modal-footer border-0 pt-1 pb-4 px-4 gap-2 d-flex justify-content-end">' +
                            '<button type="button" class="btn btn-light rounded-pill px-4 fw-semibold border" data-bs-dismiss="modal" id="globalConfirmCancelBtn">Hủy bỏ</button>' +
                            '<button type="button" class="btn btn-danger rounded-pill px-4 fw-bold shadow-sm" id="globalConfirmSubmitBtn">Đồng ý</button>' +
                        '</div>' +
                    '</div>' +
                '</div>';
            document.body.appendChild(modalEl);
        }
        return modalEl;
    }

    let pendingConfirmCallback = null;

    window.showConfirmModal = function (options) {
        options = options || {};
        let modalEl = ensureConfirmModal();
        const titleEl = document.getElementById('globalConfirmTitle');
        const msgEl = document.getElementById('globalConfirmMessage');
        const submitBtn = document.getElementById('globalConfirmSubmitBtn');
        const iconWrap = document.getElementById('globalConfirmIconWrap');
        const icon = document.getElementById('globalConfirmIcon');

        if (titleEl) titleEl.textContent = options.title || 'Xác nhận hành động';
        if (msgEl) msgEl.textContent = options.message || 'Bạn có chắc chắn muốn tiếp tục?';

        if (submitBtn) {
            submitBtn.textContent = options.confirmText || 'Đồng ý';
            if (options.isSuccess || options.variant === 'success') {
                submitBtn.className = 'btn btn-success rounded-pill px-4 fw-bold shadow-sm';
                submitBtn.style.background = '#059669';
                submitBtn.style.borderColor = '#059669';
                if (iconWrap) { iconWrap.style.background = 'rgba(5,150,105,0.12)'; iconWrap.style.color = '#059669'; }
                if (icon) icon.className = 'bi bi-check-circle-fill';
            } else if (options.isWarning || options.variant === 'warning') {
                submitBtn.className = 'btn btn-warning rounded-pill px-4 fw-bold shadow-sm text-dark';
                if (iconWrap) { iconWrap.style.background = 'rgba(245,158,11,0.12)'; iconWrap.style.color = '#f59e0b'; }
                if (icon) icon.className = 'bi bi-exclamation-circle-fill';
            } else {
                submitBtn.className = 'btn btn-danger rounded-pill px-4 fw-bold shadow-sm';
                submitBtn.style.background = '';
                submitBtn.style.borderColor = '';
                if (iconWrap) { iconWrap.style.background = 'rgba(239,68,68,0.12)'; iconWrap.style.color = '#ef4444'; }
                if (icon) icon.className = 'bi bi-shield-exclamation';
            }
        }

        pendingConfirmCallback = typeof options.onConfirm === 'function' ? options.onConfirm : null;

        if (window.bootstrap && window.bootstrap.Modal) {
            try {
                const bsModal = window.bootstrap.Modal.getOrCreateInstance(modalEl);
                bsModal.show();
                return;
            } catch (err) {
                console.warn('[animations.js] Bootstrap Modal error, falling back to window.confirm:', err);
            }
        }

        // Fallback: Sử dụng window.confirm nguyên bản để đảm bảo thao tác không bao giờ bị nghẽn
        const confirmMsg = options.message || 'Bạn có chắc chắn muốn thực hiện hành động này?';
        if (window.confirm(confirmMsg)) {
            if (pendingConfirmCallback) {
                const cb = pendingConfirmCallback;
                pendingConfirmCallback = null;
                cb();
            }
        } else {
            pendingConfirmCallback = null;
        }
    };

    // Auto-modernize any elements with inline onclick*="confirm("
    function modernizeConfirmElements(root) {
        root = root || document;
        const targets = root.querySelectorAll('[onclick*="confirm("]');
        targets.forEach(function (el) {
            const onclickAttr = el.getAttribute('onclick');
            if (onclickAttr) {
                const match = onclickAttr.match(/confirm\s*\(\s*(['"])(.*?)\1\s*\)/);
                if (match && match[2]) {
                    el.setAttribute('data-confirm', match[2]);
                    el.removeAttribute('onclick');
                }
            }
        });
    }

    // Global click interceptor for [data-confirm]
    document.addEventListener('click', function (e) {
        const trigger = e.target.closest('[data-confirm]');
        if (!trigger) return;

        e.preventDefault();
        e.stopPropagation();

        const msg = trigger.getAttribute('data-confirm') || 'Bạn có chắc chắn muốn thực hiện hành động này?';
        const title = trigger.getAttribute('data-confirm-title') || 'Xác nhận thao tác';
        const isSuccess = trigger.classList.contains('text-success') || trigger.classList.contains('btn-success');
        const isWarning = trigger.classList.contains('text-warning') || trigger.classList.contains('btn-warning');

        window.showConfirmModal({
            title: title,
            message: msg,
            variant: isSuccess ? 'success' : (isWarning ? 'warning' : 'danger'),
            onConfirm: function () {
                if (trigger.tagName === 'A' && trigger.href && !trigger.href.startsWith('javascript:')) {
                    window.location.href = trigger.href;
                } else if (trigger.type === 'submit' || trigger.closest('form')) {
                    const form = trigger.closest('form');
                    if (form) {
                        if (trigger.name) {
                            const hidden = document.createElement('input');
                            hidden.type = 'hidden';
                            hidden.name = trigger.name;
                            hidden.value = trigger.value || '';
                            form.appendChild(hidden);
                        }
                        form.submit();
                    }
                }
            }
        });
    }, true);

    // 3D Tilt & Mouse Dynamic Reflection on Cards (Disabled per user request)
    function initCard3DTilt() {}

    // Magnetic Button Effect (Disabled per user request)
    function initMagneticButtons() {}

    // Smooth Number Counter Animation with Suffix preservation
    function initCounterAnimation() {
        if (!('IntersectionObserver' in window)) return;
        const counters = document.querySelectorAll('.counter-val, [data-count]');
        if (!counters.length) return;

        const observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    const el = entry.target;
                    const rawText = (el.innerText || '').trim();
                    const hasPlus = rawText.indexOf('+') !== -1;
                    const suffix = el.getAttribute('data-suffix') || (hasPlus ? '+' : '');
                    const prefix = el.getAttribute('data-prefix') || '';
                    const target = parseFloat(el.getAttribute('data-count') || rawText.replace(/[^0-9.-]/g, ''));
                    if (isNaN(target)) return;
                    observer.unobserve(el);

                    if (prefersReducedMotion()) {
                        el.innerText = prefix + target.toLocaleString('vi-VN') + suffix;
                        return;
                    }

                    const start = 0;
                    const duration = 1200;
                    let startTime = null;

                    // Thực thi xử lý cho hàm step
                    function step(timestamp) {
                        if (!startTime) startTime = timestamp;
                        const progress = Math.min((timestamp - startTime) / duration, 1);
                        const easeOutProgress = 1 - Math.pow(1 - progress, 3);
                        const current = Math.floor(start + (target - start) * easeOutProgress);
                        el.innerText = prefix + current.toLocaleString('vi-VN') + suffix;
                        if (progress < 1) {
                            window.requestAnimationFrame(step);
                        } else {
                            el.innerText = prefix + target.toLocaleString('vi-VN') + suffix;
                        }
                    }
                    window.requestAnimationFrame(step);
                }
            });
        }, { threshold: 0.2 });

        counters.forEach(function (c) { observer.observe(c); });
    }

    // Dynamic Top Scroll Progress Bar
    function initScrollProgress() {
        let bar = document.getElementById('vip-scroll-progress');
        if (!bar) {
            bar = document.createElement('div');
            bar.id = 'vip-scroll-progress';
            document.body.appendChild(bar);
        }
        let ticking = false;
        window.addEventListener('scroll', function () {
            if (!ticking) {
                window.requestAnimationFrame(function () {
                    const winScroll = document.documentElement.scrollTop || document.body.scrollTop;
                    const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
                    if (height > 0) {
                        const scrolled = (winScroll / height) * 100;
                        bar.style.width = Math.min(Math.max(scrolled, 0), 100) + '%';
                    }
                    ticking = false;
                });
                ticking = true;
            }
        }, { passive: true });
    }

    // Card Mouse Spotlight Tracker (Disabled per user request)
    function initCardSpotlight() {}

    // Floating Back To Top Button (Disabled: unified bottom-left #uxScrollTopBtn is active)
    function initBackToTop() {
        const dup = document.getElementById('vipBackToTopBtn');
        if (dup && dup.parentNode) dup.parentNode.removeChild(dup);
    }

    // Global Image Error Graceful Fallback
    function initImageFallbacks() {
        window.addEventListener('error', function (e) {
            const el = e.target;
            if (el && el.tagName === 'IMG' && !el.dataset.fallbackApplied) {
                el.dataset.fallbackApplied = 'true';
                const context = window.location.pathname.split('/')[1];
                const prefix = context ? ('/' + context) : '';
                el.src = prefix + '/assets/img/no-product-image.svg?v=2026';
                el.classList.add('img-fallback-applied');
            }
        }, true);
    }

    // Quantity Stepper Micro-Interaction
    function initQuantityInteractions() {
        document.addEventListener('click', function (e) {
            const btn = e.target.closest('.qty-btn, .btn-qty-minus, .btn-qty-plus');
            if (!btn) return;
            btn.style.transform = 'scale(0.88)';
            // Cập nhật và đồng bộ Timeout
            setTimeout(function () {
                btn.style.transform = '';
            }, 180);
        });
    }

    // DOMContentLoaded init
    document.addEventListener('DOMContentLoaded', function () {
        _updateThemeUI(document.documentElement.getAttribute('data-theme') || 'light');
        initScrollProgress();
        initBackToTop();
        initImageFallbacks();
        initQuantityInteractions();
        initScrollReveal();
        initNavbar();
        initInputGlow();
        initButtonRipple();
        initCard3DTilt();
        initCardSpotlight();
        initMagneticButtons();
        initCounterAnimation();
        modernizeConfirmElements();

        let modalEl = ensureConfirmModal();
        const submitBtn = document.getElementById('globalConfirmSubmitBtn');
        if (submitBtn) {
            submitBtn.addEventListener('click', function () {
                if (window.bootstrap && window.bootstrap.Modal) {
                    const bsModal = window.bootstrap.Modal.getInstance(modalEl);
                    if (bsModal) bsModal.hide();
                }
                if (pendingConfirmCallback) {
                    const cb = pendingConfirmCallback;
                    pendingConfirmCallback = null;
                    cb();
                }
            });
        }

        // Auto confetti on celebration pages
        if (document.querySelector('.celebration-page')) {
            setTimeout(window.triggerConfetti, 500);
        }
    });

})();
