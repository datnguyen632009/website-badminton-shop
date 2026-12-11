/**
 * Quản lý lỗi tập trung & kiểm thực dữ liệu (Centralized AppError & Validation)
 * Tuân thủ chuẩn Antigravity Pro: Không nuốt lỗi, chuẩn hóa mã trạng thái và logging.
 */

(function (root, factory) {
    const api = factory();
    if (typeof module !== 'undefined' && module.exports) {
        exports.AppError = api.AppError;
        exports.ErrorHandler = api.ErrorHandler;
        module.exports = {
            AppError: api.AppError,
            ErrorHandler: api.ErrorHandler,
            default: api.default
        };
    }
    if (typeof window !== 'undefined') {
        if (!window.AppError) window.AppError = api.AppError;
        if (!window.ErrorHandler) window.ErrorHandler = api.ErrorHandler;
    }
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
    'use strict';

    class AppError extends Error {
        // Khởi tạo trạng thái mặc định và nạp cấu hình ban đầu
        constructor(message, statusCode = 500, errorCode = 'INTERNAL_ERROR', details = []) {
            super(String(message || 'Đã xảy ra lỗi không xác định.'));
            this.name = 'AppError';
            const parsedCode = Number(statusCode);
            this.statusCode = Number.isFinite(parsedCode) && parsedCode >= 100 ? parsedCode : 500;
            this.errorCode = String(errorCode || 'INTERNAL_ERROR');
            this.details = Array.isArray(details) ? details : (details ? [details] : []);
            this.isOperational = true;
        }

        // Thực thi xử lý cho hàm toJSON
        toJSON() {
            return {
                success: false,
                error: {
                    code: this.errorCode,
                    message: this.message,
                    details: this.details
                }
            };
        }
    }

    const ErrorHandler = {
        // Xử lý sự kiện tương tác
        handle(error, context = 'Hệ thống') {
            const errorObj = typeof error === 'string' ? { message: error } : (error || {});
            const parsedStatus = Number(errorObj.statusCode || errorObj.status);
            const statusCode = Number.isFinite(parsedStatus) && parsedStatus >= 100 ? parsedStatus : 500;
            const message = errorObj.message || 'Đã xảy ra lỗi không xác định.';
            const errorCode = String(errorObj.errorCode || errorObj.code || 'UNKNOWN_ERROR');
            const details = Array.isArray(errorObj.details)
                ? errorObj.details
                : (errorObj.details ? [errorObj.details] : []);

            console.error(`[${context}] [${errorCode} - ${statusCode}]:`, message, details);

            if (typeof window !== 'undefined' && typeof window.showToast === 'function') {
                window.showToast(message, statusCode >= 500 ? 'error' : 'warning');
            }

            return {
                success: false,
                error: {
                    code: errorCode,
                    message,
                    details
                }
            };
        },

        // Thực thi xử lý cho hàm formatSuccess
        formatSuccess(data) {
            return {
                success: true,
                data
            };
        }
    };

    return {
        AppError,
        ErrorHandler,
        default: { AppError, ErrorHandler }
    };
});
