/**
 * ==============================================================================
 * SMASH BADMINTON - LẬP TRÌNH CƠ SỞ VỚI JAVASCRIPT: SMART SEARCH
 * File: smart-search.js
 * Tìm kiếm thông minh có đệm Debounce, lưu lịch sử tìm kiếm, gợi ý tự động
 * và tô sáng từ khóa khớp (WEB1044 Bài 2, 5, 6, 7, 8).
 * ==============================================================================
 */

(function (root, factory) {
    if (typeof module !== 'undefined' && module.exports) {
        module.exports = factory();
        return;
    }
    if (root.__SMASH_JS_SMART_SEARCH_LOADED__) return;
    root.__SMASH_JS_SMART_SEARCH_LOADED__ = true;
    const api = factory();
    if (typeof window !== 'undefined') {
        root.SmartSearchController = api;
        // Thực thi xử lý cho hàm boot
        const boot = () => { if (!root.SmashSmartSearch) root.SmashSmartSearch = new api(); };
        if (typeof document !== 'undefined') { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot(); }
    }
})(typeof globalThis !== 'undefined' ? globalThis : (typeof window !== 'undefined' ? window : this), function () {
    'use strict';

class SmartSearchController {
    constructor(options = {}) {
        this.inputSelector = options.inputSelector || '#searchQuery, #headerSearchInput, [name="q"]';
        this.resultsContainerId = options.resultsContainerId || 'liveSearchResultsBox';
        this.storageKey = 'smash_recent_search_queries';
        this.maxRecent = 6;
        this.debounceTime = options.debounceTime || 250;
        this.recentSearches = this.loadRecentSearches();
        this.timer = null;

        this.init();
    }

    // Khởi chạy module, nạp dữ liệu và gắn các sự kiện DOM
    init() {
        if (typeof document === 'undefined') return;
        this.bindEvents();
    }

    // Đọc và lấy dữ liệu RecentSearches
    loadRecentSearches() {
        try {
            if (typeof localStorage !== 'undefined') {
                const raw = localStorage.getItem(this.storageKey);
                if (raw) {
                    const parsed = JSON.parse(raw);
                    if (Array.isArray(parsed)) return parsed;
                }
            }
        } catch (e) {
            console.warn('[SmartSearch] Lỗi truy xuất lịch sử tìm kiếm từ localStorage:', e.message);
        }
        return ['Yonex Astrox 100ZZ', 'Li-Ning Aeronaut 9000C', 'Victor Thruster Ryuga', 'Vợt Cầu Lông Dưới 2 Triệu'];
    }

    // Lưu trữ trạng thái RecentSearches
    saveRecentSearches() {
        try {
            if (typeof localStorage !== 'undefined') {
                localStorage.setItem(this.storageKey, JSON.stringify(this.recentSearches));
            }
        } catch (e) {
            console.warn('[SmartSearch] Lỗi lưu lịch sử tìm kiếm vào localStorage:', e.message);
        }
    }

    // Thêm mới RecentQuery
    addRecentQuery(query) {
        const clean = String(query || '').trim();
        if (!clean) return;

        // Lọc bỏ từ trùng bằng filter() và thêm lên đầu bằng unshift() (Web1044 Bài 2)
        this.recentSearches = this.recentSearches.filter(q => q.toLowerCase() !== clean.toLowerCase());
        this.recentSearches.unshift(clean);

        if (this.recentSearches.length > this.maxRecent) {
            this.recentSearches = this.recentSearches.slice(0, this.maxRecent);
        }
        this.saveRecentSearches();
    }

    // Gắn bộ lắng nghe sự kiện tương tác cho các phần tử giao diện
    bindEvents() {
        const inputs = document.querySelectorAll(this.inputSelector);
        inputs.forEach(input => {
            input.addEventListener('input', (e) => {
                clearTimeout(this.timer);
                const keyword = e.target.value.trim();

                this.timer = setTimeout(() => {
                    this.executeSearch(keyword, input);
                }, this.debounceTime);
            });

            input.addEventListener('keydown', (e) => {
                if (e.key === 'Escape') {
                    this.hideDropdown();
                    return;
                }
                const box = document.getElementById(this.resultsContainerId);
                const items = box && box.style.display !== 'none' ? box.querySelectorAll('.smart-search-item') : [];
                if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && items.length > 0) {
                    e.preventDefault();
                    let activeIdx = Array.from(items).findIndex(el => el.classList.contains('active'));
                    if (e.key === 'ArrowDown') activeIdx = (activeIdx + 1) % items.length;
                    else activeIdx = activeIdx <= 0 ? items.length - 1 : activeIdx - 1;
                    items.forEach((el, idx) => {
                        const isActive = idx === activeIdx;
                        el.classList.toggle('active', isActive);
                        el.style.background = isActive ? 'rgba(16, 185, 129, 0.22)' : 'transparent';
                    });
                    return;
                }
                if (e.key === 'Enter') {
                    const activeItem = box && box.style.display !== 'none' ? box.querySelector('.smart-search-item.active') : null;
                    if (activeItem) {
                        e.preventDefault();
                        activeItem.click();
                        return;
                    }
                    this.addRecentQuery(input.value);
                }
            });
        });
    }

    // Thực hiện lọc và tìm kiếm sản phẩm theo từ khóa người dùng nhập
    executeSearch(keyword, inputElement) {
        if (!keyword) {
            this.hideDropdown();
            return;
        }

        const productCards = document.querySelectorAll('.product-item-col, .col-sm-6.col-md-4, .product-card-wrap');
        const matches = [];

        productCards.forEach(col => {
            const nameEl = col.querySelector('h6, .product-title, .fw-bold');
            const name = nameEl ? nameEl.innerText : '';
            if (name.toLowerCase().includes(keyword.toLowerCase())) {
                matches.push({
                    name,
                    element: col
                });
            }
        });

        this.renderDropdown(matches, keyword, inputElement);
    }

    // Mã hóa ký tự HTML đặc biệt để phòng chống XSS
    escapeHtml(value) {
        return String(value ?? '').replace(/[&<>"']/g, (ch) => (
            { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch]
        ));
    }

    // Thực thi xử lý cho hàm highlightKeyword
    highlightKeyword(text, keyword) {
        const safeText = this.escapeHtml(text);
        if (!keyword) return safeText;
        const safeKeyword = this.escapeHtml(keyword);
        const regex = new RegExp(`(${safeKeyword.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')})`, 'gi');
        return safeText.replace(regex, '<span class="text-warning fw-bold bg-warning-subtle px-1 rounded">$1</span>');
    }

    // Hiển thị danh sách kết quả gợi ý tìm kiếm lên giao diện
    renderDropdown(matches, keyword, inputElement) {
        let box = document.getElementById(this.resultsContainerId);
        if (!box) {
            box = document.createElement('div');
            box.id = this.resultsContainerId;
            box.className = 'live-search-dropdown shadow-lg rounded-4 p-3 border';
            box.style.cssText = `
                position: absolute;
                top: 100%;
                left: 0;
                right: 0;
                z-index: 9999;
                background: #0f172a;
                color: #ffffff;
                border-color: rgba(255, 255, 255, 0.15);
                max-height: 380px;
                overflow-y: auto;
            `;
            const parent = inputElement.parentElement;
            if (parent) {
                parent.style.position = 'relative';
                parent.appendChild(box);
            }
        }

        if (matches.length === 0) {
            box.innerHTML = `
                <div class="text-center py-3 text-white-50 small">
                    <i class="bi bi-search me-1"></i> Không tìm thấy vợt phù hợp với "<strong class="text-white">${this.escapeHtml(keyword)}</strong>"
                </div>
            `;
            box.style.display = 'block';
            return;
        }

        const topMatches = matches.slice(0, 5);
        const itemsHtml = topMatches.map((m, idx) => `
            <div class="smart-search-item d-flex align-items-center justify-content-between p-2 rounded-3 border-bottom border-secondary border-opacity-25" data-match-idx="${idx}" style="cursor: pointer; transition: background-color 0.15s ease;">
                <div>
                    <div class="fw-bold text-white small">${this.highlightKeyword(m.name, keyword)}</div>
                </div>
                <i class="bi bi-arrow-right text-info"></i>
            </div>
        `).join('');

        box.innerHTML = itemsHtml;
        box.querySelectorAll('.smart-search-item').forEach((row, idx) => {
            row.addEventListener('click', () => {
                const match = topMatches[idx];
                if (match && match.element) {
                    this.addRecentQuery(match.name);
                    this.hideDropdown();
                    match.element.scrollIntoView({ behavior: 'smooth', block: 'center' });
                }
            });
        });
        box.style.display = 'block';
    }

    // Ẩn hộp gợi ý tìm kiếm đang hiển thị
    hideDropdown() {
        const box = document.getElementById(this.resultsContainerId);
        if (box) box.style.display = 'none';
    }
}

    SmartSearchController.SmartSearchController = SmartSearchController; SmartSearchController.default = SmartSearchController; return SmartSearchController;
});
