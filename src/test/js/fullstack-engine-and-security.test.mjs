import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { FormValidator } from '../../main/webapp/Javascript/core/validator.js';
import footerShared from '../../main/webapp/Javascript/pages/footer-shared.js';

function createDomStub() {
    function makeNode(tag) {
        const node = {
            tagName: String(tag || 'div').toUpperCase(),
            children: [],
            childNodes: [],
            style: {},
            attributes: {},
            listeners: {},
            _text: '',
            classList: { add() {}, remove() {}, toggle() {}, contains() { return false; } },
            setAttribute(k, v) { this.attributes[k] = String(v); },
            getAttribute(k) { return this.attributes[k] ?? null; },
            addEventListener(ev, fn) { (this.listeners[ev] ||= []).push(fn); },
            querySelector() { return null; },
            querySelectorAll() { return []; },
            cloneNode() { return makeNode(this.tagName); },
            appendChild(c) { this.children.push(c); this.childNodes.push(c); return c; },
            append(...args) { args.forEach((a) => { if (typeof a === 'object') this.appendChild(a); else this._text += String(a); }); },
            replaceChildren(...args) { this.children = []; this.childNodes = []; this.append(...args); },
            remove() {},
            set textContent(v) { this._text = String(v ?? ''); },
            get textContent() { return this._text + this.children.map((c) => c.textContent).join(''); }
        };
        return node;
    }
    const body = makeNode('body');
    const doc = {
        readyState: 'complete',
        body,
        documentElement: { setAttribute() {}, getAttribute() { return 'v1'; } },
        createElement: (tag) => makeNode(tag),
        getElementById: () => null,
        querySelector: () => null,
        querySelectorAll: () => [],
        addEventListener() {}
    };
    return { doc, body };
}

test('Full-stack Engine, UMD Idempotency, XSS Immunity & 18+ Boundary Suite', async (t) => {
    await t.test('1. UMD/IIFE Double-Load Idempotency across 17 JS modules', () => {
        const { doc } = createDomStub();
        const memStore = new Map();
        const sandbox = {
            console, setTimeout, clearTimeout, setInterval, clearInterval,
            requestAnimationFrame: (cb) => setTimeout(cb, 0),
            cancelAnimationFrame: clearTimeout,
            Intl, URL, URLSearchParams, Headers, AbortController,
            HTMLElement: function () {},
            Event: function () {},
            navigator: { onLine: true },
            location: { pathname: '/badmintonshop.vn/home', search: '' },
            matchMedia: () => ({ matches: false }),
            localStorage: {
                getItem: (k) => (memStore.has(k) ? memStore.get(k) : null),
                setItem: (k, v) => memStore.set(k, String(v)),
                removeItem: (k) => memStore.delete(k)
            },
            sessionStorage: { getItem: () => null, setItem() {}, removeItem() {} },
            document: doc,
            addEventListener() {},
            removeEventListener() {},
            fetch: async () => ({ ok: true, status: 200, headers: new Headers({ 'content-type': 'application/json' }), json: async () => ({ success: true }) })
        };
        sandbox.window = sandbox;
        sandbox.globalThis = sandbox;
        sandbox.self = sandbox;
        vm.createContext(sandbox);

        const files = [
            'src/main/webapp/Javascript/core/app-error.js',
            'src/main/webapp/Javascript/core/models.js',
            'src/main/webapp/Javascript/core/storage.js',
            'src/main/webapp/Javascript/core/events.js',
            'src/main/webapp/Javascript/core/data.js',
            'src/main/webapp/Javascript/core/validator.js',
            'src/main/webapp/Javascript/ui/render.js',
            'src/main/webapp/Javascript/ui/slider.js',
            'src/main/webapp/Javascript/commerce/cart.js',
            'src/main/webapp/Javascript/ui/countdown.js',
            'src/main/webapp/Javascript/commerce/geolocation.js',
            'src/main/webapp/Javascript/commerce/products.js',
            'src/main/webapp/Javascript/ui/product-360-viewer.js',
            'src/main/webapp/Javascript/commerce/smart-search.js',
            'src/main/webapp/Javascript/core/network-guardian.js',
            'src/main/webapp/Javascript/commerce/wishlist-compare.js',
            'src/main/webapp/Javascript/commerce/customizer-racket.js',
            'src/main/webapp/Javascript/commerce/booking-court.js',
            'src/main/webapp/Javascript/admin/admin-analytics.js',
            'src/main/webapp/Javascript/admin/admin-order-ops.js',
            'src/main/webapp/Javascript/admin/admin-product-ops.js',
            'src/main/webapp/Javascript/commerce/cart-manager.js',
            'src/main/webapp/Javascript/core/app-fullstack-engine.js',
            'src/main/webapp/Javascript/pages/footer-shared.js',
            'src/main/webapp/Javascript/pages/cart-page.js',
            'src/main/webapp/Javascript/pages/home-ai-wizard.js',
            'src/main/webapp/Javascript/pages/register-validator.js',
            'src/main/webapp/Javascript/pages/ai-copilot-widget.js',
            'src/main/webapp/Javascript/ui/ux-polish-2026.js'
        ];
        for (const rel of files) {
            const code = fs.readFileSync(path.resolve(rel), 'utf8');
            assert.doesNotThrow(() => vm.runInContext(code, sandbox, { filename: rel + '#1' }), `First load failed: ${rel}`);
            assert.doesNotThrow(() => vm.runInContext(code, sandbox, { filename: rel + '#2' }), `Double load failed: ${rel}`);
        }
        assert.equal(typeof sandbox.AppError, 'function');
        assert.equal(typeof sandbox.CartManager, 'function');
        assert.equal(typeof sandbox.BadmintonEngine, 'object');
        assert.equal(typeof sandbox.SmashUxPolish, 'object');
        assert.equal(typeof sandbox.toggleProduct360View, 'function');
    });

    await t.test('2. BadmintonAPI.request maps AppError(message, statusCode, errorCode, details) accurately', async () => {
        const { doc } = createDomStub();
        const sandbox = {
            console, setTimeout, clearTimeout, Headers, AbortController, requestAnimationFrame: () => 0,
            location: { pathname: '/home', search: '' },
            document: doc,
            fetch: async () => ({
                ok: false,
                status: 404,
                headers: new Headers({ 'content-type': 'application/json' }),
                json: async () => ({ success: false, error: { code: 'NOT_FOUND', message: 'Không tìm thấy đơn' } })
            })
        };
        sandbox.window = sandbox;
        sandbox.globalThis = sandbox;
        vm.createContext(sandbox);
        vm.runInContext(fs.readFileSync('src/main/webapp/Javascript/core/app-error.js', 'utf8'), sandbox);
        vm.runInContext(fs.readFileSync('src/main/webapp/Javascript/core/app-fullstack-engine.js', 'utf8'), sandbox);

        await assert.rejects(
            () => sandbox.BadmintonEngine.api.request('/api/orders/999'),
            (err) => err instanceof sandbox.AppError && err.statusCode === 404 && err.errorCode === 'NOT_FOUND' && err.message === 'Không tìm thấy đơn'
        );

        const xss = '<img src=x onerror=alert(1)>';
        sandbox.BadmintonEngine.ui.toast(xss, 'warning');
        const toastWrap = doc.body.children[0];
        assert.equal(toastWrap.children[0].children[1].textContent, xss);
        assert.equal(toastWrap.children[0].children.every((n) => n.tagName !== 'IMG'), true);
    });

    await t.test('3. footer-shared builds safe DOM banner without script injection on malicious code', () => {
        const { doc } = createDomStub();
        const payload = "<script>alert(1)</script>'onclick='alert(2)";
        const banner = footerShared.buildNewsletterSuccessBanner(payload, doc);
        assert.ok(banner);
        const codeNode = banner.children[2];
        assert.equal(codeNode.textContent, payload);
        assert.equal(codeNode.attributes.onclick, undefined);
    });

    await t.test('4. FormValidator.checkAge18Plus handles exact 18th birthday boundary & invalid calendar dates', () => {
        const now = new Date();
        const pad = (n) => String(n).padStart(2, '0');
        const exact18 = `${now.getFullYear() - 18}-${pad(now.getMonth() + 1)}-${pad(now.getDate())}`;
        assert.equal(FormValidator.checkAge18Plus(exact18).isValid, true);
        assert.equal(FormValidator.checkAge18Plus(exact18).age, 18);

        const tomorrow18Ago = new Date(now.getFullYear() - 18, now.getMonth(), now.getDate() + 1);
        const notYet18 = `${tomorrow18Ago.getFullYear()}-${pad(tomorrow18Ago.getMonth() + 1)}-${pad(tomorrow18Ago.getDate())}`;
        const res17 = FormValidator.checkAge18Plus(notYet18);
        assert.equal(res17.isValid, false);
        assert.equal(res17.age, 17);

        assert.equal(FormValidator.checkAge18Plus('2008-02-31').isValid, false);
    });

    await t.test('5. ux-polish-2026 toggleProduct360View mounts Product360Viewer once and toggles cleanly', () => {
        const makeClassList = () => {
            const set = new Set();
            return {
                add: (c) => set.add(c),
                remove: (c) => set.delete(c),
                toggle: (c, force) => (force === undefined ? (set.has(c) ? (set.delete(c), false) : (set.add(c), true)) : (force ? (set.add(c), true) : (set.delete(c), false))),
                contains: (c) => set.has(c)
            };
        };
        const label = { textContent: 'Xoay 360°' };
        const btn = { classList: makeClassList(), attributes: {}, setAttribute(k, v) { this.attributes[k] = v; }, querySelector: () => label };
        const stage = { dataset: {}, classList: makeClassList() };
        const mainImg = { style: {} };
        const container = { dataset: {}, parentElement: { querySelectorAll: () => [] } };
        const badge = { classList: makeClassList(), offsetWidth: 10 };

        let mountedCount = 0;
        const mockDoc = {
            readyState: 'complete',
            documentElement: { dataset: {} },
            getElementById: (id) => ({ imageContainer: container, mainProductImg: mainImg, product360StageContainer: stage, btnToggle360View: btn }[id] || null),
            querySelectorAll: (sel) => (sel.includes('cart') ? [badge] : []),
            querySelector: () => null,
            addEventListener() {}
        };
        const sandbox = {
            document: mockDoc,
            matchMedia: () => ({ matches: false }),
            requestAnimationFrame: (cb) => cb(),
            Product360Viewer: function (opts) { mountedCount++; this.opts = opts; }
        };
        sandbox.window = sandbox;
        sandbox.globalThis = sandbox;
        vm.createContext(sandbox);
        vm.runInContext(fs.readFileSync('src/main/webapp/Javascript/ui/ux-polish-2026.js', 'utf8'), sandbox);

        assert.equal(sandbox.toggleProduct360View(), true);
        assert.equal(container.dataset.mode360, 'true');
        assert.equal(stage.classList.contains('active'), true);
        assert.equal(mainImg.style.display, 'none');
        assert.equal(mountedCount, 1);

        assert.equal(sandbox.toggleProduct360View(), false);
        assert.equal(container.dataset.mode360, 'false');
        assert.equal(mainImg.style.display, '');

        assert.equal(sandbox.toggleProduct360View(), true);
        assert.equal(mountedCount, 1);
        assert.equal(sandbox.SmashUxPolish.triggerCartBadgePop(mockDoc), 1);
        assert.equal(badge.classList.contains('ux-badge-pop'), true);
    });
});
