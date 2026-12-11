/**
 * ==============================================================================
 * SMASH BADMINTON - LẬP TRÌNH CƠ SỞ VỚI JAVASCRIPT: COURT BOOKING ENGINE
 * File: booking-court.js
 * Quản lý đặt sân cầu lông trực quan, phân định giờ vàng, kiểm tra xung đột
 * lịch và đồng hồ đếm ngược giữ chỗ 10 phút (WEB1044 Bài 2, 3, 5, 6, 7).
 * ==============================================================================
 */

(function (root, factory) {
    if (typeof module !== 'undefined' && module.exports) {
        module.exports = factory();
        return;
    }
    if (root.__SMASH_JS_BOOKING_COURT_LOADED__) return;
    root.__SMASH_JS_BOOKING_COURT_LOADED__ = true;
    const api = factory();
    if (typeof window !== 'undefined') {
        root.CourtBookingManager = api;
        // Thực thi xử lý cho hàm boot
        const boot = () => {
            if (!root.SmashCourtBooking) root.SmashCourtBooking = new api();
            if (typeof root.addEventListener === 'function') {
                root.addEventListener('pagehide', () => root.SmashCourtBooking && root.SmashCourtBooking.stopHoldTimer());
            }
        };
        if (typeof document !== 'undefined') { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot(); }
    }
})(typeof globalThis !== 'undefined' ? globalThis : (typeof window !== 'undefined' ? window : this), function () {
    'use strict';

class CourtBookingManager {
    // Khởi tạo trạng thái mặc định và nạp cấu hình ban đầu
    constructor() {
        this.courts = [
            { id: 1, name: 'Sân 1 (Thảm Yonex Tiêu Chuẩn)', baseRate: 100000, peakRate: 150000 },
            { id: 2, name: 'Sân 2 (Thảm Victor Thi Đấu)', baseRate: 100000, peakRate: 150000 },
            { id: 3, name: 'Sân 3 (Thảm Li-Ning Chống Trơn)', baseRate: 120000, peakRate: 170000 },
            { id: 4, name: 'Sân 4 (VIP Máy Lạnh & Live Cam)', baseRate: 180000, peakRate: 250000 }
        ];

        this.selectedSlots = []; // Mảng chứa các slot đã chọn: { courtId, time, price }
        this.bookedSlots = new Set(['1_07:00', '2_18:00', '4_19:00']); // Dữ liệu slot đã có khách
        this.peakHours = ['17:00', '18:00', '19:00', '20:00']; // Giờ cao điểm
        this.holdTimer = null;
        this.remainingSeconds = 600; // 10 phút giữ chỗ

        this.init();
    }

    // Khởi chạy module, nạp dữ liệu và gắn các sự kiện DOM
    init() {
        if (typeof document === 'undefined') return;
        this.renderSlots();
        this.bindEvents();
    }

    // Kiểm tra tính hợp lệ của PeakHour
    isPeakHour(timeString) {
        return this.peakHours.some(h => timeString.startsWith(h.substring(0, 2)));
    }

    // Tính toán giá trị SlotPrice
    calculateSlotPrice(courtId, timeString) {
        const court = this.courts.find(c => c.id === Number(courtId));
        if (!court) return 0;
        return this.isPeakHour(timeString) ? court.peakRate : court.baseRate;
    }

    // Thực thi xử lý cho hàm toggleSlot
    toggleSlot(courtId, timeString) {
        const slotKey = `${courtId}_${timeString}`;
        if (this.bookedSlots.has(slotKey)) {
            if (typeof window !== 'undefined' && window.BadmintonToast) {
                window.BadmintonToast.warning(`Khung giờ ${timeString} của sân đã có người đặt trước!`, 'TRÙNG LỊCH');
            }
            return false;
        }

        const existingIndex = this.selectedSlots.findIndex(s => s.courtId === courtId && s.time === timeString);
        if (existingIndex >= 0) {
            this.selectedSlots.splice(existingIndex, 1);
            if (this.selectedSlots.length === 0) this.stopHoldTimer();
        } else {
            const price = this.calculateSlotPrice(courtId, timeString);
            this.selectedSlots.push({ courtId, time: timeString, price });
            if (!this.holdTimer) this.startHoldTimer();
        }

        this.updateSummary();
        return true;
    }

    // Thực thi xử lý cho hàm startHoldTimer
    startHoldTimer() {
        this.remainingSeconds = 600;
        clearInterval(this.holdTimer);
        this.holdTimer = setInterval(() => {
            this.remainingSeconds--;
            if (typeof document !== 'undefined') {
                const timerEl = document.getElementById('courtHoldCountdownDisplay');
                if (timerEl) {
                    const mins = String(Math.floor(this.remainingSeconds / 60)).padStart(2, '0');
                    const secs = String(this.remainingSeconds % 60).padStart(2, '0');
                    timerEl.textContent = `${mins}:${secs}`;
                }
            }

            if (this.remainingSeconds <= 0) {
                this.stopHoldTimer();
                this.selectedSlots = [];
                this.updateSummary();
                if (typeof window !== 'undefined' && window.BadmintonToast) {
                    window.BadmintonToast.warning('Hết thời gian giữ chỗ (10 phút). Các khung giờ đã được hoàn lại!', 'HẾT HẠN GIỮ CHỖ');
                }
            }
        }, 1000);
    }

    // Thực thi xử lý cho hàm stopHoldTimer
    stopHoldTimer() {
        clearInterval(this.holdTimer);
        this.holdTimer = null;
    }

    // Đọc và lấy dữ liệu TotalAmount
    getTotalAmount() {
        return this.selectedSlots.reduce((sum, slot) => sum + slot.price, 0);
    }

    // Đọc và lấy dữ liệu FormattedTotal
    getFormattedTotal() {
        return new Intl.NumberFormat('vi-VN').format(this.getTotalAmount()) + ' đồng';
    }

    // Cập nhật và đồng bộ Summary
    updateSummary() {
        if (typeof document === 'undefined') return;
        const totalEl = document.getElementById('courtBookingTotalDisplay');
        const countEl = document.getElementById('courtBookingCountDisplay');

        if (totalEl) totalEl.textContent = this.getFormattedTotal();
        if (countEl) countEl.textContent = `${this.selectedSlots.length} giờ`;
    }

    // Thực thi xử lý cho hàm confirmBooking
    confirmBooking(customerName, customerPhone) {
        if (this.selectedSlots.length === 0) {
            if (typeof window !== 'undefined' && window.BadmintonToast) {
                window.BadmintonToast.warning('Vui lòng chọn ít nhất 1 khung giờ chơi!', 'ĐẶT SÂN');
            }
            return null;
        }

        if (!customerName || !customerPhone) {
            if (typeof window !== 'undefined' && window.BadmintonToast) {
                window.BadmintonToast.warning('Vui lòng nhập họ tên và số điện thoại người đặt sân!', 'THÔNG TIN ĐẶT SÂN');
            }
            return null;
        }

        const bookingRef = 'BK-' + Math.floor(100000 + Math.random() * 900000);
        this.selectedSlots.forEach(s => this.bookedSlots.add(`${s.courtId}_${s.time}`));

        const receipt = {
            ref: bookingRef,
            customerName,
            customerPhone,
            slots: [...this.selectedSlots],
            total: this.getTotalAmount(),
            bookedAt: new Date()
        };

        this.selectedSlots = [];
        this.stopHoldTimer();
        this.updateSummary();

        if (typeof window !== 'undefined' && window.BadmintonToast) {
            window.BadmintonToast.success(`Đặt sân thành công! Mã biên lai: ${bookingRef}`, 'ĐẶT SÂN THÀNH CÔNG');
        }

        return receipt;
    }

    // Tạo và cập nhật hiển thị Slots
    renderSlots() {
        if (typeof document === 'undefined') return;
        const slotButtons = document.querySelectorAll('[data-court-slot]');
        slotButtons.forEach(btn => {
            const courtId = btn.getAttribute('data-court-id');
            const time = btn.getAttribute('data-slot-time');
            if (courtId && time && this.bookedSlots.has(`${courtId}_${time}`)) {
                btn.classList.add('disabled', 'booked-slot');
                btn.setAttribute('disabled', 'true');
                btn.title = 'Khung giờ này đã có người đặt trước';
            }
        });
    }

    // Gắn bộ lắng nghe sự kiện tương tác cho các phần tử giao diện
    bindEvents() {
        document.addEventListener('click', (e) => {
            const btn = e.target.closest('[data-court-slot]');
            if (!btn) return;

            e.preventDefault();
            const courtId = Number(btn.getAttribute('data-court-id'));
            const time = btn.getAttribute('data-slot-time');
            if (courtId && time) {
                this.toggleSlot(courtId, time);
                btn.classList.toggle('selected-slot');
            }
        });
    }
}

    CourtBookingManager.CourtBookingManager = CourtBookingManager; CourtBookingManager.default = CourtBookingManager; return CourtBookingManager;
});
