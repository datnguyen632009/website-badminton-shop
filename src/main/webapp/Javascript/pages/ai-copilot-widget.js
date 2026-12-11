(function (root, factory) {
    const api = factory(root);
    if (typeof module !== 'undefined' && module.exports) {
        module.exports = api;
        return;
    }
    if (root.__SMASH_AI_COPILOT_LOADED__) return;
    root.__SMASH_AI_COPILOT_LOADED__ = true;

    root.toggleSmashAICopilot = api.toggleSmashAICopilot;
    root.closeSmashAICopilot = api.closeSmashAICopilot;
    root.handleCardClick = api.handleCardClick;

    if (typeof document !== 'undefined') {
        // Thực thi xử lý cho hàm boot
        const boot = () => api.init();
        if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
        else boot();
    }
})(typeof globalThis !== 'undefined' ? globalThis : (typeof window !== 'undefined' ? window : this), function (root) {
    'use strict';

    // Xác định đường dẫn gốc (contextPath) của ứng dụng web
    function resolveContextPath() {
        const widget = typeof document !== 'undefined' ? document.getElementById('aiCopilotWidget') : null;
        if (widget && typeof widget.dataset.contextPath === 'string') return widget.dataset.contextPath.replace(/\/$/, '');
        if (root.BadmintonEngine && root.BadmintonEngine.getContextPath) return root.BadmintonEngine.getContextPath();
        const meta = typeof document !== 'undefined' ? document.querySelector('meta[name="context-path"]') : null;
        return meta && meta.content ? meta.content.replace(/\/$/, '') : '';
    }

    // Đóng hoặc mở cửa sổ trợ lý AI Copilot
    function toggleSmashAICopilot(e) {
        if (e && e.preventDefault) { e.preventDefault(); e.stopPropagation(); }
        const drawer = document.getElementById('aiCopilotDrawer');
        const trigger = document.getElementById('aiCopilotTrigger');
        if (!drawer) return;
        const isOpening = !drawer.classList.contains('active');
        drawer.classList.toggle('active', isOpening);
        drawer.style.display = isOpening ? 'flex' : 'none';
        if (trigger) trigger.setAttribute('aria-expanded', isOpening ? 'true' : 'false');
        if (isOpening) {
            const input = document.getElementById('aiCopilotInput');
            if (input) setTimeout(() => input.focus(), 150);
        }
    }

    // Đóng cửa sổ trợ lý AI Copilot
    function closeSmashAICopilot(e) {
        if (e && e.preventDefault) { e.preventDefault(); e.stopPropagation(); }
        const drawer = document.getElementById('aiCopilotDrawer');
        const trigger = document.getElementById('aiCopilotTrigger');
        if (drawer) { drawer.classList.remove('active'); drawer.style.display = 'none'; }
        if (trigger) trigger.setAttribute('aria-expanded', 'false');
    }

    // Điều hướng hoặc cuộn tới mục tiêu khi người dùng bấm thẻ gợi ý
    function handleCardClick(url) {
        if (!url) return;
        closeSmashAICopilot();
        if (url.indexOf('#') === 0) {
            const el = document.querySelector(url);
            if (el) {
                el.scrollIntoView({ behavior: 'smooth', block: 'center' });
                el.classList.add('ai-highlight-glow');
                setTimeout(() => el.classList.remove('ai-highlight-glow'), 2500);
            }
        } else {
            root.location.href = url;
        }
    }

    // Mã hóa ký tự HTML đặc biệt để phòng chống XSS
    function escapeHtml(text) {
        return String(text ?? '').replace(/[&<>"']/g, (ch) => (
            { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch]
        ));
    }

    // Chuyển đổi nội dung văn bản sang HTML an toàn có định dạng
    function formatMarkdown(text) {
        if (!text) return '';
        let escaped = escapeHtml(text);
        escaped = escaped.replace(/`([^`]+)`/g, (_, codeText) => {
            if (/^\/(?!\/)[a-zA-Z0-9_/?=&;.%+-]*$/.test(codeText) && codeText.indexOf('..') === -1) {
                return '<button type="button" class="ai-inline-route" data-route="' + codeText + '" title="Mở nhanh đường dẫn">' + codeText + ' ↗</button>';
            }
            return '<code class="ai-inline-code">' + codeText + '</code>';
        });
        escaped = escaped.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
        escaped = escaped.replace(/(^|[^*])\*([^*]+)\*(?!\*)/g, '$1<em>$2</em>');
        escaped = escaped.replace(/\n/g, '<br>');
        return '<p class="mb-0">' + escaped + '</p>';
    }

    function init() {
        const trigger = document.getElementById('aiCopilotTrigger');
        const drawer = document.getElementById('aiCopilotDrawer');
        const closeBtn = document.getElementById('aiCopilotClose');
        const clearBtn = document.getElementById('aiCopilotClear');
        const messages = document.getElementById('aiCopilotMessages');
        const suggestions = document.getElementById('aiCopilotSuggestions');
        const input = document.getElementById('aiCopilotInput');
        const form = document.getElementById('aiCopilotForm');

        const CTX_PATH = resolveContextPath();
        const API_URL = CTX_PATH + '/api/ai-copilot';
        const STORAGE_KEY = 'smash_ai_copilot_history_v1_' + (CTX_PATH || 'root');
        const MAX_STORED_MESSAGES = 50;

        const initialMessagesHtml = messages ? messages.innerHTML : '';
        const initialSuggestions = suggestions
            ? Array.from(suggestions.querySelectorAll('.ai-chip')).map((chip) => ({
                query: chip.dataset.query || chip.textContent.trim(),
                label: chip.textContent.trim()
            }))
            : [];
        let historyEntries = [];
        let activeSuggestions = null;

        const readStoredState = () => {
            try {
                if (typeof root.localStorage === 'undefined') return null;
                const raw = root.localStorage.getItem(STORAGE_KEY);
                if (!raw) return null;
                const parsed = JSON.parse(raw);
                return parsed && typeof parsed === 'object' ? parsed : null;
            } catch (_) {
                return null;
            }
        };

        const persistState = () => {
            try {
                if (typeof root.localStorage === 'undefined') return;
                if (historyEntries.length === 0 && !activeSuggestions) {
                    root.localStorage.removeItem(STORAGE_KEY);
                    return;
                }
                const trimmed = historyEntries.slice(-MAX_STORED_MESSAGES);
                root.localStorage.setItem(STORAGE_KEY, JSON.stringify({
                    entries: trimmed,
                    suggestions: activeSuggestions
                }));
            } catch (_) {
                // Ignore storage quota or private-mode restriction
            }
        };

        const clearStoredState = () => {
            historyEntries = [];
            activeSuggestions = null;
            try {
                if (typeof root.localStorage !== 'undefined') {
                    root.localStorage.removeItem(STORAGE_KEY);
                }
            } catch (_) {}
        };

        const getCsrfHeadersAndToken = () => {
            const csrfInput = document.querySelector('input[name="csrfToken"], meta[name="csrf-token"]');
            const csrfToken = csrfInput ? (csrfInput.value || csrfInput.content || '') : '';
            const headers = { 'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8', 'X-Requested-With': 'XMLHttpRequest' };
            if (csrfToken) headers['X-CSRF-TOKEN'] = csrfToken;
            return { csrfToken, headers };
        };

        document.addEventListener('click', (e) => {
            const widget = document.getElementById('aiCopilotWidget');
            const dr = document.getElementById('aiCopilotDrawer');
            if (dr && dr.classList.contains('active') && widget && !widget.contains(e.target)) closeSmashAICopilot();
        });
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                const dr = document.getElementById('aiCopilotDrawer');
                if (dr && dr.classList.contains('active')) closeSmashAICopilot();
            }
        });

        if (trigger && drawer && trigger.dataset.copilotBound !== 'true') {
            trigger.dataset.copilotBound = 'true';
            trigger.addEventListener('click', (e) => toggleSmashAICopilot(e));
        }
        if (closeBtn && drawer && closeBtn.dataset.copilotBound !== 'true') {
            closeBtn.dataset.copilotBound = 'true';
            closeBtn.addEventListener('click', (e) => closeSmashAICopilot(e));
        }

        const scrollToBottom = () => { if (messages) messages.scrollTop = messages.scrollHeight; };
        const renderSuggestions = (list, skipSave) => {
            if (!suggestions) return;
            suggestions.innerHTML = '';
            list.forEach((item) => {
                const isObj = item && typeof item === 'object';
                const query = isObj ? (item.query || item.label || '') : String(item || '');
                const label = isObj ? (item.label || item.query || '') : String(item || '');
                if (!query) return;
                const btn = document.createElement('button');
                btn.type = 'button';
                btn.className = 'ai-chip';
                btn.dataset.query = query;
                btn.textContent = label;
                suggestions.appendChild(btn);
            });
            if (!skipSave) {
                activeSuggestions = list.slice();
                persistState();
            }
        };

        const appendUserMessage = (text, skipSave) => {
            if (!messages) return;
            const div = document.createElement('div');
            div.className = 'ai-message-row user-row';
            div.innerHTML = '<div class="ai-msg-bubble"><p class="mb-0">' + escapeHtml(text) + '</p></div>';
            messages.appendChild(div);
            scrollToBottom();
            if (!skipSave) {
                historyEntries.push({ role: 'user', text });
                persistState();
            }
        };

        const appendBotMessage = (reply, actionUrl, actionLabel, actionType, steps, actionCards, skipSave) => {
            if (!messages) return;
            const div = document.createElement('div');
            div.className = 'ai-message-row bot-row';
            const formatted = formatMarkdown(reply);
            let stepperHtml = '';
            if (steps && steps.length > 0) {
                const items = steps.map((s, i) => '<div class="ai-step-item"><span class="ai-step-num">' + (i + 1) + '</span><span style="line-height: 1.4;">' + escapeHtml(s) + '</span></div>').join('');
                stepperHtml = '<div class="ai-stepper-box"><div class="d-flex align-items-center justify-content-between mb-2"><span class="text-xs font-bold text-uppercase tracking-wider" style="font-size: 0.72rem; color: #10b981;"><i class="bi bi-list-check me-1"></i> Lộ trình thực hiện</span><span class="badge bg-emerald-100 text-emerald-800 font-bold" style="font-size: 9px; padding: 2px 6px;">100% Hoàn thành</span></div><div class="progress mb-2" style="height: 3px; background: rgba(0,0,0,0.08); border-radius: 999px;"><div class="progress-bar bg-success" style="width: 100%;"></div></div><div>' + items + '</div></div>';
            }
            let actionCardsHtml = '';
            if (actionCards && actionCards.length > 0) {
                actionCardsHtml = actionCards.map((c) => (
                    '<div class="ai-action-card" data-url="' + escapeHtml(c.url || '') + '">'
                    + '<div class="ai-action-card-body"><div class="ai-action-card-icon"><i class="bi ' + escapeHtml(c.icon || 'bi-arrow-right-circle') + ' text-success fs-6"></i></div>'
                    + '<div class="ai-action-card-content"><div class="ai-action-card-title-row"><strong class="ai-action-card-title">' + escapeHtml(c.title || '') + '</strong><span class="ai-action-card-badge">' + escapeHtml(c.badge || 'Gợi ý') + '</span></div>'
                    + (c.description ? '<small class="ai-action-card-desc">' + escapeHtml(c.description) + '</small>' : '')
                    + '</div></div><button type="button" class="action-card-btn">' + escapeHtml(c.ctaText || 'Xem ngay ➔') + '</button></div>'
                )).join('');
            } else if (actionUrl && actionLabel) {
                actionCardsHtml = '<div class="ai-action-card" data-url="' + escapeHtml(actionUrl) + '"><div class="ai-action-card-body"><div class="ai-action-card-icon"><i class="bi bi-box-arrow-up-right text-success fs-6"></i></div><div class="ai-action-card-content"><div class="ai-action-card-title-row"><strong class="ai-action-card-title">' + escapeHtml(actionLabel) + '</strong></div><small class="ai-action-card-desc">Chuyển hướng đến tính năng tương ứng</small></div></div><button type="button" class="action-card-btn">Mở ngay ➔</button></div>';
            }
            div.innerHTML = '<div class="ai-msg-avatar"><i class="bi bi-robot"></i></div><div class="ai-msg-bubble">' + formatted + stepperHtml + actionCardsHtml + '</div>';
            messages.appendChild(div);
            scrollToBottom();
            if (!skipSave) {
                historyEntries.push({
                    role: 'bot',
                    reply: reply || '',
                    actionUrl: actionUrl || null,
                    actionLabel: actionLabel || null,
                    actionType: actionType || null,
                    steps: Array.isArray(steps) ? steps : null,
                    actionCards: Array.isArray(actionCards) ? actionCards : null
                });
                persistState();
            }
        };

        // Khôi phục lịch sử hội thoại đã lưu khi chuyển trang / tải lại trang
        const storedState = readStoredState();
        if (storedState && Array.isArray(storedState.entries) && storedState.entries.length > 0) {
            historyEntries = storedState.entries.slice(-MAX_STORED_MESSAGES);
            historyEntries.forEach((entry) => {
                if (!entry || typeof entry !== 'object') return;
                if (entry.role === 'user' && entry.text) {
                    appendUserMessage(entry.text, true);
                } else if (entry.role === 'bot' && entry.reply) {
                    appendBotMessage(entry.reply, entry.actionUrl, entry.actionLabel, entry.actionType, entry.steps, entry.actionCards, true);
                }
            });
            if (Array.isArray(storedState.suggestions) && storedState.suggestions.length > 0) {
                activeSuggestions = storedState.suggestions;
                renderSuggestions(storedState.suggestions, true);
            }
        }

        const sendMessage = (text) => {
            appendUserMessage(text);
            if (messages) {
                const typ = document.createElement('div');
                typ.id = 'aiTypingIndicator';
                typ.className = 'ai-message-row bot-row';
                typ.innerHTML = '<div class="ai-msg-avatar"><i class="bi bi-robot"></i></div><div class="ai-msg-bubble text-muted small fst-italic"><span class="spinner-grow spinner-grow-sm me-1" style="width: 8px; height: 8px;"></span> Smash Copilot đang suy nghĩ...</div>';
                messages.appendChild(typ);
                scrollToBottom();
            }
            const path = root.location.pathname, search = root.location.search;
            const urlParams = new URLSearchParams(search);
            const entityType = path.includes('/product/detail') ? 'PRODUCT' : ((path.includes('/order/detail') || path.includes('/order/invoice')) ? 'ORDER' : '');
            const payload = new URLSearchParams({ query: text, currentPage: path + search, pageTitle: document.title });
            if (urlParams.get('id')) payload.append('entityId', urlParams.get('id'));
            if (entityType) payload.append('entityType', entityType);
            const { csrfToken, headers } = getCsrfHeadersAndToken();
            if (csrfToken) payload.append('csrfToken', csrfToken);

            const controller = typeof AbortController !== 'undefined' ? new AbortController() : null;
            const timeoutId = controller ? setTimeout(() => controller.abort(), 15000) : null;

            fetch(API_URL, { method: 'POST', headers, body: payload.toString(), signal: controller ? controller.signal : undefined })
                .then((res) => { if (!res.ok) throw new Error('Server returned ' + res.status); return res.json(); })
                .then((data) => {
                    const el = document.getElementById('aiTypingIndicator'); if (el) el.remove();
                    appendBotMessage(data.reply, data.actionUrl, data.actionLabel, data.actionType, data.steps, data.actionCards);
                    if (data.suggestions && data.suggestions.length > 0) renderSuggestions(data.suggestions);
                })
                .catch(() => {
                    const el = document.getElementById('aiTypingIndicator'); if (el) el.remove();
                    appendBotMessage('Xin lỗi, hiện tại tôi đang gặp chút gián đoạn kết nối. Vui lòng thử lại sau giây lát!');
                })
                .finally(() => { if (timeoutId) clearTimeout(timeoutId); });
        };

        if (clearBtn && messages) {
            clearBtn.addEventListener('click', () => {
                const { csrfToken, headers } = getCsrfHeadersAndToken();
                const clearBody = new URLSearchParams({ clear: 'true' });
                if (csrfToken) clearBody.append('csrfToken', csrfToken);
                fetch(API_URL, { method: 'POST', headers, body: clearBody.toString() }).catch(() => {});

                clearStoredState();
                messages.innerHTML = initialMessagesHtml;
                if (initialSuggestions.length > 0) {
                    renderSuggestions(initialSuggestions, true);
                }
                if (input) {
                    input.value = '';
                    input.focus();
                }
                scrollToBottom();
            });
        }
        if (suggestions) {
            suggestions.addEventListener('click', (e) => {
                const chip = e.target.closest('.ai-chip');
                if (chip) sendMessage(chip.dataset.query || chip.innerText.trim());
            });
        }
        if (messages) {
            messages.addEventListener('click', (e) => {
                const card = e.target.closest('.ai-action-card');
                if (card && card.dataset.url) { handleCardClick(card.dataset.url); return; }
                const routeBtn = e.target.closest('.ai-inline-route');
                if (routeBtn && routeBtn.dataset.route) {
                    let target = routeBtn.dataset.route;
                    if (CTX_PATH && !target.startsWith(CTX_PATH + '/') && target !== CTX_PATH) target = CTX_PATH + target;
                    handleCardClick(target);
                }
            });
        }
        if (form && input) {
            form.addEventListener('submit', (e) => {
                e.preventDefault();
                const text = input.value.trim();
                if (text) { sendMessage(text); input.value = ''; }
            });
        }
    }

    return { init, toggleSmashAICopilot, closeSmashAICopilot, handleCardClick, escapeHtml, formatMarkdown };
});
