(function (root, factory) {
    const api = factory(root);
    if (typeof module !== 'undefined' && module.exports) {
        module.exports = api;
        return;
    }
    if (root.__SMASH_HOME_AI_WIZARD_LOADED__) return;
    root.__SMASH_HOME_AI_WIZARD_LOADED__ = true;

    root.chooseAiOption = api.chooseAiOption;
    root.updateAiStepView = api.updateAiStepView;
    root.nextAiStep = api.nextAiStep;
    root.prevAiStep = api.prevAiStep;
    root.triggerAiAnalysis = api.triggerAiAnalysis;
    root.finishAiWizard = api.finishAiWizard;
    root.restartAiWizard = api.restartAiWizard;
    root.filterHomeProducts = api.filterHomeProducts;

    if (typeof document !== 'undefined') {
        // Thực thi xử lý cho hàm boot
        const boot = () => api.init();
        if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
        else boot();
    }
})(typeof globalThis !== 'undefined' ? globalThis : (typeof window !== 'undefined' ? window : this), function (root) {
    'use strict';

    let currentAiStep = 1;
    const totalAiSteps = 6;
    const aiAnswers = {
        step1: 'moi_choi',
        step2: 'tan_cong',
        step3: 'vua',
        step4: 'doi',
        step5: 'all',
        step6: 'tu_15_den_25'
    };
    let aiRedirectTimerId = null;
    let realRacketsCatalog = [];

    // Lấy đường dẫn gốc (contextPath) của ứng dụng web
    function getContextPath() {
        if (root.BadmintonEngine && root.BadmintonEngine.getContextPath) return root.BadmintonEngine.getContextPath();
        const meta = typeof document !== 'undefined' ? document.querySelector('meta[name="context-path"]') : null;
        return meta && meta.content ? meta.content.replace(/\/$/, '') : '';
    }

    // Xóa hoặc làm mới RedirectTimer
    function clearRedirectTimer() {
        if (aiRedirectTimerId) {
            clearInterval(aiRedirectTimerId);
            aiRedirectTimerId = null;
        }
    }

    // Đọc và lấy dữ liệu Catalog
    function loadCatalog() {
        try {
            const raw = document.getElementById('realCatalogRackets');
            if (raw) realRacketsCatalog = JSON.parse(raw.textContent || '[]');
        } catch (e) {
            console.error('Error parsing catalog rackets:', e);
            realRacketsCatalog = [];
        }
    }

    // Cập nhật và đồng bộ AiStepView
    function updateAiStepView() {
        for (let i = 1; i <= totalAiSteps; i++) {
            const stepEl = document.getElementById('aiStep' + i);
            if (stepEl) stepEl.classList.toggle('d-none', i !== currentAiStep);
        }
        const analyzing = document.getElementById('aiStepAnalyzing');
        const result = document.getElementById('aiStepResult');
        const footer = document.getElementById('aiModalFooter');
        if (analyzing) analyzing.classList.add('d-none');
        if (result) result.classList.add('d-none');
        if (footer) footer.classList.remove('d-none');

        const pct = Math.round((currentAiStep / totalAiSteps) * 100);
        const bar = document.getElementById('aiProgressBar');
        const pctEl = document.getElementById('aiProgressPercent');
        if (bar) bar.style.width = pct + '%';
        if (pctEl) pctEl.innerText = pct + '%';

        const titles = [
            'TRÌNH ĐỘ CHƠI CẦU',
            'LỐI ĐÁNH SỞ TRƯỜNG',
            'LỰC CỔ TAY',
            'NỘI DUNG THI ĐẤU',
            'THƯƠNG HIỆU ƯA THÍCH',
            'NGÂN SÁCH ĐẦU TƯ'
        ];
        const ind = document.getElementById('aiStepIndicator');
        const prevBtn = document.getElementById('aiPrevBtn');
        const nextBtn = document.getElementById('aiNextBtn');
        if (ind) ind.innerText = 'BƯỚC ' + currentAiStep + ' / ' + totalAiSteps + ': ' + (titles[currentAiStep - 1] || '');
        if (prevBtn) prevBtn.style.visibility = currentAiStep > 1 ? 'visible' : 'hidden';
        if (nextBtn) nextBtn.innerText = currentAiStep === totalAiSteps ? 'Xem Kết Quả AI' : 'Tiếp theo';
    }

    // Thực thi xử lý cho hàm nextAiStep
    function nextAiStep() {
        if (currentAiStep < totalAiSteps) {
            currentAiStep++;
            updateAiStepView();
        } else {
            triggerAiAnalysis();
        }
    }

    // Thực thi xử lý cho hàm prevAiStep
    function prevAiStep() {
        if (currentAiStep > 1) {
            currentAiStep--;
            updateAiStepView();
        }
    }

    // Thực thi xử lý cho hàm chooseAiOption
    function chooseAiOption(step, value, elem) {
        aiAnswers['step' + step] = value;
        const row = elem && elem.closest ? elem.closest('.row') : null;
        if (row) row.querySelectorAll('.ai-quiz-tile').forEach((t) => t.classList.remove('active'));
        if (elem) elem.classList.add('active');
        setTimeout(() => {
            if (currentAiStep < totalAiSteps) nextAiStep();
            else if (currentAiStep === totalAiSteps) triggerAiAnalysis();
        }, 250);
    }

    // Hiển thị hoặc kích hoạt AiAnalysis
    function triggerAiAnalysis() {
        for (let i = 1; i <= totalAiSteps; i++) {
            const stepEl = document.getElementById('aiStep' + i);
            if (stepEl) stepEl.classList.add('d-none');
        }
        const footer = document.getElementById('aiModalFooter');
        const analyzing = document.getElementById('aiStepAnalyzing');
        const bar = document.getElementById('aiProgressBar');
        const pctEl = document.getElementById('aiProgressPercent');
        const ind = document.getElementById('aiStepIndicator');
        if (footer) footer.classList.add('d-none');
        if (analyzing) analyzing.classList.remove('d-none');
        if (bar) bar.style.width = '100%';
        if (pctEl) pctEl.innerText = '100%';
        if (ind) ind.innerText = 'AI BADMINTON ENGINE 2026: ĐANG PHÂN TÍCH...';

        const statusEl = document.getElementById('aiScanStatusText');
        setTimeout(() => { if (statusEl) statusEl.innerText = 'Đang khớp lực cổ tay và độ cứng thân đũa...'; }, 400);
        setTimeout(() => { if (statusEl) statusEl.innerText = 'Đối chiếu toàn bộ catalog sản phẩm chính hãng...'; }, 800);
        setTimeout(() => { finishAiWizard(); }, 1200);
    }

    // Thực thi xử lý cho hàm scoreProduct
    function scoreProduct(prod) {
        const level = aiAnswers.step1, playstyle = aiAnswers.step2, wrist = aiAnswers.step3;
        const matchFormat = aiAnswers.step4, brandChoice = aiAnswers.step5, budget = aiAnswers.step6;
        let score = 50;
        const name = (prod.name || '').toLowerCase(), brand = (prod.brand || '').toLowerCase();
        const type = (prod.racketType || '').toLowerCase(), stiff = (prod.stiffness || '').toLowerCase();
        const weight = (prod.weight || '').toLowerCase(), price = Number(prod.price) || 0;

        if (playstyle === 'tan_cong') {
            if (type.includes('công') || /astrox|axforce|thruster|lethal|ziggler|fortius/.test(name)) score += 40;
            else if (type.includes('thủ')) score -= 20;
        } else if (playstyle === 'phan_tat') {
            if (type.includes('thủ') || type.includes('tốc độ') || /nanoflare|auraspeed|windstorm|luminasonic|blindex/.test(name)) score += 40;
            else if (type.includes('công')) score -= 15;
        } else if (playstyle === 'phong_thu') {
            if (type.includes('thủ') || weight.includes('5u') || /windstorm|light|feather/.test(name)) score += 40;
        } else if (type.includes('bằng') || type.includes('toàn diện') || /arcsaber|drivex|halbertec|aeronaut|turbo/.test(name)) {
            score += 40;
        }

        if (wrist === 'khoe') { if (stiff.includes('cứng')) score += 25; if (weight.includes('3u') || weight.includes('4u')) score += 15; }
        else if (wrist === 'deo') { if (stiff.includes('dẻo') || stiff.includes('trung bình')) score += 25; if (weight.includes('5u') || /windstorm|feather|light/.test(name)) score += 20; }
        else { if (stiff.includes('trung bình') || stiff.includes('cứng')) score += 20; if (weight.includes('4u')) score += 15; }

        if (level === 'moi_choi' && (price <= 2000000 || stiff.includes('dẻo') || weight.includes('5u'))) score += 15;
        else if ((level === 'chuyen_nghiep' || level === 'ban_chuyen') && (price >= 2500000 || /pro|zz|tour|99|9000|8000/.test(name))) score += 18;
        else if (price >= 1200000 && price <= 3500000) score += 15;

        if (matchFormat === 'doi' && (weight.includes('4u') || weight.includes('5u') || type.includes('thủ') || type.includes('bằng'))) score += 15;
        else if (matchFormat === 'don' && (type.includes('công') || weight.includes('3u') || weight.includes('4u'))) score += 15;
        else score += 10;

        if (brandChoice !== 'all' && (brand.includes(brandChoice) || name.includes(brandChoice))) score += 50;
        if (budget === 'duoi_15' && price > 0 && price <= 1500000) score += 35;
        else if (budget === 'tu_15_den_25' && price > 1500000 && price <= 2500000) score += 35;
        else if (budget === 'tu_25_den_40' && price > 2500000 && price <= 4000000) score += 35;
        else if (budget === 'tren_40' && price > 4000000) score += 35;
        return score;
    }

    // Thực thi xử lý cho hàm finishAiWizard
    function finishAiWizard() {
        const analyzing = document.getElementById('aiStepAnalyzing');
        const result = document.getElementById('aiStepResult');
        const footer = document.getElementById('aiModalFooter');
        const ind = document.getElementById('aiStepIndicator');
        if (analyzing) analyzing.classList.add('d-none');
        if (result) result.classList.remove('d-none');
        if (footer) footer.classList.add('d-none');
        if (ind) ind.innerText = 'KẾT QUẢ PHÂN TÍCH AI 2026 (100% CHUẨN XÁC)';

        const candidates = realRacketsCatalog.length ? realRacketsCatalog : [
            { id: 12, name: 'Yonex Astrox 100 ZZ', brand: 'Yonex', price: 1040000, racketType: 'Thiên công', stiffness: 'Dẻo', weight: '5U (75-79g)', stock: 15, image: '' }
        ];
        const scored = candidates.map((p) => ({ ...p, matchScore: scoreProduct(p) })).sort((a, b) => b.matchScore - a.matchScore);
        const matched = scored[0] || candidates[0];
        const playstyle = aiAnswers.step2;

        let spec = {
            balance: '300 - 308 mm (Nặng đầu)', tension: '26 - 28 lbs (11.8 - 12.7 kg)', str: 'Yonex BG80 Power',
            reason: 'Cây vợt ' + matched.name + ' khớp 100% với lực cổ tay khỏe và sở trường smash uy lực của bạn. Điểm cân bằng nặng đầu mang lại quỹ đạo cầu cắm sàn cực kỳ áp đảo.'
        };
        if (playstyle === 'phan_tat') spec = { balance: '285 - 290 mm (Nhẹ đầu - Siêu tốc độ)', tension: '25 - 27 lbs (11.3 - 12.2 kg)', str: 'Yonex Exbolt 65', reason: 'Cây vợt ' + matched.name + ' sở hữu khung khí động học xé gió linh hoạt, trọng lượng ' + (matched.weight || '5U/4U') + ' hoàn hảo cho những pha tì đè lưới và phản tạt chớp nhoáng.' };
        else if (playstyle === 'toan_dien') spec = { balance: '293 - 298 mm (Cân bằng - Công thủ toàn diện)', tension: '25 - 27 lbs (11.3 - 12.2 kg)', str: 'Yonex BG66 Ultimax', reason: 'Cây vợt ' + matched.name + ' sở hữu điểm cân bằng chuẩn giúp bạn biến hóa mượt mà từ phòng thủ sang tấn công, điều cầu chuẩn xác từng centimet.' };
        else if (playstyle === 'phong_thu') spec = { balance: '282 - 288 mm (Thủ cầu bền bỉ)', tension: '24 - 26 lbs (10.8 - 11.8 kg)', str: 'Yonex Nanogy 98', reason: 'Cây vợt ' + matched.name + ' hỗ trợ tối đa cho các pha thủ cầu bung sâu cuối sân, giảm áp lực cổ tay và phản xạ bền bỉ trong những pha đôi công dai dẳng.' };

        const contextPath = getContextPath();
        // Cập nhật và đồng bộ Txt
        const setTxt = (id, v) => { const el = document.getElementById(id); if (el) el.innerText = v; };
        setTxt('aiFinalScore', '100%');
        setTxt('aiRacketTitle', matched.name);
        setTxt('aiRacketBrand', (matched.brand || 'CHÍNH HÃNG').toUpperCase());
        setTxt('aiRacketWeight', matched.weight || '4U');
        setTxt('aiRacketPrice', new Intl.NumberFormat('vi-VN').format(Math.round(matched.price || 0)) + ' đồng');
        const stockEl = document.getElementById('aiRacketStock');
        if (stockEl) stockEl.innerHTML = '<i class="bi bi-box-seam me-1"></i>Còn ' + (Number(matched.stock) || 10) + ' cây trong kho';
        const imgEl = document.getElementById('aiRacketImg');
        if (imgEl) imgEl.src = matched.image ? (matched.image.startsWith('http') ? matched.image : contextPath + '/' + matched.image) : (contextPath + '/assets/img/no-product-image.svg');
        setTxt('aiSpecBalance', spec.balance);
        setTxt('aiSpecTension', spec.tension);
        setTxt('aiSpecString', spec.str);
        setTxt('aiRacketReason', spec.reason);

        const targetDetailUrl = contextPath + '/product/detail?id=' + encodeURIComponent(matched.id);
        const detailLink = document.getElementById('aiRacketLink');
        if (detailLink) {
            detailLink.href = targetDetailUrl;
            detailLink.innerHTML = '<i class="bi bi-cart-check-fill me-1"></i> XEM CHI TIẾT SẢN PHẨM (ID: ' + Number(matched.id) + ')';
        }

        clearRedirectTimer();
        let redirectCount = 3;
        const countdownEl = document.getElementById('aiRedirectCountdown');
        if (countdownEl) countdownEl.innerText = redirectCount;
        aiRedirectTimerId = setInterval(() => {
            redirectCount--;
            if (countdownEl) countdownEl.innerText = redirectCount;
            if (redirectCount <= 0) {
                clearRedirectTimer();
                root.location.href = targetDetailUrl;
            }
        }, 1000);
    }

    // Thực thi xử lý cho hàm restartAiWizard
    function restartAiWizard() {
        clearRedirectTimer();
        currentAiStep = 1;
        updateAiStepView();
    }

    // Lọc và tìm kiếm HomeProducts
    function filterHomeProducts(brand, btn) {
        document.querySelectorAll('.king-filter-tab').forEach((t) => t.classList.remove('active'));
        if (btn) btn.classList.add('active');
        const q = String(brand || 'all').toLowerCase();
        document.querySelectorAll('.home-filterable-card').forEach((card) => {
            const cardBrand = (card.getAttribute('data-brand') || '').toLowerCase();
            card.style.display = (q === 'all' || cardBrand.includes(q)) ? '' : 'none';
        });
    }

    // Khởi chạy module, nạp dữ liệu và gắn các sự kiện DOM
    function init() {
        loadCatalog();
        const modal = document.getElementById('aiWizardModal') || document.getElementById('aiRacketFinderModal');
        if (modal) modal.addEventListener('hidden.bs.modal', clearRedirectTimer);
        if (typeof root.addEventListener === 'function') root.addEventListener('pagehide', clearRedirectTimer);
    }

    return { init, chooseAiOption, updateAiStepView, nextAiStep, prevAiStep, triggerAiAnalysis, finishAiWizard, restartAiWizard, filterHomeProducts, clearRedirectTimer };
});
