/**
 * ==============================================================================
 * SMASH BADMINTON - LẬP TRÌNH CƠ SỞ VỚI JAVASCRIPT: STORAGE
 * File: storage.js
 * Quản lý LocalStorage & SessionStorage với cơ chế fallback và an toàn lỗi.
 * ==============================================================================
 */

(function (root, factory) {
    const api = factory();
    if (typeof module !== 'undefined' && module.exports) {
        module.exports = api;
    }
    if (typeof window !== 'undefined') {
        if (root.__SMASH_JS_STORAGE_LOADED__) return;
        root.__SMASH_JS_STORAGE_LOADED__ = true;
        root.StorageService = api.StorageService; root.storage = api.storage;
        root.SmashStorage = api.storage; root.STORAGE_KEYS = api.STORAGE_KEYS;
    }
})(typeof globalThis !== 'undefined' ? globalThis : (typeof window !== 'undefined' ? window : this), function () {
    'use strict';

class StorageService {
    // Khởi tạo trạng thái mặc định và nạp cấu hình ban đầu
    constructor() {
        this.memoryFallback = new Map();
        this.prefix = 'smash_';
    }

    // Kiểm tra tính hợp lệ của Available
    _isAvailable(type = 'localStorage') {
        try {
            const storage = window[type];
            const testKey = '__storage_test__';
            storage.setItem(testKey, testKey);
            storage.removeItem(testKey);
            return true;
        } catch (e) {
            return false;
        }
    }

    // Đọc và lấy dữ liệu từ hệ thống
    get(key, defaultValue = null) {
        const fullKey = this.prefix + key;
        try {
            if (this._isAvailable('localStorage')) {
                const item = window.localStorage.getItem(fullKey);
                if (item === null) return defaultValue;
                return JSON.parse(item);
            }
        } catch (e) {
            console.warn('[Storage] Lỗi đọc từ localStorage, chuyển sang bộ nhớ tạm:', e);
        }
        return this.memoryFallback.has(fullKey) ? this.memoryFallback.get(fullKey) : defaultValue;
    }

    // Cập nhật và đồng bộ trạng thái
    set(key, value) {
        const fullKey = this.prefix + key;
        try {
            if (this._isAvailable('localStorage')) {
                window.localStorage.setItem(fullKey, JSON.stringify(value));
                return true;
            }
        } catch (e) {
            console.warn('[Storage] Lỗi ghi vào localStorage:', e);
        }
        this.memoryFallback.set(fullKey, value);
        return true;
    }

    // Xóa hoặc làm mới dữ liệu
    remove(key) {
        const fullKey = this.prefix + key;
        try {
            if (this._isAvailable('localStorage')) {
                window.localStorage.removeItem(fullKey);
            }
        } catch (ignored) {}
        this.memoryFallback.delete(fullKey);
    }

    // Xóa hoặc làm mới dữ liệu
    clear() {
        try {
            if (this._isAvailable('localStorage')) {
                Object.keys(window.localStorage).forEach(k => {
                    if (k.startsWith(this.prefix)) {
                        window.localStorage.removeItem(k);
                    }
                });
            }
        } catch (ignored) {}
        this.memoryFallback.clear();
    }
}

// Khởi tạo Singleton
const storage = new StorageService();

// Các Key chuẩn của toàn bộ hệ thống
const STORAGE_KEYS = {
    THEME_VERSION: 'site_version',         // 'v1' hoặc 'v2'
    CART_DATA: 'user_cart',                // Mảng sản phẩm giỏ hàng
    RECENT_SEARCHES: 'recent_searches',    // Lịch sử tìm kiếm
    WISHLIST: 'wishlist_ids',              // ID sản phẩm yêu thích
    PRICE_MIN: 'filter_price_min',         // Giá Min thanh trượt
    PRICE_MAX: 'filter_price_max',         // Giá Max thanh trượt
    LAST_LOCATION: 'user_location',        // Tọa độ người dùng
    AI_CHAT_HISTORY: 'ai_chat_history'     // Lịch sử chat AI
};

    return { StorageService, storage, STORAGE_KEYS };
});
