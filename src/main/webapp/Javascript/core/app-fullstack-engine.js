/**
 * BadmintonShop Full-Stack JavaScript Engine (ES6+)
 * Unified CSRF-aware Fetch API client, strict client-side validation,
 * live DOM updates, debounced table filtering, and centralized toast feedback.
 */
(function (global) {
    'use strict';

    if (global.__BADMINTON_FULLSTACK_ENGINE_LOADED__) {
        return;
    }
    global.__BADMINTON_FULLSTACK_ENGINE_LOADED__ = true;

    const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
    const VN_PHONE_REGEX = /^(0|\+84)(3|5|7|8|9)[0-9]{8}$/;
    const DEFAULT_TIMEOUT_MS = 15000;

    // Lấy đường dẫn gốc (contextPath) của ứng dụng web
    function getContextPath() {
        const meta = document.querySelector('meta[name="context-path"]');
        if (meta && meta.content) {
            return meta.content.replace(/\/$/, '');
        }
        const pathParts = global.location.pathname.split('/').filter(Boolean);
        if (pathParts.length > 0 && pathParts[0].includes('badminton')) {
            return '/' + pathParts[0];
        }
        return '';
    }

    // Trích xuất mã bảo mật CSRF token từ DOM hoặc meta tag
    function getCsrfToken(formElement) {
        if (formElement) {
            const input = formElement.querySelector('input[name="csrfToken"], input[name="_csrf"]');
            if (input && input.value) {
                return input.value;
            }
        }
        const globalInput = document.querySelector('input[name="csrfToken"], input[name="_csrf"]');
        if (globalInput && globalInput.value) {
            return globalInput.value;
        }
        const meta = document.querySelector('meta[name="csrf-token"]');
        return meta && meta.content ? meta.content : '';
    }

    // Mã hóa ký tự HTML đặc biệt để phòng chống XSS
    function escapeHtml(text) {
        return String(text || '')
            .replace(/&/g, '&amp;')
            .replace(/</g, '&lt;')
            .replace(/>/g, '&gt;')
            .replace(/"/g, '&quot;')
            .replace(/'/g, '&#39;');
    }

    /* ── 1. Unified Toast Feedback (Reuses BadmintonToastNotification if loaded) ── */
    const BadmintonUI = {
        // Thực thi xử lý cho hàm toast
        toast(message, type = 'success') {
            if (!message) {
                return;
            }
            if (global.BadmintonToastNotification && typeof global.BadmintonToastNotification.show === 'function') {
                global.BadmintonToastNotification.show(message, type);
                return;
            }
            let container = document.getElementById('badminton-fullstack-toast-container');
            if (!container) {
                container = document.createElement('div');
                container.id = 'badminton-fullstack-toast-container';
                container.setAttribute('aria-live', 'polite');
                container.style.cssText = [
                    'position:fixed',
                    'bottom:22px',
                    'right:22px',
                    'z-index:10950',
                    'display:flex',
                    'flex-direction:column',
                    'gap:10px',
                    'max-width:380px',
                    'pointer-events:none'
                ].join(';');
                document.body.appendChild(container);
            }

            const palette = {
                success: { bg: 'rgba(5, 150, 105, 0.96)', border: '#34d399', icon: 'bi-check-circle-fill' },
                error:   { bg: 'rgba(220, 38, 38, 0.96)', border: '#fca5a5', icon: 'bi-exclamation-octagon-fill' },
                warning: { bg: 'rgba(217, 119, 6, 0.96)', border: '#fcd34d', icon: 'bi-exclamation-triangle-fill' },
                info:    { bg: 'rgba(2, 132, 199, 0.96)', border: '#7dd3fc', icon: 'bi-info-circle-fill' }
            };
            const theme = palette[type] || palette.info;

            const item = document.createElement('div');
            item.role = 'status';
            item.style.cssText = [
                'pointer-events:auto',
                'display:flex',
                'align-items:center',
                'gap:10px',
                'padding:12px 16px',
                'border-radius:14px',
                `background:${theme.bg}`,
                `border:1px solid ${theme.border}`,
                'color:#ffffff',
                'font-size:0.88rem',
                'font-weight:600',
                'box-shadow:0 14px 30px -8px rgba(15,23,42,0.35)',
                'backdrop-filter:blur(12px)',
                'opacity:0',
                'transform:translateY(12px)',
                'transition:opacity 0.24s ease, transform 0.24s ease'
            ].join(';');
            const iconEl = document.createElement('i');
            iconEl.className = `bi ${theme.icon}`;
            iconEl.style.cssText = 'font-size:1.05rem;flex-shrink:0;';
            const textEl = document.createElement('span');
            textEl.style.lineHeight = '1.35';
            textEl.textContent = String(message);
            item.append(iconEl, textEl);
            container.appendChild(item);

            requestAnimationFrame(() => {
                item.style.opacity = '1';
                item.style.transform = 'translateY(0)';
            });

            const timerId = global.setTimeout(() => {
                item.style.opacity = '0';
                item.style.transform = 'translateY(10px)';
                global.setTimeout(() => item.remove(), 260);
            }, 3800);

            item.addEventListener('click', () => {
                global.clearTimeout(timerId);
                item.remove();
            }, { once: true });
        },

        // Cập nhật và đồng bộ CartBadges
        updateCartBadges(totalCount) {
            if (typeof totalCount !== 'number' || Number.isNaN(totalCount)) {
                return;
            }
            const badges = document.querySelectorAll('.cart-count-badge, #cartBadge, [data-cart-count]');
            badges.forEach((el) => {
                el.textContent = String(Math.max(0, totalCount));
            });
        }
    };

    /* ── 2. CSRF-Aware Async Fetch API Client ── */
    const BadmintonAPI = {
        async request(url, options = {}) {
            const controller = new AbortController();
            const timeoutMs = typeof options.timeoutMs === 'number' ? options.timeoutMs : DEFAULT_TIMEOUT_MS;
            const timeoutId = global.setTimeout(() => controller.abort(), timeoutMs);

            const headers = new Headers(options.headers || {});
            headers.set('X-Requested-With', 'XMLHttpRequest');
            if (!headers.has('Accept')) {
                headers.set('Accept', 'application/json');
            }

            const csrf = options.csrfToken || getCsrfToken(options.formElement);
            if (csrf && !headers.has('X-CSRF-Token')) {
                headers.set('X-CSRF-Token', csrf);
            }

            try {
                const response = await fetch(url, {
                    method: options.method || 'GET',
                    headers,
                    body: options.body || undefined,
                    credentials: 'same-origin',
                    signal: controller.signal
                });

                const contentType = response.headers.get('content-type') || '';
                let payload = null;
                if (contentType.includes('application/json')) {
                    payload = await response.json();
                } else {
                    const rawText = await response.text();
                    payload = {
                        success: response.ok,
                        message: response.ok ? 'Thao tác thành công!' : 'Máy chủ trả về phản hồi không hợp lệ.',
                        rawText
                    };
                }

                if (!response.ok || (payload && payload.success === false)) {
                    const errMsg = (payload && payload.error && payload.error.message)
                        || (payload && payload.message)
                        || `Lỗi máy chủ (HTTP ${response.status})`;
                    const errCode = (payload && payload.error && payload.error.code) || `HTTP_${response.status}`;
                    if (typeof global.AppError === 'function') {
                        throw new global.AppError(errMsg, response.status, errCode, payload ? [payload] : []);
                    }
                    const error = new Error(errMsg);
                    error.status = response.status;
                    error.code = errCode;
                    error.payload = payload;
                    throw error;
                }

                return payload;
            } catch (err) {
                if (err && err.name === 'AbortError') {
                    const timeoutErr = new Error('Kết nối quá thời gian chờ. Vui lòng thử lại.');
                    timeoutErr.code = 'TIMEOUT';
                    throw timeoutErr;
                }
                throw err;
            } finally {
                global.clearTimeout(timeoutId);
            }
        },

        // Thực thi xử lý cho hàm postParams
        async postParams(url, paramsObj, formElement = null) {
            const params = new URLSearchParams();
            const csrf = getCsrfToken(formElement);
            if (csrf && !Object.prototype.hasOwnProperty.call(paramsObj || {}, 'csrfToken')) {
                params.append('csrfToken', csrf);
            }
            if (paramsObj && typeof paramsObj === 'object') {
                Object.entries(paramsObj).forEach(([key, val]) => {
                    if (val !== undefined && val !== null) {
                        params.append(key, String(val));
                    }
                });
            }
            return this.request(url, {
                method: 'POST',
                headers: { 'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8' },
                body: params.toString(),
                formElement
            });
        },

        // Thực thi xử lý cho hàm postForm
        async postForm(formElement) {
            const action = formElement.getAttribute('action') || global.location.href;
            const enctype = (formElement.getAttribute('enctype') || '').toLowerCase();
            const isMultipart = enctype.includes('multipart/form-data');

            if (isMultipart) {
                const formData = new FormData(formElement);
                const csrf = getCsrfToken(formElement);
                if (csrf && !formData.has('csrfToken')) {
                    formData.append('csrfToken', csrf);
                }
                return this.request(action, {
                    method: (formElement.getAttribute('method') || 'POST').toUpperCase(),
                    body: formData,
                    formElement
                });
            }

            const params = new URLSearchParams(new FormData(formElement));
            const csrf = getCsrfToken(formElement);
            if (csrf && !params.has('csrfToken')) {
                params.append('csrfToken', csrf);
            }
            return this.request(action, {
                method: (formElement.getAttribute('method') || 'POST').toUpperCase(),
                headers: { 'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8' },
                body: params.toString(),
                formElement
            });
        }
    };

    /* ── 3. Strict Client-Side Form Validation ── */
    const BadmintonValidator = {
        // Cập nhật và đồng bộ FieldError
        setFieldError(field, message) {
            field.classList.add('is-invalid');
            field.setAttribute('aria-invalid', 'true');
            const parent = field.closest('.mb-3, .col-md-6, .col-12, .form-group, .input-group') || field.parentElement;
            if (!parent) {
                return;
            }
            let feedback = parent.querySelector('.badminton-live-feedback');
            if (!feedback) {
                feedback = document.createElement('div');
                feedback.className = 'invalid-feedback badminton-live-feedback d-block';
                feedback.style.fontSize = '0.78rem';
                parent.appendChild(feedback);
            }
            feedback.textContent = message;
        },

        // Xóa hoặc làm mới FieldError
        clearFieldError(field) {
            field.classList.remove('is-invalid');
            field.removeAttribute('aria-invalid');
            const parent = field.closest('.mb-3, .col-md-6, .col-12, .form-group, .input-group') || field.parentElement;
            if (!parent) {
                return;
            }
            const feedback = parent.querySelector('.badminton-live-feedback');
            if (feedback) {
                feedback.remove();
            }
        },

        // Kiểm tra tính hợp lệ của Field
        validateField(field, form) {
            if (!field || field.disabled || field.type === 'hidden' || field.type === 'submit' || field.type === 'button') {
                return true;
            }
            const name = (field.name || '').toLowerCase();
            const val = (field.value || '').trim();
            this.clearFieldError(field);

            if (field.hasAttribute('required') && !val) {
                this.setFieldError(field, 'Trường này không được để trống.');
                return false;
            }
            if (!val) {
                return true;
            }

            if (field.type === 'email' || name === 'email') {
                if (!EMAIL_REGEX.test(val)) {
                    this.setFieldError(field, 'Định dạng email không hợp lệ (VD: ten@domain.com).');
                    return false;
                }
            }

            if (name.includes('phone') || name.includes('sdt') || name.includes('sodienthoai')) {
                const compactPhone = val.replace(/[\s.-]/g, '');
                if (!VN_PHONE_REGEX.test(compactPhone)) {
                    this.setFieldError(field, 'Số điện thoại Việt Nam phải gồm 10 số hợp lệ (VD: 0914340309).');
                    return false;
                }
            }

            if ((name === 'dob' || name === 'ngaysinh') && form.action && form.action.toLowerCase().includes('register')) {
                const dob = new Date(val);
                if (Number.isNaN(dob.getTime())) {
                    this.setFieldError(field, 'Ngày sinh không hợp lệ.');
                    return false;
                }
                const today = new Date();
                let age = today.getFullYear() - dob.getFullYear();
                const m = today.getMonth() - dob.getMonth();
                if (m < 0 || (m === 0 && today.getDate() < dob.getDate())) {
                    age--;
                }
                if (age < 18) {
                    this.setFieldError(field, 'Khách hàng phải từ đủ 18 tuổi trở lên mới được đăng ký.');
                    return false;
                }
            }

            if (name === 'confirmpassword' || name === 'repassword') {
                const pwdField = form.querySelector('input[name="password"], input[name="newPassword"], input[name="matKhau"]');
                if (pwdField && pwdField.value !== field.value) {
                    this.setFieldError(field, 'Mật khẩu xác nhận không trùng khớp.');
                    return false;
                }
            }

            if (field.type === 'number' || name === 'gia' || name === 'price' || name === 'giatrigiam') {
                const num = Number(val);
                if (Number.isNaN(num)) {
                    this.setFieldError(field, 'Vui lòng nhập giá trị số hợp lệ.');
                    return false;
                }
                if ((name === 'gia' || name === 'price') && num <= 0) {
                    this.setFieldError(field, 'Giá sản phẩm phải lớn hơn 0.');
                    return false;
                }
                if ((name === 'soluongton' || name === 'stock' || name === 'soluongdung') && num < 0) {
                    this.setFieldError(field, 'Số lượng tồn kho / lượt dùng không được âm.');
                    return false;
                }
            }

            return true;
        },

        // Kiểm tra tính hợp lệ của Form
        validateForm(form) {
            const fields = form.querySelectorAll('input, select, textarea');
            let firstInvalid = null;
            let allValid = true;
            fields.forEach((field) => {
                if (!this.validateField(field, form)) {
                    allValid = false;
                    if (!firstInvalid) {
                        firstInvalid = field;
                    }
                }
            });
            if (firstInvalid && typeof firstInvalid.focus === 'function') {
                firstInvalid.focus();
            }
            return allValid;
        }
    };

    /* ── 4. Event Delegation for AJAX Forms, Actions & Live Filters ── */
    function setButtonLoading(btn, isLoading) {
        if (!btn) {
            return;
        }
        if (isLoading) {
            if (!btn.dataset.originalHtml) {
                btn.dataset.originalHtml = btn.innerHTML;
            }
            btn.disabled = true;
            btn.innerHTML = '<span class="spinner-border spinner-border-sm me-1" role="status" aria-hidden="true"></span>Đang xử lý...';
        } else {
            btn.disabled = false;
            if (btn.dataset.originalHtml) {
                btn.innerHTML = btn.dataset.originalHtml;
                delete btn.dataset.originalHtml;
            }
        }
    }

    // Thực thi xử lý cho hàm applyDomUpdatesFromResponse
    function applyDomUpdatesFromResponse(triggerEl, payload) {
        if (!triggerEl || !payload) {
            return;
        }
        const data = payload.data || {};
        if (typeof data.cartCount === 'number') {
            BadmintonUI.updateCartBadges(data.cartCount);
        }
        const removeSelector = triggerEl.dataset.removeClosest;
        if (removeSelector) {
            const row = triggerEl.closest(removeSelector);
            if (row) {
                row.style.transition = 'opacity 0.25s ease, transform 0.25s ease';
                row.style.opacity = '0';
                row.style.transform = 'translateX(12px)';
                global.setTimeout(() => row.remove(), 260);
            }
        }
        const updateTarget = triggerEl.dataset.updateSelector;
        if (updateTarget && data.displayValue !== undefined) {
            const targetEl = document.querySelector(updateTarget);
            if (targetEl) {
                targetEl.textContent = String(data.displayValue);
            }
        }
        if (triggerEl.tagName === 'FORM' && triggerEl.dataset.resetForm === 'true') {
            triggerEl.reset();
        }
        triggerEl.dispatchEvent(new CustomEvent('badminton:ajax-success', { bubbles: true, detail: payload }));
    }

    // Gắn sự kiện xử lý cho GlobalDelegation
    function bindGlobalDelegation() {
        // Clear validation highlight as user types
        document.addEventListener('input', (event) => {
            const target = event.target;
            if (target && target.classList && target.classList.contains('is-invalid')) {
                BadmintonValidator.clearFieldError(target);
            }
        });

        // Unified Form Validation & Async AJAX Form Submission
        document.addEventListener('submit', async (event) => {
            const form = event.target;
            if (!form || form.tagName !== 'FORM') {
                return;
            }
            const shouldValidate = form.dataset.validate === 'true';
            const isAjax = form.dataset.ajax === 'true';

            if (shouldValidate && !BadmintonValidator.validateForm(form)) {
                event.preventDefault();
                BadmintonUI.toast('Vui lòng kiểm tra lại các trường thông tin đang báo đỏ.', 'warning');
                return;
            }

            if (!isAjax) {
                return;
            }

            event.preventDefault();
            if (form.dataset.submitting === 'true') {
                return;
            }

            const confirmMsg = form.dataset.confirm;
            if (confirmMsg && !global.confirm(confirmMsg)) {
                return;
            }

            const submitBtn = form.querySelector('button[type="submit"], input[type="submit"]');
            form.dataset.submitting = 'true';
            setButtonLoading(submitBtn, true);

            try {
                const result = await BadmintonAPI.postForm(form);
                BadmintonUI.toast(result.message || 'Cập nhật dữ liệu thành công!', 'success');
                applyDomUpdatesFromResponse(form, result);
            } catch (err) {
                BadmintonUI.toast(err.message || 'Không thể xử lý yêu cầu. Vui lòng thử lại.', 'error');
            } finally {
                delete form.dataset.submitting;
                setButtonLoading(submitBtn, false);
            }
        });

        // Declarative Async Action Buttons (data-ajax-action="/endpoint")
        document.addEventListener('click', async (event) => {
            const trigger = event.target.closest('[data-ajax-action]');
            if (!trigger) {
                return;
            }
            event.preventDefault();
            if (trigger.dataset.busy === 'true') {
                return;
            }

            const confirmMsg = trigger.dataset.confirm;
            if (confirmMsg && !global.confirm(confirmMsg)) {
                return;
            }

            const endpoint = trigger.dataset.ajaxAction;
            const params = {};
            Object.entries(trigger.dataset).forEach(([key, value]) => {
                if (key.startsWith('param') && key.length > 5) {
                    const paramName = key.charAt(5).toLowerCase() + key.slice(6);
                    params[paramName] = value;
                }
            });

            trigger.dataset.busy = 'true';
            setButtonLoading(trigger, true);

            try {
                const result = await BadmintonAPI.postParams(endpoint, params);
                BadmintonUI.toast(result.message || 'Thực hiện thành công!', 'success');
                applyDomUpdatesFromResponse(trigger, result);
            } catch (err) {
                BadmintonUI.toast(err.message || 'Thao tác thất bại. Vui lòng thử lại.', 'error');
            } finally {
                delete trigger.dataset.busy;
                setButtonLoading(trigger, false);
            }
        });

        // Debounced Live Table/List Filter (data-live-filter="#targetTable")
        const filterTimers = new WeakMap();
        document.addEventListener('input', (event) => {
            const input = event.target.closest('[data-live-filter]');
            if (!input) {
                return;
            }
            const selector = input.dataset.liveFilter;
            const prevTimer = filterTimers.get(input);
            if (prevTimer) {
                global.clearTimeout(prevTimer);
            }
            const timerId = global.setTimeout(() => {
                const container = document.querySelector(selector);
                if (!container) {
                    return;
                }
                const query = input.value.trim().toLowerCase();
                const rows = container.querySelectorAll('tbody tr, [data-filter-item]');
                let visibleCount = 0;
                rows.forEach((row) => {
                    if (row.dataset.emptyRow === 'true') {
                        return;
                    }
                    const text = (row.textContent || '').toLowerCase();
                    const matched = !query || text.includes(query);
                    row.style.display = matched ? '' : 'none';
                    if (matched) {
                        visibleCount++;
                    }
                });
                if (input.dataset.liveCounter) {
                    const counterEl = document.querySelector(input.dataset.liveCounter);
                    if (counterEl) {
                        counterEl.textContent = String(visibleCount);
                    }
                }
            }, 180);
            filterTimers.set(input, timerId);
        });
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', bindGlobalDelegation, { once: true });
    } else {
        bindGlobalDelegation();
    }

    global.BadmintonEngine = Object.freeze({
        version: '1.0.0',
        getContextPath,
        getCsrfToken,
        api: BadmintonAPI,
        validator: BadmintonValidator,
        ui: BadmintonUI
    });
})(window);
