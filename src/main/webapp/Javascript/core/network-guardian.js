/**
 * ==============================================================================
 * SMASH BADMINTON - LẬP TRÌNH CƠ SỞ VỚI JAVASCRIPT: NETWORK GUARDIAN
 * File: network-guardian.js
 * Giám sát trạng thái kết nối mạng (Online/Offline), lưu hàng đợi tác vụ khi rớt mạng
 * và tự động phát cảnh báo Toast tương tác theo thời gian thực (WEB1044 Bài 6 & 8).
 * ==============================================================================
 */

(function (root, factory) {
    if (typeof module !== 'undefined' && module.exports) {
        module.exports = factory();
        return;
    }
    if (root.__SMASH_JS_NETWORK_GUARDIAN_LOADED__) return;
    root.__SMASH_JS_NETWORK_GUARDIAN_LOADED__ = true;
    const api = factory();
    if (typeof window !== 'undefined') {
        if (!root.SmashNetworkGuardian) { const g = new api(); root.NetworkGuardian = g; root.SmashNetworkGuardian = g; }
    }
})(typeof globalThis !== 'undefined' ? globalThis : (typeof window !== 'undefined' ? window : this), function () {
    'use strict';

class NetworkGuardian {
    // Khởi tạo trạng thái mặc định và nạp cấu hình ban đầu
    constructor() {
        this.isOnline = (typeof navigator !== 'undefined' && typeof navigator.onLine === 'boolean') ? navigator.onLine : true;
        this.offlineQueue = [];
        this.storageKey = 'smash_offline_task_queue';
        this.init();
    }

    // Khởi chạy module, nạp dữ liệu và gắn các sự kiện DOM
    init() {
        if (typeof window === 'undefined') return;
        this.loadQueueFromStorage();
        this.bindNetworkEvents();
    }

    // Lắng nghe trạng thái kết nối mạng Online/Offline của trình duyệt
    bindNetworkEvents() {
        if (typeof window === 'undefined' || typeof window.addEventListener !== 'function') return;
        window.addEventListener('online', () => {
            this.isOnline = true;
            this.handleOnlineRestoration();
        });

        window.addEventListener('offline', () => {
            this.isOnline = false;
            this.handleOfflineDisconnection();
        });
    }

    // Hiển thị cảnh báo khi trình duyệt mất kết nối Internet
    handleOfflineDisconnection() {
        if (window.BadmintonToast) {
            window.BadmintonToast.warning(
                'Mất kết nối Internet! Hệ thống chuyển sang chế độ Offline an toàn. Mọi thao tác giỏ hàng sẽ được lưu tạm.',
                'MẠNG GIÁN ĐOẠN'
            );
        }
    }

    // Thông báo khôi phục mạng và đồng bộ lại hàng đợi tác vụ
    async handleOnlineRestoration() {
        if (window.BadmintonToast) {
            window.BadmintonToast.success(
                'Đã khôi phục kết nối Internet! Đang tự động đồng bộ lại dữ liệu...',
                'MẠNG HOẠT ĐỘNG'
            );
        }
        await this.flushQueue();
    }

    // Đưa tác vụ vào hàng đợi lưu tạm khi đang ngoại tuyến
    enqueueTask(task) {
        if (!task || !task.endpoint) return;
        this.offlineQueue.push({
            ...task,
            timestamp: Date.now()
        });
        this.saveQueueToStorage();
    }

    // Đồng bộ toàn bộ tác vụ trong hàng đợi khi có kết nối mạng trở lại
    async flushQueue() {
        if (this.offlineQueue.length === 0) return;

        const tasksToRun = [...this.offlineQueue];
        this.offlineQueue = [];
        this.saveQueueToStorage();

        const csrfToken = (typeof window !== 'undefined' && window.ApiService?.getCsrfToken?.()) || '';
        for (const task of tasksToRun) {
            const controller = typeof AbortController !== 'undefined' ? new AbortController() : null;
            const timeoutId = controller ? setTimeout(() => controller.abort(), 15000) : null;
            try {
                const headers = { 'Content-Type': 'application/x-www-form-urlencoded', ...(task.headers || {}) };
                if (csrfToken && !headers['X-CSRF-TOKEN']) headers['X-CSRF-TOKEN'] = csrfToken;
                await fetch(task.endpoint, {
                    method: task.method || 'POST',
                    headers,
                    body: task.body,
                    signal: controller ? controller.signal : undefined
                });
            } catch (err) {
                if (typeof window !== 'undefined' && window.ErrorHandler) {
                    window.ErrorHandler.handle(err, 'NetworkGuardianFlush');
                }
            } finally {
                if (timeoutId) clearTimeout(timeoutId);
            }
        }
    }

    // Nạp danh sách tác vụ đang chờ từ localStorage
    loadQueueFromStorage() {
        try {
            if (typeof localStorage !== 'undefined') {
                const raw = localStorage.getItem(this.storageKey);
                if (raw) {
                    const parsed = JSON.parse(raw);
                    if (Array.isArray(parsed)) this.offlineQueue = parsed;
                }
            }
        } catch (e) {
            console.warn('[NetworkGuardian] Không thể tải hàng đợi từ localStorage:', e.message);
            this.offlineQueue = [];
        }
    }

    // Lưu hàng đợi tác vụ ngoại tuyến vào localStorage
    saveQueueToStorage() {
        try {
            if (typeof localStorage !== 'undefined') {
                localStorage.setItem(this.storageKey, JSON.stringify(this.offlineQueue));
            }
        } catch (e) {
            console.warn('[NetworkGuardian] Không thể lưu hàng đợi vào localStorage:', e.message);
        }
    }
}

    NetworkGuardian.NetworkGuardian = NetworkGuardian; NetworkGuardian.default = NetworkGuardian; return NetworkGuardian;
});
