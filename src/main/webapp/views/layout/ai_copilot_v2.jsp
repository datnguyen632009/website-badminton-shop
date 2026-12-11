<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
    <%@ taglib prefix="c" uri="jakarta.tags.core" %>

        <!-- SMASH AI COPILOT COMPONENT (LUXURY ATHLETIC TECH 2026) -->
        <div id="aiCopilotWidget" class="no-print" data-context-path="${pageContext.request.contextPath}">
            <!-- Floating Trigger Button -->
            <button id="aiCopilotTrigger" type="button" class="ai-copilot-btn shadow-lg no-ripple"
                aria-expanded="false" aria-controls="aiCopilotDrawer" aria-label="Mở Trợ lý AI Cầu Lông">
                <span class="ai-pulse-ring"></span>
                <div class="ai-btn-inner">
                    <i class="bi bi-robot fs-4"></i>
                </div>
                <span class="ai-trigger-label d-none d-md-inline-block">Hỏi AI Copilot</span>
                <span class="online-indicator-dot"></span>
            </button>

            <!-- Chat Window Container -->
            <div id="aiCopilotDrawer" class="ai-copilot-window shadow-2xl">
                <!-- Header -->
                <div class="ai-window-header d-flex align-items-center justify-content-between p-3 border-bottom">
                    <div class="d-flex align-items-center gap-2">
                        <div class="ai-avatar-box flex-shrink-0">
                            <i class="bi bi-lightning-charge-fill text-warning"></i>
                        </div>
                        <div>
                            <h6 class="mb-0 fw-bold text-white d-flex align-items-center flex-wrap gap-2"
                                style="font-size: 0.95rem;">
                                <span>Smash AI Copilot 2026</span>
                                <span
                                    class="badge bg-emerald-500 bg-opacity-25 text-emerald-300 border border-emerald-400 border-opacity-50 rounded-pill small"
                                    style="font-size: 0.68rem; padding: 2px 8px; flex-shrink: 0;">Trực tuyến</span>
                            </h6>
                            <small class="text-white-50" style="font-size: 0.72rem;">Chuyên gia tư vấn vợt &amp; Hướng
                                dẫn quy trình</small>
                        </div>
                    </div>
                    <div class="d-flex align-items-center gap-1">
                        <button type="button" class="btn btn-sm text-white-50 btn-icon-round" id="aiCopilotClear"
                            title="Xóa lịch sử hội thoại">
                            <i class="bi bi-arrow-counterclockwise"></i>
                        </button>
                        <button type="button" class="btn btn-sm text-white btn-icon-round" id="aiCopilotClose"
                            title="Đóng" aria-label="Đóng khung chat">
                            <i class="bi bi-x-lg"></i>
                        </button>
                    </div>
                </div>

                <!-- Messages Body -->
                <div id="aiCopilotMessages" class="ai-messages-body p-3">
                    <div class="ai-message-row bot-row">
                        <div class="ai-msg-avatar">
                            <i class="bi bi-robot"></i>
                        </div>
                        <div class="ai-msg-bubble">
                            <p class="mb-1">Xin chào <strong>${not empty sessionScope.user.hoTen ?
                                    sessionScope.user.hoTen : 'bạn'}</strong>! 👋</p>
                            <p class="mb-0">Tôi là <strong>Smash AI Copilot</strong>. Tôi có thể tư vấn dòng vợt hợp
                                tay, hướng dẫn mức căng cước BWF, tra cứu bảo hành Laser điện tử hoặc đối soát hóa đơn
                                VAT.
                                Bạn cần hỗ trợ gì hôm nay?</p>
                        </div>
                    </div>
                </div>

                <!-- Quick Suggestions Chips (Bộ Gợi Ý Chạm 1-Chạm) -->
                <div id="aiCopilotSuggestions" class="ai-suggestions-container px-3 py-2 border-top">
                    <button type="button" class="ai-chip" data-query="Tư vấn vợt hợp tay cho tôi">🏸 Gợi ý vợt hợp
                        tay</button>
                    <button type="button" class="ai-chip" data-query="Tra cứu bảo hành laser điện tử">🔍 Tra cứu bảo
                        hành
                        laser</button>
                    <button type="button" class="ai-chip" data-query="Kiểm tra công nợ và hóa đơn">💳 Kiểm tra nợ &amp;
                        Hóa đơn</button>
                    <button type="button" class="ai-chip" data-query="Đặt lịch căng cước lấy ngay">⚡ Đặt lịch căng cước
                        lấy ngay</button>
                </div>

                <!-- Input Box Footer -->
                <div class="ai-window-footer p-2.5 border-top bg-slate-900">
                    <form id="aiCopilotForm" class="d-flex align-items-center gap-2 m-0" onsubmit="return false;">
                        <input type="text" id="aiCopilotInput" class="form-control ai-input-field"
                            placeholder="Nhập câu hỏi (Ví dụ: tư vấn vợt, bảo hành, đơn #1...)" autocomplete="off"
                            maxlength="300" />
                        <button type="submit" id="aiCopilotSendBtn" class="btn btn-primary ai-send-btn"
                            aria-label="Gửi câu hỏi">
                            <i class="bi bi-send-fill"></i>
                        </button>
                    </form>
                </div>
            </div>
        </div>

        <style>
            /* CSS Styling cho Smash AI Copilot - Luxury Athletic Tech 2026 */
            #aiCopilotWidget {
                position: fixed !important;
                bottom: 24px !important;
                right: 24px !important;
                z-index: 99999 !important;
                pointer-events: auto !important;
                font-family: inherit;
                display: block !important;
                visibility: visible !important;
            }

            .ai-copilot-btn {
                position: relative;
                display: flex;
                align-items: center;
                gap: 10px;
                background: linear-gradient(135deg, #059669 0%, #047857 50%, #0f172a 100%);
                color: #ffffff;
                border: 2px solid rgba(255, 255, 255, 0.4);
                border-radius: 9999px;
                padding: 10px 18px 10px 12px;
                cursor: pointer;
                box-shadow: 0 10px 25px -3px rgba(5, 150, 105, 0.5), 0 4px 6px -2px rgba(5, 150, 105, 0.2);
                transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            }

            .ai-copilot-btn:hover {
                transform: translateY(-3px) scale(1.03);
                box-shadow: 0 16px 32px -4px rgba(5, 150, 105, 0.6);
            }

            .ai-btn-inner {
                width: 40px;
                height: 40px;
                background: rgba(255, 255, 255, 0.15);
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                backdrop-filter: blur(4px);
            }

            .ai-trigger-label {
                font-size: 0.92rem;
                font-weight: 800;
                letter-spacing: 0.2px;
            }

            .online-indicator-dot {
                width: 8px;
                height: 8px;
                border-radius: 50%;
                background-color: #34d399;
                box-shadow: 0 0 10px #34d399;
                animation: pingDot 2s cubic-bezier(0, 0, 0.2, 1) infinite;
            }

            @keyframes pingDot {

                0%,
                100% {
                    opacity: 1;
                    transform: scale(1);
                }

                50% {
                    opacity: 0.4;
                    transform: scale(1.3);
                }
            }

            .ai-pulse-ring {
                position: absolute;
                inset: -4px;
                border-radius: 9999px;
                border: 2px solid #38bdf8;
                animation: aiPulse 2.2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
                pointer-events: none;
                opacity: 0.75;
            }

            @keyframes aiPulse {
                0% {
                    transform: scale(0.95);
                    opacity: 0.8;
                }

                50% {
                    transform: scale(1.1);
                    opacity: 0;
                }

                100% {
                    transform: scale(0.95);
                    opacity: 0;
                }
            }

            /* Chat Window Box */
            .ai-copilot-window {
                display: none;
                position: absolute;
                bottom: calc(100% + 16px);
                right: 0;
                width: 410px;
                max-width: calc(100vw - 32px);
                height: 580px;
                max-height: calc(100vh - 120px);
                background: #0f172a;
                border-radius: 24px;
                overflow: hidden;
                flex-direction: column;
                border: 1px solid rgba(255, 255, 255, 0.15);
                box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.35);
                backdrop-filter: blur(16px);
                animation: windowSlideIn 0.3s cubic-bezier(0.16, 1, 0.3, 1) forwards;
            }

            .ai-copilot-window.active {
                display: flex !important;
            }

            @keyframes windowSlideIn {
                from {
                    opacity: 0;
                    transform: translateY(20px) scale(0.96);
                }

                to {
                    opacity: 1;
                    transform: translateY(0) scale(1);
                }
            }

            .ai-window-header {
                background: linear-gradient(135deg, #022c22 0%, #064e3b 50%, #0f172a 100%);
                color: #ffffff;
            }

            .ai-avatar-box {
                width: 36px;
                height: 36px;
                border-radius: 10px;
                background: rgba(255, 255, 255, 0.12);
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 1.2rem;
                box-shadow: 0 0 12px rgba(16, 185, 129, 0.4);
            }

            .btn-icon-round {
                width: 32px;
                height: 32px;
                border-radius: 50%;
                display: inline-flex;
                align-items: center;
                justify-content: center;
                transition: all 0.2s;
                background: transparent;
                border: none;
            }

            .btn-icon-round:hover {
                background: rgba(255, 255, 255, 0.15);
                color: #ffffff;
            }

            .ai-messages-body {
                flex: 1;
                overflow-y: auto;
                background: #0b1120;
                display: flex;
                flex-direction: column;
                gap: 12px;
            }

            .ai-message-row {
                display: flex;
                gap: 10px;
                max-width: 90%;
            }

            .bot-row {
                align-self: flex-start;
            }

            .user-row {
                align-self: flex-end;
                flex-direction: row-reverse;
            }

            .ai-msg-avatar {
                width: 30px;
                height: 30px;
                border-radius: 50%;
                background: #059669;
                color: #ffffff;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 0.9rem;
                flex-shrink: 0;
            }

            .ai-msg-bubble {
                padding: 10px 14px;
                border-radius: 16px;
                font-size: 0.88rem;
                line-height: 1.5;
                position: relative;
                word-break: break-word;
            }

            .bot-row .ai-msg-bubble {
                background: #1e293b;
                color: #f1f5f9;
                border: 1px solid #334155;
                border-top-left-radius: 4px;
                box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
            }

            .user-row .ai-msg-bubble {
                background: linear-gradient(135deg, #059669 0%, #047857 100%);
                color: #ffffff;
                border-top-right-radius: 4px;
            }

            /* Stepper UI Styles */
            .ai-stepper-box {
                margin-top: 10px;
                padding: 12px;
                border-radius: 14px;
                background: rgba(15, 23, 42, 0.8);
                border: 1px solid rgba(52, 211, 153, 0.2);
            }

            .ai-step-item {
                display: flex;
                align-items: flex-start;
                gap: 10px;
                margin-bottom: 8px;
                font-size: 0.82rem;
            }

            .ai-step-item:last-child {
                margin-bottom: 0;
            }

            .ai-step-num {
                width: 22px;
                height: 22px;
                border-radius: 50%;
                background: #10b981;
                color: #ffffff;
                font-weight: 800;
                font-size: 0.72rem;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
                margin-top: 2px;
            }

            /* Action Card Styles */
            .ai-action-card {
                margin-top: 10px;
                padding: 12px 14px;
                border-radius: 14px;
                background: rgba(30, 41, 59, 0.9);
                border: 1.5px solid rgba(52, 211, 153, 0.3);
                transition: all 0.25s ease;
                cursor: pointer;
                text-decoration: none;
                display: flex;
                flex-direction: column;
                align-items: stretch;
                gap: 10px;
            }

            .ai-action-card:hover {
                border-color: #10b981;
                background: rgba(6, 78, 59, 0.3);
                transform: translateY(-1.5px);
                box-shadow: 0 4px 14px rgba(16, 185, 129, 0.18);
            }

            .ai-action-card-body {
                display: flex;
                align-items: flex-start;
                gap: 10px;
                min-width: 0;
            }

            .ai-action-card-icon {
                width: 34px;
                height: 34px;
                border-radius: 50%;
                background: rgba(16, 185, 129, 0.18);
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
                margin-top: 1px;
            }

            .ai-action-card-content {
                flex: 1;
                min-width: 0;
            }

            .ai-action-card-title-row {
                display: flex;
                align-items: center;
                justify-content: space-between;
                flex-wrap: wrap;
                gap: 6px;
                margin-bottom: 3px;
            }

            .ai-action-card-title {
                font-size: 0.84rem;
                line-height: 1.35;
                color: #f8fafc;
                word-break: normal;
                overflow-wrap: break-word;
            }

            .ai-action-card-badge {
                font-size: 0.65rem;
                font-weight: 700;
                padding: 2px 7px;
                border-radius: 999px;
                background: rgba(16, 185, 129, 0.2);
                color: #6ee7b7;
                border: 1px solid rgba(52, 211, 153, 0.35);
                white-space: nowrap;
                flex-shrink: 0;
            }

            .ai-action-card-desc {
                display: block;
                font-size: 0.74rem;
                line-height: 1.4;
                color: #cbd5e1;
                word-break: normal;
                overflow-wrap: break-word;
            }

            .action-card-btn {
                background: #059669;
                color: #ffffff;
                font-size: 0.76rem;
                font-weight: 700;
                padding: 7px 12px;
                border-radius: 10px;
                border: 1px solid rgba(52, 211, 153, 0.35);
                white-space: nowrap;
                width: 100%;
                text-align: center;
                transition: all 0.2s;
            }

            .ai-action-card:hover .action-card-btn {
                background: #10b981;
                color: #ffffff;
            }

            .ai-inline-code {
                background: rgba(15, 23, 42, 0.85);
                color: #e2e8f0;
                border: 1px solid #334155;
                padding: 1px 6px;
                border-radius: 6px;
                font-size: 0.8em;
                font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
            }

            .ai-inline-route {
                display: inline-flex;
                align-items: center;
                gap: 3px;
                background: rgba(16, 185, 129, 0.18);
                color: #6ee7b7;
                border: 1px solid rgba(52, 211, 153, 0.4);
                border-radius: 6px;
                padding: 0 6px;
                margin: 1px 2px;
                font-size: 0.8em;
                font-weight: 700;
                font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
                cursor: pointer;
                transition: all 0.2s;
            }

            .ai-inline-route:hover {
                background: #059669;
                color: #ffffff;
                border-color: #10b981;
            }

            /* Chips */
            .ai-suggestions-container {
                display: flex;
                gap: 6px;
                overflow-x: auto;
                white-space: nowrap;
                background: #0f172a;
                scrollbar-width: none;
            }

            .ai-suggestions-container::-webkit-scrollbar {
                display: none;
            }

            .ai-chip {
                background: #1e293b;
                color: #cbd5e1;
                border: 1px solid #334155;
                border-radius: 9999px;
                padding: 5px 12px;
                font-size: 0.76rem;
                font-weight: 600;
                cursor: pointer;
                transition: all 0.2s;
                flex-shrink: 0;
            }

            .ai-chip:hover {
                background: #059669;
                color: #ffffff;
                border-color: #059669;
            }

            /* Input */
            .ai-input-field {
                border-radius: 9999px;
                padding: 8px 16px;
                font-size: 0.88rem;
                background: #1e293b;
                color: #ffffff;
                border: 1.5px solid #334155;
            }

            .ai-input-field:focus {
                background: #0f172a;
                border-color: #059669;
                box-shadow: 0 0 0 3px rgba(5, 150, 105, 0.2);
                color: #ffffff;
            }

            .ai-send-btn {
                width: 38px;
                height: 38px;
                border-radius: 50%;
                padding: 0;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
                background: #059669;
                border: none;
                color: #ffffff;
            }

            /* Target element glow animation */
            .ai-highlight-glow {
                animation: highlightGlow 2.5s ease-out;
            }

            @keyframes highlightGlow {
                0% {
                    box-shadow: 0 0 0 4px #10b981;
                }

                50% {
                    box-shadow: 0 0 25px rgba(16, 185, 129, 0.6);
                }

                100% {
                    box-shadow: none;
                }
            }

            @media (max-width: 576px) {
                #aiCopilotWidget {
                    bottom: 16px;
                    right: 16px;
                }

                .ai-copilot-window {
                    position: fixed;
                    bottom: 0;
                    right: 0;
                    left: 0;
                    width: 100%;
                    height: 82vh;
                    max-width: 100%;
                    border-radius: 20px 20px 0 0;
                }
            }
        </style>

        <script>
            window.__AI_COPILOT_CONFIG__ = {
                CTX_PATH: '${pageContext.request.contextPath}',
                routeSafeChars: '&;.%+-'
            };
        </script>
        <script src="${pageContext.request.contextPath}/Javascript/pages/ai-copilot-widget.js" defer></script>
        <!-- END SMASH AI COPILOT COMPONENT -->