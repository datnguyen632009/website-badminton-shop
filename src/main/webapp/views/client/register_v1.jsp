<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
    <%@ taglib prefix="c" uri="jakarta.tags.core" %>
        <%@ taglib prefix="fn" uri="jakarta.tags.functions" %>
            <!DOCTYPE html>
            <html lang="vi">

            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <meta name="description"
                    content="Đăng ký tài khoản BADMINTON SHOP - Trải nghiệm mua sắm và dịch vụ căng cước BWF chuyên nghiệp">
                <title>Đăng Ký Tài Khoản - BADMINTON SHOP</title>
                <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
                <link rel="stylesheet"
                    href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css">
                <link rel="preconnect" href="https://fonts.googleapis.com">
                <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
                <link
                    href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Open+Sans:ital,wght@0,300..800;1,300..800&family=Roboto:wght@300;400;500;700;900&display=swap"
                    rel="stylesheet">
                <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/style.css">
                <link rel="stylesheet" href="${pageContext.request.contextPath}/assets/css/luxury-vip-2026.css">
                <style>
                    /* ============================================================
           QUANTUM CYBER-LUXURY VVIP ULTIMATE REGISTER INTERFACE v2.0
           ============================================================ */
                    :root {
                        --vvip-primary: #059669;
                        --vvip-secondary: #047857;
                        --vvip-accent: #10b981;
                        --vvip-gradient: linear-gradient(135deg, #059669 0%, #047857 50%, #10b981 100%);
                        --vvip-gradient-hover: linear-gradient(135deg, #047857 0%, #065f46 50%, #059669 100%);
                        --vvip-dark-bg: #030712;
                        --vvip-card-bg: #0b0f19;
                        --vvip-light-bg: #f8fafc;
                        --vvip-radius-xl: 40px;
                        --vvip-radius-md: 20px;
                        --vvip-shadow: 0 40px 90px -20px rgba(56, 189, 248, 0.3), 0 0 0 2px rgba(56, 189, 248, 0.2);
                    }

                    body {
                        font-family: 'Inter', 'Roboto', 'Open Sans', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
                        background-color: var(--vvip-light-bg);
                        color: #0f172a;
                        min-height: 100vh;
                        display: flex;
                        flex-direction: column;
                        background-image:
                            radial-gradient(circle at 10% 20%, rgba(56, 189, 248, 0.12) 0%, transparent 40%),
                            radial-gradient(circle at 90% 80%, rgba(129, 140, 248, 0.12) 0%, transparent 40%),
                            radial-gradient(circle at 50% 50%, rgba(192, 132, 252, 0.1) 0%, transparent 60%);
                        font-style: normal !important;
                    }

                    /* CHỐNG TOÀN BỘ CHỮ IN NGHIÊNG MẶC ĐỊNH */
                    em,
                    i.bi,
                    .perk-desc,
                    .hero-subtext,
                    .form-sub-title,
                    .preview-content-text,
                    .form-footer-nav,
                    label,
                    span,
                    p,
                    div,
                    a {
                        font-style: normal !important;
                    }

                    .heading-font {
                        font-family: 'Inter', 'Roboto', 'Open Sans', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
                        font-style: normal !important;
                    }

                    .main-register-section {
                        flex-grow: 1;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        padding: 2.5rem clamp(1rem, 2.5vw, 3rem);
                        width: 100% !important;
                        max-width: 100% !important;
                    }

                    .register-container {
                        width: 100% !important;
                        max-width: 100% !important;
                        background: #ffffff;
                        border-radius: var(--vvip-radius-xl);
                        box-shadow: var(--vvip-shadow);
                        border: 2px solid rgba(56, 189, 248, 0.3);
                        overflow: hidden;
                        display: flex;
                        animation: containerEntrance 0.8s cubic-bezier(0.16, 1, 0.3, 1);
                    }

                    @keyframes containerEntrance {
                        from {
                            opacity: 0;
                            transform: translateY(40px) scale(0.95);
                        }

                        to {
                            opacity: 1;
                            transform: translateY(0) scale(1);
                        }
                    }

                    /* Hero Left Column (VVIP Quantum Theme) */
                    .register-hero-side {
                        flex: 0 0 43%;
                        background: linear-gradient(135deg, #030712 0%, #0f172a 50%, #1e1b4b 100%);
                        color: #ffffff;
                        padding: 4.5rem 3.5rem;
                        position: relative;
                        display: flex;
                        flex-direction: column;
                        justify-content: space-between;
                        overflow: hidden;
                        border-right: 3px solid rgba(56, 189, 248, 0.3);
                    }

                    .register-hero-side::before {
                        content: '';
                        position: absolute;
                        top: 0;
                        left: 0;
                        right: 0;
                        bottom: 0;
                        background: url('https://images.unsplash.com/photo-1626224583764-f87db24ac4ea?q=80&w=2070&auto=format&fit=crop') center/cover no-repeat;
                        opacity: 0.18;
                        mix-blend-mode: luminosity;
                    }

                    .hero-mesh-glow {
                        position: absolute;
                        width: 600px;
                        height: 600px;
                        background: radial-gradient(circle, rgba(56, 189, 248, 0.45) 0%, rgba(129, 140, 248, 0.3) 50%, transparent 70%);
                        border-radius: 50%;
                        top: -200px;
                        left: -200px;
                        pointer-events: none;
                        animation: vvipPulse 6s ease-in-out infinite alternate;
                    }

                    @keyframes vvipPulse {
                        0% {
                            transform: scale(1) translate(0, 0);
                            opacity: 0.6;
                        }

                        100% {
                            transform: scale(1.25) translate(30px, 30px);
                            opacity: 0.95;
                        }
                    }

                    .hero-inner-content {
                        position: relative;
                        z-index: 2;
                    }

                    .hero-brand-badge {
                        display: inline-flex;
                        align-items: center;
                        gap: 12px;
                        background: rgba(56, 189, 248, 0.15);
                        border: 2px solid #38bdf8;
                        padding: 10px 24px;
                        border-radius: 9999px;
                        margin-bottom: 2.5rem;
                        box-shadow: 0 0 25px rgba(56, 189, 248, 0.35);
                    }

                    .hero-headline {
                        font-size: 3.2rem;
                        font-weight: 900;
                        line-height: 1.15;
                        letter-spacing: -0.02em;
                        margin-bottom: 1.5rem;
                        color: #ffffff;
                    }

                    .hero-headline span {
                        background: var(--vvip-gradient);
                        -webkit-background-clip: text;
                        background-clip: text;
                        -webkit-text-fill-color: transparent;
                        filter: drop-shadow(0 2px 12px rgba(56, 189, 248, 0.4));
                    }

                    .hero-subtext {
                        color: #94a3b8;
                        font-size: 1.1rem;
                        line-height: 1.8;
                        margin-bottom: 2.5rem;
                        font-weight: 500;
                    }

                    .perks-grid {
                        display: grid;
                        grid-template-columns: 1fr 1fr;
                        gap: 1.25rem;
                        position: relative;
                        z-index: 2;
                    }

                    .perk-card {
                        background: rgba(15, 23, 42, 0.85);
                        border: 2px solid rgba(56, 189, 248, 0.25);
                        border-radius: var(--vvip-radius-md);
                        padding: 1.25rem;
                        transition: all 0.35s ease;
                        position: relative;
                        overflow: hidden;
                        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
                    }

                    .perk-card:hover {
                        background: rgba(30, 41, 59, 0.95);
                        transform: translateY(-6px);
                        border-color: #38bdf8;
                        box-shadow: 0 18px 45px rgba(56, 189, 248, 0.4);
                    }

                    .perk-icon {
                        font-size: 1.8rem;
                        background: var(--vvip-gradient);
                        -webkit-background-clip: text;
                        background-clip: text;
                        -webkit-text-fill-color: transparent;
                        margin-bottom: 0.5rem;
                        display: inline-block;
                    }

                    .perk-title {
                        font-size: 0.95rem;
                        font-weight: 800;
                        color: #ffffff;
                        margin-bottom: 0.3rem;
                    }

                    .perk-desc {
                        font-size: 0.82rem;
                        color: #94a3b8;
                        line-height: 1.5;
                        font-weight: 500;
                    }

                    /* Form Right Column */
                    .register-form-side {
                        flex: 1;
                        padding: 4.5rem 4rem;
                        background: #ffffff;
                        overflow: visible;
                    }

                    .form-header-badge {
                        display: inline-block;
                        font-size: 0.8rem;
                        font-weight: 900;
                        text-transform: uppercase;
                        letter-spacing: 2px;
                        color: #0369a1;
                        background: #e0f2fe;
                        padding: 8px 18px;
                        border-radius: 9999px;
                        margin-bottom: 0.75rem;
                        border: 1.5px solid #bae6fd;
                    }

                    .form-main-title {
                        font-size: 2.5rem;
                        font-weight: 900;
                        letter-spacing: -0.02em;
                        margin-bottom: 0.4rem;
                        color: #0f172a;
                    }

                    .form-sub-title {
                        font-size: 1rem;
                        color: #475569;
                        margin-bottom: 2.2rem;
                        font-weight: 600;
                    }

                    /* Input Controls */
                    .field-label {
                        font-size: 0.88rem;
                        font-weight: 800;
                        margin-bottom: 0.5rem;
                        display: flex;
                        align-items: center;
                        gap: 6px;
                        color: #1e293b;
                    }

                    .field-label .req {
                        color: #ef4444;
                    }

                    .input-box {
                        position: relative;
                        margin-bottom: 0.5rem;
                    }

                    .input-box .icon-front {
                        position: absolute;
                        left: 1.25rem;
                        top: 50%;
                        transform: translateY(-50%);
                        color: #0ea5e9;
                        font-size: 1.2rem;
                        pointer-events: none;
                        transition: all 0.3s ease;
                    }

                    .input-box .form-control-enterprise,
                    .input-box .form-select-enterprise {
                        width: 100%;
                        background: #f8fafc;
                        border: 2px solid #cbd5e1;
                        border-radius: var(--vvip-radius-md);
                        padding: 0.95rem 1.15rem 0.95rem 3.4rem;
                        font-size: 0.95rem;
                        color: #0f172a;
                        font-family: inherit;
                        outline: none;
                        font-weight: 600;
                        transition: all 0.3s ease;
                    }

                    .input-box .form-select-enterprise {
                        cursor: pointer;
                        padding-right: 2.75rem;
                        appearance: none;
                        background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' fill='%230ea5e9' viewBox='0 0 16 16'%3E%3Cpath fill-rule='evenodd' d='M1.646 4.646a.5.5 0 0 1 .708 0L8 10.293l5.646-5.647a.5.5 0 0 1 .708.708l-6 6a.5.5 0 0 1-.708 0l-6-6a.5.5 0 0 1 0-.708z'/%3E%3C/svg%3E");
                        background-repeat: no-repeat;
                        background-position: right 1.25rem center;
                        background-size: 14px;
                    }

                    .input-box .form-control-enterprise:focus,
                    .input-box .form-select-enterprise:focus {
                        background: #ffffff;
                        border-color: #0ea5e9;
                        box-shadow: 0 0 0 5px rgba(14, 165, 233, 0.15), 0 10px 25px rgba(14, 165, 233, 0.1);
                    }

                    /* Trạng thái xác nhận mật khẩu chuẩn / lỗi */
                    .input-box .form-control-enterprise.is-match {
                        border-color: #10b981 !important;
                        background-color: #f0fdf4 !important;
                        box-shadow: 0 0 0 4px rgba(16, 185, 129, 0.15) !important;
                    }

                    .input-box .form-control-enterprise.is-mismatch {
                        border-color: #ef4444 !important;
                        background-color: #fef2f2 !important;
                        box-shadow: 0 0 0 4px rgba(239, 68, 68, 0.15) !important;
                    }

                    .eye-toggle-btn {
                        position: absolute;
                        right: 1.25rem;
                        top: 50%;
                        transform: translateY(-50%);
                        color: #64748b;
                        cursor: pointer;
                        font-size: 1.25rem;
                        padding: 4px;
                        transition: all 0.25s ease;
                        user-select: none;
                        z-index: 5;
                    }

                    .eye-toggle-btn:hover {
                        color: #0ea5e9;
                        transform: translateY(-50%) scale(1.15);
                    }

                    /* Password Strength Meter & Luxury Register Styles */
                    .password-strength-container {
                        margin-top: 0.65rem;
                        margin-bottom: 1.25rem;
                        background: #f8fafc;
                        border: 1px solid #e2e8f0;
                        border-radius: 14px;
                        padding: 12px 16px;
                        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.03);
                    }

                    .strength-bar-track {
                        height: 7px;
                        width: 100%;
                        background: #e2e8f0;
                        border-radius: 9999px;
                        overflow: hidden;
                        display: flex;
                        gap: 5px;
                        margin-bottom: 8px;
                    }

                    .strength-segment {
                        flex: 1;
                        height: 100%;
                        background: #e2e8f0;
                        transition: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);
                        border-radius: 9999px;
                    }

                    .strength-info-text {
                        font-size: 0.8rem;
                        font-weight: 700;
                        display: flex;
                        justify-content: space-between;
                        align-items: center;
                        color: #475569;
                    }

                    .strength-rules {
                        display: flex;
                        flex-wrap: wrap;
                        gap: 6px;
                        margin-top: 8px;
                    }

                    .rule-badge {
                        font-size: 0.72rem;
                        font-weight: 600;
                        padding: 3px 10px;
                        border-radius: 20px;
                        background: #ffffff;
                        color: #64748b;
                        border: 1px solid #cbd5e1;
                        transition: all 0.25s ease;
                        display: inline-flex;
                        align-items: center;
                        gap: 4px;
                    }

                    .rule-badge.passed {
                        background: #ecfdf5 !important;
                        color: #059669 !important;
                        border-color: #10b981 !important;
                        box-shadow: 0 2px 6px rgba(16, 185, 129, 0.15);
                    }

                    .rule-badge i {
                        font-size: 0.75rem;
                        transition: transform 0.2s ease;
                    }

                    .rule-badge.passed i {
                        transform: scale(1.15);
                        color: #10b981;
                    }

                    /* Notification Badge for Password Match status */
                    .password-match-feedback {
                        font-size: 0.82rem;
                        font-weight: 700;
                        margin-top: 8px;
                        padding: 6px 12px;
                        border-radius: 10px;
                        display: flex;
                        align-items: center;
                        gap: 8px;
                        transition: all 0.3s ease;
                    }

                    .password-match-feedback.match {
                        background: #ecfdf5;
                        color: #059669;
                        border: 1px solid #a7f3d0;
                    }

                    .password-match-feedback.mismatch {
                        background: #fef2f2;
                        color: #dc2626;
                        border: 1px solid #fecaca;
                    }

                    .form-control-enterprise.is-match {
                        border-color: #10b981 !important;
                        box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.2) !important;
                    }

                    .form-control-enterprise.is-mismatch {
                        border-color: #ef4444 !important;
                        box-shadow: 0 0 0 3px rgba(239, 68, 68, 0.2) !important;
                    }

                    @keyframes vvipShake {

                        0%,
                        100% {
                            transform: translateX(0);
                        }

                        20%,
                        60% {
                            transform: translateX(-6px);
                        }

                        40%,
                        80% {
                            transform: translateX(6px);
                        }
                    }

                    .shake {
                        animation: vvipShake 0.4s cubic-bezier(0.36, 0.07, 0.19, 0.97) both;
                        border-color: #ef4444 !important;
                        box-shadow: 0 0 15px rgba(239, 68, 68, 0.4) !important;
                    }

                    /* Live Address Preview Card */
                    .address-preview-card {
                        background: linear-gradient(135deg, #e0f2fe, #ede9fe);
                        border: 2px solid #38bdf8;
                        border-radius: var(--vvip-radius-md);
                        padding: 1.1rem 1.5rem;
                        margin-bottom: 1.75rem;
                        display: flex;
                        align-items: center;
                        gap: 16px;
                        box-shadow: 0 10px 25px rgba(56, 189, 248, 0.12);
                    }

                    .preview-icon-badge {
                        width: 46px;
                        height: 46px;
                        border-radius: 14px;
                        background: var(--vvip-gradient);
                        color: #ffffff;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        font-size: 1.3rem;
                        flex-shrink: 0;
                        box-shadow: 0 8px 20px rgba(56, 189, 248, 0.35);
                    }

                    .preview-content-title {
                        font-size: 0.78rem;
                        font-weight: 900;
                        text-transform: uppercase;
                        letter-spacing: 1px;
                        color: #0369a1;
                        margin-bottom: 4px;
                    }

                    .preview-content-text {
                        font-size: 0.95rem;
                        font-weight: 700;
                        color: #0f172a;
                        line-height: 1.4;
                    }

                    /* Submit Button */
                    .btn-register-submit {
                        width: 100%;
                        background: var(--vvip-gradient);
                        color: #ffffff;
                        border: none;
                        border-radius: 9999px;
                        padding: 1.15rem 2rem;
                        font-size: 1.1rem;
                        font-weight: 900;
                        letter-spacing: 1px;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        gap: 14px;
                        cursor: pointer;
                        box-shadow: 0 15px 35px -4px rgba(56, 189, 248, 0.5);
                        transition: all 0.35s ease;
                        position: relative;
                        overflow: hidden;
                    }

                    .btn-register-submit:hover {
                        background: var(--vvip-gradient-hover);
                        transform: translateY(-3px);
                        box-shadow: 0 22px 48px -4px rgba(56, 189, 248, 0.75);
                        filter: brightness(1.05);
                    }

                    .btn-register-submit:active {
                        transform: translateY(-1px);
                    }

                    .form-footer-nav {
                        text-align: center;
                        margin-top: 1.75rem;
                        font-size: 0.95rem;
                        color: #475569;
                        font-weight: 600;
                    }

                    .form-footer-nav a {
                        color: #0284c7;
                        font-weight: 900;
                        text-decoration: none;
                        transition: all 0.2s ease;
                    }

                    .form-footer-nav a:hover {
                        text-decoration: underline;
                        color: #0369a1;
                    }

                    @media (max-width: 992px) {
                        .register-container {
                            flex-direction: column;
                            max-width: 720px;
                        }

                        .register-hero-side {
                            padding: 3rem 2rem;
                            border-right: none;
                            border-bottom: 3px solid rgba(56, 189, 248, 0.3);
                        }

                        .register-form-side {
                            padding: 3rem 2rem;
                        }
                    }

                    @media (max-width: 576px) {
                        .main-register-section {
                            padding: 1.5rem 0.75rem;
                        }

                        .register-hero-side {
                            padding: 2rem 1.25rem;
                        }

                        .hero-headline {
                            font-size: 2.2rem;
                        }

                        .perks-grid {
                            grid-template-columns: 1fr;
                        }

                        .register-form-side {
                            padding: 2rem 1.25rem;
                        }

                        .form-main-title {
                            font-size: 1.8rem;
                        }
                    }
                </style>
            </head>

            <body>
                <jsp:include page="/views/layout/header_v1.jsp" />

                <main class="main-register-section">
                    <div class="register-container">

                        <!-- CỘT TRÁI: THƯƠNG HIỆU & ĐẶC QUYỀN VVIP QUANTUM -->
                        <div class="register-hero-side">
                            <div class="hero-mesh-glow"></div>
                            <div class="hero-inner-content">
                                <div class="hero-brand-badge">
                                    <i class="bi bi-award-fill text-info fs-5"></i>
                                    <span class="small fw-bold tracking-wider text-info">SMASH VVIP QUANTUM</span>
                                </div>

                                <div class="hero-headline heading-font">
                                    ĐỈNH CAO<br>
                                    <span>ĐẶC QUYỀN VÔ ĐỊCH</span><br>
                                    CẦU LÔNG
                                </div>

                                <div class="hero-subtext">
                                    Trở thành nhà vô địch thực thụ với tài khoản định danh VVIP. Trải nghiệm hệ thống
                                    chiết khấu tối đa, đặc quyền săn vợt phiên bản giới hạn và bảo hành điện tử toàn
                                    quốc.
                                </div>
                            </div>

                            <div class="perks-grid">
                                <div class="perk-card">
                                    <div class="perk-icon"><i class="bi bi-gem"></i></div>
                                    <div class="perk-title heading-font">Hạng VVIP Độc Quyền</div>
                                    <div class="perk-desc">Chiết khấu thành viên trọn đời.</div>
                                </div>
                                <div class="perk-card">
                                    <div class="perk-icon"><i class="bi bi-shield-check"></i></div>
                                    <div class="perk-title heading-font">Bảo Hành Điện Tử</div>
                                    <div class="perk-desc">Tra cứu nhanh chóng, chính hãng.</div>
                                </div>
                                <div class="perk-card">
                                    <div class="perk-icon"><i class="bi bi-lightning-charge-fill"></i></div>
                                    <div class="perk-title heading-font">Giao Hỏa Tốc 2H</div>
                                    <div class="perk-desc">Ưu tiên vận chuyển toàn quốc.</div>
                                </div>
                                <div class="perk-card">
                                    <div class="perk-icon"><i class="bi bi-patch-check-fill"></i></div>
                                    <div class="perk-title heading-font">100% Chính Hãng</div>
                                    <div class="perk-desc">Yonex, Victor, Li-Ning chuẩn hãng.</div>
                                </div>
                            </div>
                        </div>

                        <!-- CỘT PHẢI: FORM ĐĂNG KÝ -->
                        <div class="register-form-side">
                            <span class="form-header-badge heading-font">HỆ THỐNG ĐĂNG KÝ VVIP</span>
                            <h2 class="form-main-title heading-font">Khởi Tạo Tài Khoản</h2>
                            <p class="form-sub-title">Trở thành thành viên đặc quyền cao cấp nhất chỉ với vài bước định
                                danh.</p>

                            <c:if test="${not empty errorMessage}">
                                <div class="alert alert-danger d-flex align-items-center gap-3 rounded-4 py-3 px-4 mb-4 border-2 border-danger-subtle shadow-sm"
                                    role="alert" style="background: rgba(239, 68, 68, 0.1); color: #ef4444;">
                                    <i class="bi bi-exclamation-octagon-fill fs-4"></i>
                                    <span class="small fw-bold">${fn:escapeXml(errorMessage)}</span>
                                </div>
                            </c:if>

                            <form action="${pageContext.request.contextPath}/register" method="POST" id="registerForm"
                                novalidate>
                                <input type="hidden" name="csrfToken" value="${sessionScope.csrfToken}">

                                <!-- 1. HỌ TÊN & SỐ ĐIỆN THOẠI -->
                                <div class="row g-3">
                                    <div class="col-md-6">
                                        <label class="field-label">Họ và tên <span class="req">*</span></label>
                                        <div class="input-box">
                                            <input type="text" name="fullName" class="form-control-enterprise"
                                                value="${fn:escapeXml(fullName)}" placeholder="Vui lòng nhập họ và tên"
                                                required autofocus>
                                            <i class="bi bi-person-badge-fill icon-front"></i>
                                        </div>
                                    </div>

                                    <div class="col-md-6">
                                        <label class="field-label">Số điện thoại <span class="req">*</span></label>
                                        <div class="input-box">
                                            <input type="tel" name="phone" class="form-control-enterprise"
                                                value="${fn:escapeXml(phone)}" placeholder="Vui lòng nhập số điện thoại"
                                                required pattern="^0\d{9,10}$">
                                            <i class="bi bi-phone-fill icon-front"></i>
                                        </div>
                                    </div>
                                </div>

                                <!-- 2. EMAIL & CCCD & MST -->
                                <div class="row g-3">
                                    <div class="col-md-6">
                                        <label class="field-label">Địa chỉ Email <span class="req">*</span></label>
                                        <div class="input-box">
                                            <input type="email" name="email" class="form-control-enterprise"
                                                value="${fn:escapeXml(email)}" placeholder="name@example.com" required>
                                            <i class="bi bi-envelope-at-fill icon-front"></i>
                                        </div>
                                    </div>

                                    <div class="col-md-6">
                                        <label class="field-label">Số CCCD / CMND <span
                                                class="text-muted small fw-normal">(Tùy chọn)</span></label>
                                        <div class="input-box">
                                            <input type="text" name="cccd" id="cccdInput"
                                                class="form-control-enterprise font-mono" value="${fn:escapeXml(cccd)}"
                                                placeholder="12 chữ số căn cước" maxlength="12" autocomplete="off">
                                            <i class="bi bi-card-heading icon-front"></i>
                                        </div>
                                    </div>

                                    <div class="col-md-12">
                                        <div class="d-flex align-items-center justify-content-between mb-1">
                                            <label class="field-label mb-0" for="mstInput">Mã Số Thuế <span
                                                    class="text-muted small fw-normal">(Tùy chọn)</span></label>
                                            <span id="mstLinkedBadge"
                                                class="badge rounded-pill bg-success-subtle text-success border border-success-subtle px-2 py-1 small"
                                                style="display: none;">
                                                <i class="bi bi-link-45deg me-1"></i>Đồng bộ tự động theo CCCD (Đề án
                                                06)
                                            </span>
                                        </div>
                                        <div class="input-box position-relative">
                                            <input type="text" name="MST" id="mstInput"
                                                class="form-control-enterprise font-mono pe-5"
                                                value="${fn:escapeXml(MST)}"
                                                placeholder="Mã số thuế cá nhân (tự động gắn liên kết theo CCCD) / doanh nghiệp"
                                                maxlength="14" autocomplete="off">
                                            <i class="bi bi-receipt icon-front"></i>
                                            <button type="button" id="btnSyncMstWithCccd"
                                                class="btn btn-sm btn-outline-info position-absolute end-0 top-50 translate-middle-y me-2 rounded-pill px-2 py-1 shadow-sm"
                                                style="display: none; font-size: 0.75rem; z-index: 5;"
                                                title="Khôi phục liên kết đồng bộ theo số CCCD">
                                                <i class="bi bi-arrow-repeat me-1"></i>Đồng bộ theo CCCD
                                            </button>
                                        </div>
                                        <small class="form-text text-muted d-block mt-1" id="mstNoteText">
                                            <i class="bi bi-info-circle me-1"></i>Khi nhập số CCCD, Mã số thuế cá nhân
                                            sẽ tự động gắn liên kết theo số CCCD (theo Luật Quản lý thuế số 38/2019/QH14
                                            &amp; Đề án 06).
                                        </small>
                                    </div>

                                    <!-- 2.5 NGÀY THÁNG NĂM SINH & TÍNH TUỔI TỰ ĐỘNG (QUY ĐỊNH: ĐỦ 18 TUỔI) -->
                                    <div class="col-md-7">
                                        <label class="field-label">Ngày, tháng, năm sinh <span class="req">*</span>
                                            <small class="text-muted fw-normal">(Yêu cầu &ge; 18 tuổi)</small></label>
                                        <div class="input-box">
                                            <input type="date" name="dob" id="dobInput" class="form-control-enterprise"
                                                value="${fn:escapeXml(dob)}" required max="2026-12-31"
                                                onchange="calculateCustomerAge()" oninput="calculateCustomerAge()">
                                            <i class="bi bi-calendar-event-fill icon-front"></i>
                                        </div>
                                    </div>

                                    <div class="col-md-5">
                                        <label class="field-label">Số tuổi xác nhận <span class="req">*</span></label>
                                        <div id="ageBadgeContainer"
                                            class="p-2 px-3 rounded-3 d-flex align-items-center justify-content-between border"
                                            style="height: 48px; background: #f8fafc; border-color: #cbd5e1 !important;">
                                            <div class="d-flex align-items-center">
                                                <i class="bi bi-person-badge-fill me-2 fs-5" id="ageIconFront"
                                                    style="color: #64748b;"></i>
                                                <span id="calculatedAgeNumber" class="fw-bold fs-6 font-mono"
                                                    style="color: #1e293b;">-- tuổi</span>
                                            </div>
                                            <span id="calculatedAgeText"
                                                class="badge bg-secondary-subtle text-secondary border px-2 py-1 fw-semibold">
                                                <i class="bi bi-calculator me-1"></i>Chờ tính
                                            </span>
                                        </div>
                                        <input type="hidden" name="tuoi" id="tuoiHidden" value="">
                                    </div>
                                </div>

                                <!-- 3. MẬT KHẨU & ĐO ĐỘ MẠNH YẾU + XÁC NHẬN CÓ THÔNG BÁO KHỚP & BẢO MẬT -->
                                <div class="row g-3">
                                    <!-- Mật khẩu chính -->
                                    <div class="col-md-6">
                                        <label class="field-label d-flex justify-content-between align-items-center">
                                            <span>Mật khẩu bảo mật <span class="req">*</span></span>
                                            <span id="strengthBadge" class="badge rounded-pill bg-secondary"
                                                style="font-size:0.72rem;font-weight:700;">Chưa nhập</span>
                                        </label>
                                        <div class="input-box">
                                            <input type="password" id="password" name="password"
                                                class="form-control-enterprise" placeholder="Tối thiểu 8 ký tự "
                                                required minlength="8" autocomplete="new-password">
                                            <i class="bi bi-shield-lock-fill icon-front"></i>
                                            <i class="bi bi-eye-slash-fill eye-toggle-btn" id="togglePw"
                                                title="Ẩn/Hiện mật khẩu"></i>
                                        </div>
                                        <!-- Thanh đo độ mạnh mật khẩu chuyên nghiệp -->
                                        <div class="password-strength-container">
                                            <div class="strength-bar-track">
                                                <div class="strength-segment" id="seg1"></div>
                                                <div class="strength-segment" id="seg2"></div>
                                                <div class="strength-segment" id="seg3"></div>
                                                <div class="strength-segment" id="seg4"></div>
                                            </div>
                                            <div class="strength-info-text mb-2">
                                                <span id="strengthText"><i class="bi bi-shield-check me-1"></i>Độ bảo
                                                    mật: Chưa đánh giá</span>
                                                <span id="strengthPercent" class="fw-bold font-monospace">0%</span>
                                            </div>
                                            <!-- Bộ tiêu chí kiểm tra mật khẩu 5 yếu tố chuẩn NIST -->
                                            <div class="strength-rules">
                                                <span class="rule-badge" id="ruleLength"><i class="bi bi-circle"></i> ≥
                                                    8 ký tự</span>
                                                <span class="rule-badge" id="ruleUpper"><i class="bi bi-circle"></i> Chữ
                                                    hoa (A-Z)</span>
                                                <span class="rule-badge" id="ruleLower"><i class="bi bi-circle"></i> Chữ
                                                    thường (a-z)</span>
                                                <span class="rule-badge" id="ruleNumber"><i class="bi bi-circle"></i> Ký
                                                    số (0-9)</span>
                                                <span class="rule-badge" id="ruleSpecial"><i class="bi bi-circle"></i>
                                                    Ký tự đặc biệt (!@#$)</span>
                                            </div>
                                        </div>
                                    </div>

                                    <!-- Xác nhận mật khẩu (có thông báo khớp realtime & bảo mật) -->
                                    <div class="col-md-6">
                                        <label class="field-label">Xác nhận mật khẩu <span class="req">*</span></label>
                                        <div class="input-box">
                                            <input type="password" id="confirmPassword" name="confirmPassword"
                                                class="form-control-enterprise"
                                                placeholder="Nhập lại mật khẩu để xác nhận" required minlength="8"
                                                autocomplete="new-password">
                                            <i class="bi bi-lock-fill icon-front"></i>
                                            <i class="bi bi-eye-slash-fill eye-toggle-btn" id="toggleConfirmPw"
                                                title="Ẩn/Hiện xác nhận mật khẩu"></i>
                                        </div>
                                        <!-- Thông báo trạng thái khớp realtime -->
                                        <div id="confirmPasswordFeedback" class="password-match-feedback"
                                            style="display: none;">
                                            <i class="bi"></i> <span></span>
                                        </div>
                                        <div class="security-note mt-2"
                                            style="font-size:0.75rem;color:var(--muted,#64748b);">
                                            <i class="bi bi-shield-shaded me-1 text-success"></i>Mã hóa bảo mật đa tầng
                                            PBKDF2-HMAC-SHA256 chuẩn ngân hàng.
                                        </div>
                                    </div>
                                </div>

                                <!-- 4. ĐỊA CHỈ LIÊN HOÀN 3 CẤP (TỈNH/THÀNH PHỐ -> QUẬN/HUYỆN -> PHƯỜNG/XÃ) -->
                                <div class="row g-3 mb-1">
                                    <div class="col-md-4">
                                        <label class="field-label">Tỉnh / Thành phố <span class="req">*</span></label>
                                        <div class="input-box">
                                            <select name="province" id="provinceSelect" class="form-select-enterprise"
                                                required>
                                                <option value="" disabled selected>-- Chọn Tỉnh / Thành phố (34 mới
                                                    nhất) --</option>
                                            </select>
                                            <i class="bi bi-map-fill icon-front"></i>
                                        </div>
                                    </div>

                                    <div class="col-md-4">
                                        <label class="field-label">Quận / Huyện <span class="req">*</span></label>
                                        <div class="input-box">
                                            <select name="district" id="districtSelect" class="form-select-enterprise"
                                                required disabled>
                                                <option value="" disabled selected>-- Chọn Quận / Huyện --</option>
                                            </select>
                                            <i class="bi bi-geo-fill icon-front"></i>
                                        </div>
                                    </div>

                                    <div class="col-md-4">
                                        <label class="field-label">Phường / Xã / Đặc khu <span
                                                class="req">*</span></label>
                                        <div class="input-box">
                                            <select name="ward" id="wardSelect" class="form-select-enterprise" required
                                                disabled>
                                                <option value="" disabled selected>-- Chọn Phường / Xã / Đặc khu --
                                                </option>
                                            </select>
                                            <i class="bi bi-signpost-2-fill icon-front"></i>
                                        </div>
                                    </div>
                                    <input type="hidden" name="fullAddress" id="fullAddress" value="">
                                </div>

                                <!-- 5. SỐ NHÀ, TÊN ĐƯỜNG -->
                                <div class="mb-3">
                                    <label class="field-label">Số nhà, tên đường, ngõ, xóm <span
                                            class="req">*</span></label>
                                    <div class="input-box">
                                        <input type="text" name="street" id="streetInput"
                                            class="form-control-enterprise" value="${fn:escapeXml(street)}"
                                            placeholder="Vui lòng nhập tên đường" required>
                                        <i class="bi bi-house-door-fill icon-front"></i>
                                    </div>
                                </div>

                                <!-- 6. LIVE ADDRESS PREVIEW -->
                                <div class="address-preview-card" id="addressPreviewCard">
                                    <div class="preview-icon-badge">
                                        <i class="bi bi-geo-alt-fill"></i>
                                    </div>
                                    <div class="flex-grow-1">
                                        <div class="preview-content-title">Địa chỉ chuẩn hóa hệ thống:</div>
                                        <div class="preview-content-text" id="addressPreviewText">
                                            Vui lòng lựa chọn đầy đủ thông tin địa chỉ ở trên.
                                        </div>
                                    </div>
                                </div>

                                <!-- SUBMIT BUTTON -->
                                <button type="submit" class="btn-register-submit heading-font" id="submitBtn">
                                    <span>HOÀN TẤT ĐĂNG KÝ TÀI KHOẢN NGAY</span>
                                    <i class="bi bi-arrow-right-circle-fill fs-5"></i>
                                </button>

                                <div class="form-footer-nav">
                                    Đã có tài khoản thành viên?
                                    <a href="${pageContext.request.contextPath}/login">Đăng nhập ngay tại đây</a>
                                </div>
                            </form>
                        </div>

                    </div>
                </main>

                <jsp:include page="/views/layout/footer_v1.jsp" />

                <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
                <script src="${pageContext.request.contextPath}/Javascript/core/vietnam-address.js"></script>
                <div id="registerServerState" data-province="${fn:escapeXml(province)}" data-district="${fn:escapeXml(district)}" data-ward="${fn:escapeXml(ward)}" hidden></div>
                <script src="${pageContext.request.contextPath}/Javascript/pages/register-validator.js" defer></script>
                <script>
                    window.__REGISTER_ADDRESS_CONFIG__ = { provinceSelect: 'provinceSelect', districtSelect: 'districtSelect', wardSelect: 'wardSelect' };
                    function calculateCustomerAge() {
                        return window.SmashRegisterValidator ? window.SmashRegisterValidator.calculateCustomerAge() : null;
                    }
                    function validateRegisterAge(e) {
                        return window.SmashRegisterValidator ? window.SmashRegisterValidator.validateRegisterAge(e) : true;
                    }
                    document.addEventListener('DOMContentLoaded', function () {
                        const cccdInput = document.getElementById('cccdInput');
                        if (cccdInput) {
                            cccdInput.addEventListener('input', function () {
                                if (window.SmashRegisterValidator) window.SmashRegisterValidator.onCccdInput(this);
                            });
                        }
                    });
                </script>
            </body>

            </html>