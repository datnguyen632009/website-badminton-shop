(function (root, factory) {
    const api = factory(root);
    if (typeof module !== 'undefined' && module.exports) {
        module.exports = api;
        return;
    }
    if (root.__SMASH_REGISTER_VALIDATOR_LOADED__) return;
    root.__SMASH_REGISTER_VALIDATOR_LOADED__ = true;
    root.SmashRegisterValidator = api;
    root.calculateCustomerAge = api.calculateCustomerAge;
    root.validateRegisterAge = api.validateRegisterAge;
    if (typeof document !== 'undefined') {
        if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', api.init);
        else api.init();
    }
})(typeof globalThis !== 'undefined' ? globalThis : (typeof window !== 'undefined' ? window : this), function (root) {
    'use strict';

    const STATE = { isMstManuallyOverridden: false };

    // Mã hóa ký tự HTML đặc biệt an toàn trước khi đưa vào DOM
    function esc(v) {
        return String(v ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    }

    // Tính toán giá trị AgeExact
    function computeAgeExact(dobStr) {
        if (root.FormValidator && typeof root.FormValidator.checkAge18Plus === 'function') {
            return root.FormValidator.checkAge18Plus(dobStr);
        }
        const m = typeof dobStr === 'string' && dobStr.trim().match(/^(\d{4})-(\d{2})-(\d{2})$/);
        if (!m) return { isValid: false, age: NaN, message: 'Ngày sinh không đúng định dạng.' };
        const y = Number(m[1]), mo = Number(m[2]) - 1, d = Number(m[3]);
        const bd = new Date(y, mo, d);
        if (bd.getFullYear() !== y || bd.getMonth() !== mo || bd.getDate() !== d) {
            return { isValid: false, age: NaN, message: 'Ngày sinh không hợp lệ.' };
        }
        const now = new Date();
        let age = now.getFullYear() - y;
        const mDiff = now.getMonth() - mo;
        if (mDiff < 0 || (mDiff === 0 && now.getDate() < d)) age--;
        return { isValid: age >= 18, age, message: age >= 18 ? 'Đủ 18 tuổi' : 'Chưa đủ 18 tuổi' };
    }

    // Hiển thị hoặc kích hoạt UserAlert
    function showUserAlert(message) {
        if (root.BadmintonEngine && root.BadmintonEngine.ui && root.BadmintonEngine.ui.toast) {
            root.BadmintonEngine.ui.toast(message, 'warning');
        } else if (root.BadmintonToast && root.BadmintonToast.warning) {
            root.BadmintonToast.warning(message, 'ĐĂNG KÝ');
        }
    }

    // Tính toán giá trị CustomerAge
    function calculateCustomerAge() {
        const dobInput = document.getElementById('dobInput');
        const badge = document.getElementById('ageBadgeContainer');
        const ageNum = document.getElementById('calculatedAgeNumber');
        const text = document.getElementById('calculatedAgeText');
        const ageIcon = document.getElementById('ageIconFront');
        const tuoiHidden = document.getElementById('tuoiHidden');

        if (!dobInput || !dobInput.value) {
            if (badge) { badge.style.background = '#f8fafc'; badge.style.borderColor = '#cbd5e1'; }
            if (ageNum) { ageNum.innerText = '-- tuổi'; ageNum.style.color = '#64748b'; }
            if (ageIcon) { ageIcon.className = 'bi bi-person-badge-fill me-2 fs-5'; ageIcon.style.color = '#64748b'; }
            if (text) { text.className = 'badge bg-secondary-subtle text-secondary border px-2 py-1 fw-semibold'; text.innerHTML = '<i class="bi bi-calculator me-1"></i>Chờ tính'; }
            if (tuoiHidden) tuoiHidden.value = '';
            return null;
        }
        const res = computeAgeExact(dobInput.value);
        const birthYear = Number(String(dobInput.value).slice(0, 4));
        if (isNaN(res.age) || birthYear <= 1900) {
            if (badge) { badge.style.background = '#fef2f2'; badge.style.borderColor = '#fca5a5'; }
            if (ageNum) { ageNum.innerText = 'Lỗi ngày sinh'; ageNum.style.color = '#dc2626'; }
            if (ageIcon) { ageIcon.className = 'bi bi-x-circle-fill me-2 fs-5 text-danger'; ageIcon.style.color = '#dc2626'; }
            if (text) { text.className = 'badge bg-danger-subtle text-danger border border-danger-subtle px-2 py-1 fw-bold'; text.innerHTML = '<i class="bi bi-x-circle-fill me-1"></i>Không hợp lệ'; }
            if (tuoiHidden) tuoiHidden.value = '';
            return null;
        }
        if (tuoiHidden) tuoiHidden.value = res.age;
        if (res.isValid) {
            if (badge) { badge.style.background = '#ecfdf5'; badge.style.borderColor = '#6ee7b7'; }
            if (ageNum) { ageNum.innerText = res.age + ' tuổi'; ageNum.style.color = '#059669'; }
            if (ageIcon) { ageIcon.className = 'bi bi-patch-check-fill me-2 fs-5 text-success'; ageIcon.style.color = '#059669'; }
            if (text) { text.className = 'badge bg-success text-white border border-success px-2 py-1 fw-bold'; text.innerHTML = '<i class="bi bi-check-circle-fill me-1"></i>Đủ 18+ hợp lệ'; }
        } else {
            if (badge) { badge.style.background = '#fef2f2'; badge.style.borderColor = '#fca5a5'; }
            if (ageNum) { ageNum.innerText = Math.max(0, res.age) + ' tuổi'; ageNum.style.color = '#dc2626'; }
            if (ageIcon) { ageIcon.className = 'bi bi-exclamation-triangle-fill me-2 fs-5 text-danger'; ageIcon.style.color = '#dc2626'; }
            if (text) { text.className = 'badge bg-danger text-white border border-danger px-2 py-1 fw-bold'; text.innerHTML = '<i class="bi bi-exclamation-triangle-fill me-1"></i>Chưa đủ 18 tuổi'; }
        }
        return res.age;
    }

    // Kiểm tra tính hợp lệ của RegisterAge
    function validateRegisterAge(e) {
        const dobInput = document.getElementById('dobInput');
        const age = calculateCustomerAge();
        if (age === null || !dobInput || !dobInput.value) {
            if (e) e.preventDefault();
            if (dobInput) { dobInput.classList.add('shake'); setTimeout(() => dobInput.classList.remove('shake'), 400); dobInput.focus(); }
            showUserAlert('Vui lòng nhập ngày, tháng, năm sinh của bạn!');
            return false;
        }
        if (age < 18) {
            if (e) e.preventDefault();
            dobInput.classList.add('shake');
            setTimeout(() => dobInput.classList.remove('shake'), 400);
            dobInput.focus();
            showUserAlert('Bạn chưa đủ tuổi! Bạn phải từ đủ 18 tuổi trở lên mới được phép đăng ký tài khoản (Hiện tại: ' + age + ' tuổi).');
            return false;
        }
        return true;
    }

    // Cập nhật và đồng bộ CccdToMst
    function syncCccdToMst() {
        const cccdInput = document.getElementById('cccdInput') || document.querySelector('input[name="cccd"]');
        const mstInput = document.getElementById('mstInput') || document.querySelector('input[name="MST"]') || document.querySelector('input[name="maSoThue"]');
        const badge = document.getElementById('mstLinkedBadge');
        const note = document.getElementById('mstNoteText');
        const syncBtn = document.getElementById('btnSyncMstWithCccd');
        if (!cccdInput || !mstInput) return;
        const cccdVal = cccdInput.value.trim();
        const safeCccd = esc(cccdVal);

        if (!STATE.isMstManuallyOverridden || mstInput.value.trim() === '' || mstInput.value.trim() === cccdVal) {
            mstInput.value = cccdVal;
            if (cccdVal.length > 0) {
                if (badge) { badge.style.display = 'inline-flex'; badge.innerHTML = '<i class="bi bi-link-45deg me-1"></i>Đồng bộ tự động theo CCCD (' + safeCccd + ')'; }
                if (syncBtn) syncBtn.style.display = 'none';
                if (note) note.innerHTML = '<i class="bi bi-check-circle-fill text-success me-1"></i><span class="text-success fw-medium">Mã số thuế cá nhân đã tự động gắn liên kết theo số CCCD (' + safeCccd + ') theo Luật Quản lý thuế &amp; Đề án 06.</span>';
            } else {
                if (badge) badge.style.display = 'none';
                if (syncBtn) syncBtn.style.display = 'none';
                if (note) note.innerHTML = '<i class="bi bi-info-circle me-1"></i>Khi nhập số CCCD, Mã số thuế cá nhân sẽ tự động gắn liên kết theo số CCCD (theo Luật Quản lý thuế số 38/2019/QH14 &amp; Đề án 06).';
            }
        } else if (cccdVal.length > 0 && mstInput.value.trim() !== cccdVal) {
            if (badge) badge.style.display = 'none';
            if (syncBtn) syncBtn.style.display = 'inline-flex';
            if (note) note.innerHTML = '<i class="bi bi-pencil-square text-info me-1"></i>Đang sử dụng Mã số thuế riêng/doanh nghiệp (' + esc(mstInput.value.trim()) + '). Bấm <strong class="text-info">"Đồng bộ theo CCCD"</strong> nếu muốn liên kết lại.';
        }
    }

    // Xử lý sự kiện CccdInput
    function onCccdInput(el) {
        if (!el) return;
        el.value = el.value.replace(/[^0-9]/g, '');
        syncCccdToMst();
    }

    // Cập nhật và đồng bộ RuleBadge
    function updateRuleBadge(el, ok) {
        if (!el) return;
        const icon = el.querySelector('i');
        el.classList.toggle('passed', Boolean(ok));
        if (icon) icon.className = ok ? 'bi bi-check-circle-fill' : 'bi bi-circle';
    }

    // Khởi tạo thành phần và sự kiện cho PasswordUI
    function initPasswordUI() {
        [['togglePw', 'password'], ['toggleConfirmPw', 'confirmPassword']].forEach(([tid, iid]) => {
            const t = document.getElementById(tid), i = document.getElementById(iid);
            if (t && i && !t.__pwToggleBound) {
                t.__pwToggleBound = true;
                t.addEventListener('click', function () {
                    i.setAttribute('type', i.getAttribute('type') === 'password' ? 'text' : 'password');
                    this.classList.toggle('bi-eye-slash-fill');
                    this.classList.toggle('bi-eye-fill');
                });
            }
        });

        const pwIn = document.getElementById('password');
        const cpwIn = document.getElementById('confirmPassword');
        const fb = document.getElementById('confirmPasswordFeedback');
        if (!pwIn || !cpwIn) return;

        const isDark = document.documentElement.getAttribute('data-theme') === 'dark' || document.documentElement.getAttribute('data-version') === 'v2';
        const defaultSegBg = isDark ? 'rgba(255, 255, 255, 0.08)' : '#e2e8f0';
        const segs = ['seg1', 'seg2', 'seg3', 'seg4'].map((id) => document.getElementById(id));
        // Kiểm tra tính hợp lệ của Match
        const checkMatch = () => {
            if (!fb) return;
            if (!cpwIn.value.length) { fb.style.display = 'none'; cpwIn.classList.remove('is-match', 'is-mismatch'); return; }
            fb.style.display = 'flex';
            const ok = pwIn.value === cpwIn.value;
            cpwIn.classList.toggle('is-match', ok);
            cpwIn.classList.toggle('is-mismatch', !ok);
            fb.className = 'password-match-feedback ' + (ok ? 'match' : 'mismatch');
            const ic = fb.querySelector('i'), sp = fb.querySelector('span');
            if (ic) ic.className = ok ? 'bi bi-shield-check' : 'bi bi-shield-x';
            if (sp) sp.textContent = ok ? 'Mật khẩu xác nhận hoàn toàn trùng khớp.' : 'Mật khẩu xác nhận không trùng khớp.';
        };

        pwIn.addEventListener('input', function () {
            const val = this.value;
            const rules = [val.length >= 8, /[A-Z]/.test(val), /[a-z]/.test(val), /[0-9]/.test(val), /[^A-Za-z0-9]/.test(val)];
            ['ruleLength', 'ruleUpper', 'ruleLower', 'ruleNumber', 'ruleSpecial'].forEach((id, idx) => updateRuleBadge(document.getElementById(id), rules[idx]));
            const score = rules.filter(Boolean).length;
            segs.forEach((s) => { if (s) { s.style.background = defaultSegBg; s.style.boxShadow = 'none'; } });
            let cfg = { c: '#ef4444', t: 'Độ bảo mật: Chưa đánh giá', p: '0%', b: 'bg-secondary', bt: 'Chưa nhập', n: 0 };
            if (val.length > 0 && score <= 2) cfg = { c: '#ef4444', t: 'Mật khẩu yếu (Dễ đoán / chưa an toàn)', p: val.length >= 8 ? '35%' : '20%', b: 'bg-danger text-white', bt: 'Yếu', n: 1, g: 'linear-gradient(90deg,#ef4444,#f87171)', sh: '0 0 8px rgba(239,68,68,0.45)' };
            else if (score === 3) cfg = { c: '#f59e0b', t: 'Mật khẩu trung bình (Cần thêm ký tự đặc biệt)', p: '50%', b: 'bg-warning text-dark', bt: 'Trung bình', n: 2, g: 'linear-gradient(90deg,#f59e0b,#fbbf24)', sh: '0 0 8px rgba(245,158,11,0.35)' };
            else if (score === 4) cfg = { c: '#0ea5e9', t: 'Mật khẩu tốt & Độ bảo mật cao', p: '75%', b: 'bg-info text-white', bt: 'Khá tốt', n: 3, g: 'linear-gradient(90deg,#0ea5e9,#38bdf8)', sh: '0 0 8px rgba(14,165,233,0.35)' };
            else if (score >= 5) cfg = { c: '#10b981', t: 'Mật khẩu rất mạnh (Bảo vệ tuyệt đối)', p: '100%', b: 'bg-success text-white', bt: 'Rất mạnh', n: 4, g: 'linear-gradient(90deg,#10b981,#34d399)', sh: '0 0 10px rgba(16,185,129,0.5)' };
            for (let i = 0; i < cfg.n; i++) if (segs[i]) { segs[i].style.background = cfg.g; segs[i].style.boxShadow = cfg.sh; }
            const st = document.getElementById('strengthText'), sp = document.getElementById('strengthPercent'), sb = document.getElementById('strengthBadge');
            if (st) { st.innerHTML = '<i class="bi bi-shield-check me-1"></i>' + cfg.t; st.style.color = cfg.c; }
            if (sp) { sp.textContent = cfg.p; sp.style.color = cfg.c; }
            if (sb) { sb.className = 'badge rounded-pill ' + cfg.b; sb.textContent = cfg.bt; }
            if (cpwIn.value.length > 0) checkMatch();
        });
        cpwIn.addEventListener('input', checkMatch);

        const form = document.getElementById('registerForm') || document.querySelector('form[action*="/register"]');
        if (form) {
            form.addEventListener('submit', function (e) {
                if (!validateRegisterAge(e)) return;
                if (!cpwIn.value.trim() || pwIn.value !== cpwIn.value) {
                    e.preventDefault();
                    cpwIn.classList.add('shake', 'is-mismatch');
                    if (fb) {
                        fb.style.display = 'flex';
                        fb.className = 'password-match-feedback mismatch';
                        const ic = fb.querySelector('i'), sp = fb.querySelector('span');
                        if (ic) ic.className = 'bi bi-x-circle-fill';
                        if (sp) sp.textContent = !cpwIn.value.trim() ? 'Vui lòng xác nhận mật khẩu.' : 'Mật khẩu xác nhận không khớp.';
                    }
                    setTimeout(() => cpwIn.classList.remove('shake'), 400);
                    cpwIn.focus();
                }
            });
        }
    }

    // Khởi chạy module, nạp dữ liệu và gắn các sự kiện DOM
    function init() {
        const stateEl = document.getElementById('registerServerState');
        if (root.VietnamAddress) {
            root.VietnamAddress.init({
                provinceSelect: 'provinceSelect', districtSelect: 'districtSelect',
                wardSelect: 'wardSelect', detailInput: 'streetInput',
                previewElement: 'addressPreviewText', fullAddressInput: 'fullAddress'
            });
            const p = stateEl && stateEl.dataset.province, d = stateEl && stateEl.dataset.district, w = stateEl && stateEl.dataset.ward;
            if (p) {
                const pEl = document.getElementById('provinceSelect');
                if (pEl) { pEl.value = p; pEl.dispatchEvent(new Event('change')); }
                if (d) {
                    const dEl = document.getElementById('districtSelect');
                    if (dEl) { dEl.value = d; dEl.dispatchEvent(new Event('change')); }
                    if (w) { const wEl = document.getElementById('wardSelect'); if (wEl) { wEl.value = w; wEl.dispatchEvent(new Event('change')); } }
                }
            }
        }
        initPasswordUI();
        calculateCustomerAge();

        const cccdInput = document.getElementById('cccdInput') || document.querySelector('input[name="cccd"]');
        const mstInput = document.getElementById('mstInput') || document.querySelector('input[name="MST"]') || document.querySelector('input[name="maSoThue"]');
        const syncBtn = document.getElementById('btnSyncMstWithCccd');
        if (cccdInput) {
            cccdInput.addEventListener('change', syncCccdToMst);
            cccdInput.addEventListener('paste', () => setTimeout(syncCccdToMst, 50));
            if (cccdInput.value.trim().length > 0) {
                STATE.isMstManuallyOverridden = !(!mstInput || !mstInput.value || mstInput.value.trim() === '' || mstInput.value.trim() === cccdInput.value.trim());
                syncCccdToMst();
            }
        }
        if (mstInput) {
            mstInput.addEventListener('input', function () {
                const cccdVal = cccdInput ? cccdInput.value.trim() : '';
                if (this.value.trim() !== cccdVal && this.value.trim().length > 0) {
                    STATE.isMstManuallyOverridden = true;
                    syncCccdToMst();
                } else if (this.value.trim() === cccdVal && cccdVal.length > 0) {
                    STATE.isMstManuallyOverridden = false;
                    syncCccdToMst();
                }
            });
        }
        if (syncBtn) {
            syncBtn.addEventListener('click', function (e) {
                e.preventDefault();
                STATE.isMstManuallyOverridden = false;
                if (cccdInput && mstInput) mstInput.value = cccdInput.value.trim();
                syncCccdToMst();
            });
        }
    }

    return { init, computeAgeExact, calculateCustomerAge, validateRegisterAge, syncCccdToMst, onCccdInput };
});
