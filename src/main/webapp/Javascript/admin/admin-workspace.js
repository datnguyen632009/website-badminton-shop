(function () {
    'use strict';

    const hub = document.getElementById('adminWorkspaceHub');
    if (!hub) {
        return;
    }

    const ctx = hub.getAttribute('data-context-path') || '';
    const csrf = hub.getAttribute('data-csrf') || '';
    const statusEl = document.getElementById('workspaceStatusMsg');

    // Hiển thị hoặc kích hoạt Status
    function showStatus(msg, isError) {
        if (!statusEl) {
            return;
        }
        statusEl.textContent = msg;
        statusEl.className = 'small fw-semibold ms-2 ' + (isError ? 'text-danger' : 'text-success');
    }

    // Thực thi xử lý cho hàm postWorkspace
    async function postWorkspace(params) {
        const endpoint = `${ctx}/admin/api/workspace`;
        if (window.BadmintonEngine && window.BadmintonEngine.api) {
            return window.BadmintonEngine.api.postParams(endpoint, params, hub);
        }
        const body = new URLSearchParams(params);
        if (csrf && !body.has('csrfToken')) {
            body.set('csrfToken', csrf);
        }
        const controller = new AbortController();
        const timerId = window.setTimeout(() => controller.abort(), 15000);
        try {
            const res = await fetch(endpoint, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8',
                    'X-CSRF-TOKEN': csrf,
                    'X-Requested-With': 'XMLHttpRequest',
                    'Accept': 'application/json'
                },
                body: body.toString(),
                signal: controller.signal
            });
            const payload = await res.json();
            if (!res.ok || !payload.success) {
                throw new Error((payload.error && payload.error.message) || 'Yêu cầu thất bại');
            }
            return payload;
        } finally {
            window.clearTimeout(timerId);
        }
    }

    const prefForm = document.getElementById('workspacePrefForm');
    if (prefForm) {
        prefForm.addEventListener('submit', async function (e) {
            e.preventDefault();
            try {
                const fd = new FormData(prefForm);
                const data = {
                    action: 'savePreferences',
                    themeMode: fd.get('themeMode') || 'dark',
                    chartTimeRange: fd.get('chartTimeRange') || '30days',
                    autoRefreshInterval: fd.get('autoRefreshInterval') || '30',
                    compactMode: prefForm.querySelector('[name="compactMode"]')?.checked ? 'true' : 'false'
                };
                const res = await postWorkspace(data);
                showStatus(res.message || 'Đã lưu tùy chọn!', false);
            } catch (err) {
                showStatus(err.message, true);
            }
        });
    }

    const qaForm = document.getElementById('workspaceAddQuickActionForm');
    if (qaForm) {
        qaForm.addEventListener('submit', async function (e) {
            e.preventDefault();
            try {
                const fd = new FormData(qaForm);
                const res = await postWorkspace({
                    action: 'addQuickAction',
                    tieuDeAction: fd.get('tieuDeAction') || '',
                    duongDan: fd.get('duongDan') || '',
                    iconClass: fd.get('iconClass') || 'bi-lightning-charge'
                });
                showStatus(res.message || 'Đã thêm Quick Action!', false);
                window.location.reload();
            } catch (err) {
                showStatus(err.message, true);
            }
        });
    }

    hub.querySelectorAll('.ws-widget-toggle').forEach(function (chk) {
        chk.addEventListener('change', async function () {
            try {
                const res = await postWorkspace({
                    action: 'toggleWidget',
                    maWidgetCode: chk.getAttribute('data-code'),
                    trangThaiHienThi: chk.checked ? 'true' : 'false'
                });
                showStatus(res.message || 'Đã cập nhật Widget!', false);
            } catch (err) {
                chk.checked = !chk.checked;
                showStatus(err.message, true);
            }
        });
    });

    hub.querySelectorAll('.ws-qa-toggle').forEach(function (chk) {
        chk.addEventListener('change', async function () {
            try {
                const res = await postWorkspace({
                    action: 'toggleQuickAction',
                    maAction: chk.getAttribute('data-id'),
                    kichHoat: chk.checked ? 'true' : 'false'
                });
                showStatus(res.message || 'Đã cập nhật Quick Action!', false);
            } catch (err) {
                chk.checked = !chk.checked;
                showStatus(err.message, true);
            }
        });
    });

    hub.querySelectorAll('.ws-qa-delete').forEach(function (btn) {
        btn.addEventListener('click', async function () {
            try {
                const res = await postWorkspace({
                    action: 'deleteQuickAction',
                    maAction: btn.getAttribute('data-id')
                });
                showStatus(res.message || 'Đã xóa Quick Action!', false);
                window.location.reload();
            } catch (err) {
                showStatus(err.message, true);
            }
        });
    });
})();
