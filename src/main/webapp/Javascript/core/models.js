/**
 * ==============================================================================
 * SMASH BADMINTON - LẬP TRÌNH CƠ SỞ VỚI JAVASCRIPT: MODELS
 * File: models.js
 * Định nghĩa các Model đối tượng ES6 OOP đại diện cho các thực thể hệ thống.
 * Tích hợp toàn diện 8 bài học Web1044: Mảng đối tượng, push/unshift/pop/shift,
 * find/filter/some/every, forEach/map/reduce/sort.
 * ==============================================================================
 */

(function (root, factory) {
    const api = factory();
    if (typeof module !== 'undefined' && module.exports) {
        exports.Product = api.Product;
        exports.CartItem = api.CartItem;
        exports.Cart = api.Cart;
        exports.Customer = api.Customer;
        exports.Order = api.Order;
        exports.WarrantyRecord = api.WarrantyRecord;
        exports.FilterCriteria = api.FilterCriteria;
        exports.ChatMessage = api.ChatMessage;
        module.exports = {
            Product: api.Product,
            CartItem: api.CartItem,
            Cart: api.Cart,
            Customer: api.Customer,
            Order: api.Order,
            WarrantyRecord: api.WarrantyRecord,
            FilterCriteria: api.FilterCriteria,
            ChatMessage: api.ChatMessage,
            default: api.default
        };
        return;
    }
    if (root.__SMASH_JS_MODELS_LOADED__) return;
    root.__SMASH_JS_MODELS_LOADED__ = true;
    if (typeof window !== 'undefined') {
        root.Product = api.Product; root.CartItem = api.CartItem; root.Cart = api.Cart;
        root.Customer = api.Customer; root.Order = api.Order; root.WarrantyRecord = api.WarrantyRecord;
        root.FilterCriteria = api.FilterCriteria; root.ChatMessage = api.ChatMessage;
        root.SmashModels = api.default; root.BadmintonModels = api.default;
    }
})(typeof globalThis !== 'undefined' ? globalThis : (typeof window !== 'undefined' ? window : this), function () {
    'use strict';

class Product {
    constructor({
        id = 0,
        name = '',
        price = 0,
        originalPrice = 0,
        brand = '',
        category = '',
        racketType = '',
        weight = '4U (80-84g)',
        balancePoint = '295mm',
        shaftFlex = 'Trung bình',
        maxTension = '30 lbs',
        stock = 0,
        rating = 5.0,
        reviewCount = 0,
        imgUrl = '',
        description = '',
        isActive = true
    } = {}) {
        this.id = Number(id);
        this.name = String(name).trim();
        this.price = Math.max(0, Number(price) || 0);
        this.originalPrice = Number(originalPrice) || this.price;
        this.brand = String(brand).trim();
        this.category = String(category).trim();
        this.racketType = String(racketType).trim();
        this.weight = String(weight).trim();
        this.balancePoint = String(balancePoint).trim();
        this.shaftFlex = String(shaftFlex).trim();
        this.maxTension = String(maxTension).trim();
        this.stock = Math.max(0, Number(stock) || 0);
        this.rating = Number(rating) || 5.0;
        this.reviewCount = Math.max(0, Number(reviewCount) || 0);
        this.imgUrl = String(imgUrl).trim();
        this.description = String(description).trim();
        this.isActive = Boolean(isActive);
    }

    // Đọc và lấy dữ liệu FormattedPrice
    getFormattedPrice() {
        return new Intl.NumberFormat('vi-VN').format(this.price) + ' đồng';
    }

    // Đọc và lấy dữ liệu FormattedOriginalPrice
    getFormattedOriginalPrice() {
        return new Intl.NumberFormat('vi-VN').format(this.originalPrice) + ' đồng';
    }

    // Đọc và lấy dữ liệu DiscountPercent
    getDiscountPercent() {
        if (this.originalPrice > this.price && this.originalPrice > 0) {
            return Math.round(((this.originalPrice - this.price) / this.originalPrice) * 100);
        }
        return 0;
    }

    // Kiểm tra tính hợp lệ của InStock
    isInStock() {
        return this.stock > 0 && this.isActive;
    }
}

class CartItem {
    // Khởi tạo trạng thái mặc định và nạp cấu hình ban đầu
    constructor(product, quantity = 1, tension = 'Căng tiêu chuẩn 10.5kg', stringType = 'Yonex BG65') {
        this.product = product instanceof Product ? product : new Product(product);
        this.quantity = Math.max(1, Number(quantity) || 1);
        this.tension = String(tension || 'Căng tiêu chuẩn 10.5kg');
        this.stringType = String(stringType || 'Yonex BG65');
    }

    // Đọc và lấy dữ liệu Subtotal
    getSubtotal() {
        return this.product.price * this.quantity;
    }

    // Đọc và lấy dữ liệu FormattedSubtotal
    getFormattedSubtotal() {
        return new Intl.NumberFormat('vi-VN').format(this.getSubtotal()) + ' đồng';
    }

    // Thực thi xử lý cho hàm increment
    increment(amount = 1) {
        if (this.product.stock > 0 && this.quantity + amount > this.product.stock) {
            this.quantity = this.product.stock;
            return false;
        }
        this.quantity += amount;
        return true;
    }

    // Thực thi xử lý cho hàm decrement
    decrement(amount = 1) {
        this.quantity = Math.max(1, this.quantity - amount);
        return true;
    }
}

class Cart {
    // Khởi tạo trạng thái mặc định và nạp cấu hình ban đầu
    constructor() {
        this.items = [];
        this.couponCode = '';
        this.discountAmount = 0;
    }

    /* ── Nhóm 1: Thêm & Xóa Phần Tử (push, unshift, pop, shift) ── */

    addItem(product, quantity = 1, tension, stringType) {
        if (!product || !product.id) return false;
        const existing = this.items.find(item => item.product.id === Number(product.id));
        if (existing) {
            return existing.increment(quantity);
        }
        this.items.push(new CartItem(product, quantity, tension, stringType));
        return true;
    }

    // Thêm mới Product
    addProduct(product, qty = 1) {
        if (!product || !product.name || qty <= 0) return false;
        const found = this.items.find(item => item.product.name === product.name);
        if (found) {
            found.quantity += qty;
        } else {
            this.items.push(new CartItem(product, qty));
        }
        return true;
    }

    // Thực thi xử lý cho hàm unshiftProduct
    unshiftProduct(product, qty = 1) {
        if (!product || !product.name || qty <= 0) return false;
        const found = this.items.find(item => item.product.name === product.name);
        if (found) {
            found.quantity += qty;
        } else {
            this.items.unshift(new CartItem(product, qty));
        }
        return true;
    }

    // Thực thi xử lý cho hàm popProduct
    popProduct() {
        return this.items.pop() || null;
    }

    // Thực thi xử lý cho hàm shiftProduct
    shiftProduct() {
        return this.items.shift() || null;
    }

    /* ── Nhóm 2: Tìm kiếm & Lọc (find, filter, some, every) ── */

    findProductByName(name) {
        if (!name) return null;
        return this.items.find(item => item.product.name.toLowerCase() === String(name).toLowerCase()) || null;
    }

    // Lọc và tìm kiếm ItemById
    findItemById(productId) {
        return this.items.find(item => item.product.id === Number(productId)) || null;
    }

    // Xóa hoặc làm mới Product
    removeProduct(productName) {
        if (!productName) return false;
        const initialLen = this.items.length;
        this.items = this.items.filter(item => item.product.name !== productName);
        return this.items.length < initialLen;
    }

    // Xóa hoặc làm mới Item
    removeItem(productId) {
        const initialLen = this.items.length;
        this.items = this.items.filter(item => item.product.id !== Number(productId));
        return this.items.length < initialLen;
    }

    // Cập nhật và đồng bộ ProductQuantity
    updateProductQuantity(productName, qty) {
        const found = this.items.find(item => item.product.name === productName);
        if (!found) return false;
        if (qty <= 0) {
            return this.removeProduct(productName);
        }
        found.quantity = qty;
        return true;
    }

    // Cập nhật và đồng bộ Quantity
    updateQuantity(productId, newQty) {
        const item = this.findItemById(productId);
        if (!item) return false;
        if (newQty <= 0) {
            return this.removeItem(productId);
        }
        item.quantity = newQty;
        return true;
    }

    // Kiểm tra tính hợp lệ của AllInStock
    checkAllInStock() {
        if (this.items.length === 0) return true;
        return this.items.every(item => item.product.isInStock ? item.product.isInStock() : item.product.stock >= item.quantity);
    }

    // Thực thi xử lý cho hàm hasOverpricedItems
    hasOverpricedItems(priceThreshold = 5000000) {
        return this.items.some(item => item.product.price > priceThreshold);
    }

    /* ── Nhóm 3: Duyệt, Chuyển Đổi & Tính Toán (forEach, map, reduce, sort) ── */

    applyDiscountToAll(discountPercent = 10) {
        const rate = Math.max(0, Math.min(100, discountPercent)) / 100;
        this.items.forEach(item => {
            item.product.price = Math.round(item.product.price * (1 - rate));
        });
    }

    // Đọc và lấy dữ liệu ProductList
    getProductList() {
        return this.items.map(item => {
            const formattedPrice = new Intl.NumberFormat('vi-VN').format(item.product.price);
            const formattedSubtotal = new Intl.NumberFormat('vi-VN').format(item.getSubtotal());
            return `${item.product.name} - ${formattedPrice} đồng x ${item.quantity} = ${formattedSubtotal} đồng`;
        });
    }

    // Đọc và lấy dữ liệu Total
    getTotal() {
        return this.items.reduce((total, item) => total + item.product.price * item.quantity, 0);
    }

    // Đọc và lấy dữ liệu Subtotal
    getSubtotal() {
        return this.getTotal();
    }

    // Đọc và lấy dữ liệu TotalCount
    getTotalCount() {
        return this.items.reduce((sum, item) => sum + item.quantity, 0);
    }

    // Đọc và lấy dữ liệu TotalAmount
    getTotalAmount() {
        const subtotal = this.getSubtotal();
        return Math.max(0, subtotal - this.discountAmount);
    }

    // Đọc và lấy dữ liệu FormattedTotal
    getFormattedTotal() {
        return new Intl.NumberFormat('vi-VN').format(this.getTotalAmount()) + ' đồng';
    }

    // Thực thi xử lý cho hàm sortByPrice
    sortByPrice(ascending = true) {
        return this.items.sort((a, b) => ascending ? a.product.price - b.product.price : b.product.price - a.product.price);
    }

    // Thực thi xử lý cho hàm sortByQuantity
    sortByQuantity(ascending = false) {
        return this.items.sort((a, b) => ascending ? a.quantity - b.quantity : b.quantity - a.quantity);
    }

    // Xóa hoặc làm mới dữ liệu
    clear() {
        this.items = [];
        this.couponCode = '';
        this.discountAmount = 0;
    }
}

class Customer {
    constructor({
        id = 0,
        fullName = '',
        email = '',
        phone = '',
        address = '',
        cccd = '',
        taxCode = '',
        membershipTier = 'Standard',
        totalPoints = 0
    } = {}) {
        this.id = Number(id);
        this.fullName = String(fullName).trim();
        this.email = String(email).trim();
        this.phone = String(phone).trim();
        this.address = String(address).trim();
        this.cccd = String(cccd).trim();
        this.taxCode = String(taxCode).trim() || this.cccd;
        this.membershipTier = String(membershipTier).trim();
        this.totalPoints = Math.max(0, Number(totalPoints) || 0);
    }
}

class Order {
    constructor({
        id = 0,
        customer = null,
        items = [],
        shippingFee = 0,
        discountAmount = 0,
        paymentMethod = 'COD',
        status = 'CHO_XAC_NHAN',
        createdAt = new Date()
    } = {}) {
        this.id = Number(id);
        this.customer = customer instanceof Customer ? customer : new Customer(customer || {});
        this.items = Array.isArray(items) ? items.map(it => it instanceof CartItem ? it : new CartItem(it.product || it, it.quantity || it.qty || 1)) : [];
        this.shippingFee = Math.max(0, Number(shippingFee) || 0);
        this.discountAmount = Math.max(0, Number(discountAmount) || 0);
        this.paymentMethod = String(paymentMethod);
        this.status = String(status);
        this.createdAt = createdAt instanceof Date ? createdAt : new Date(createdAt);
    }

    // Đọc và lấy dữ liệu Subtotal
    getSubtotal() {
        return this.items.reduce((sum, item) => sum + item.getSubtotal(), 0);
    }

    // Đọc và lấy dữ liệu GrandTotal
    getGrandTotal() {
        return Math.max(0, this.getSubtotal() + this.shippingFee - this.discountAmount);
    }

    // Đọc và lấy dữ liệu FormattedTotal
    getFormattedTotal() {
        return new Intl.NumberFormat('vi-VN').format(this.getGrandTotal()) + ' đồng';
    }
}

class WarrantyRecord {
    constructor({
        serialNumber = '',
        productName = '',
        customerPhone = '',
        purchaseDate = new Date(),
        warrantyMonths = 12,
        status = 'ACTIVE'
    } = {}) {
        this.serialNumber = String(serialNumber).trim().toUpperCase();
        this.productName = String(productName).trim();
        this.customerPhone = String(customerPhone).trim();
        this.purchaseDate = purchaseDate instanceof Date ? purchaseDate : new Date(purchaseDate);
        this.warrantyMonths = Number(warrantyMonths) || 12;
        this.status = String(status);
    }

    // Đọc và lấy dữ liệu ExpiryDate
    getExpiryDate() {
        const exp = new Date(this.purchaseDate.getTime());
        exp.setMonth(exp.getMonth() + this.warrantyMonths);
        return exp;
    }

    // Đọc và lấy dữ liệu RemainingDays
    getRemainingDays() {
        const now = new Date();
        const expiry = this.getExpiryDate();
        return Math.ceil((expiry - now) / (1000 * 60 * 60 * 24));
    }

    // Kiểm tra tính hợp lệ của Valid
    isValid() {
        return this.getRemainingDays() > 0 && this.status === 'ACTIVE';
    }
}

class FilterCriteria {
    constructor({
        category = 0,
        brand = '',
        minPrice = 200000,
        maxPrice = 6000000,
        racketType = '',
        keyword = '',
        sortBy = 'newest'
    } = {}) {
        this.category = Number(category);
        this.brand = String(brand).trim();
        this.minPrice = Number(minPrice);
        this.maxPrice = Number(maxPrice);
        this.racketType = String(racketType).trim();
        this.keyword = String(keyword).trim().toLowerCase();
        this.sortBy = String(sortBy);
    }

    // Thực thi xử lý cho hàm matches
    matches(product) {
        if (!(product instanceof Product)) product = new Product(product);

        if (this.brand && product.brand && !product.brand.toLowerCase().includes(this.brand.toLowerCase())) {
            return false;
        }
        if (this.racketType && product.racketType && !product.racketType.toLowerCase().includes(this.racketType.toLowerCase())) {
            return false;
        }
        if (product.price < this.minPrice || product.price > this.maxPrice) {
            return false;
        }
        if (this.keyword && !product.name.toLowerCase().includes(this.keyword)) {
            return false;
        }
        return true;
    }
}

class ChatMessage {
    constructor({
        sender = 'ai',
        text = '',
        timestamp = new Date(),
        actionUrl = null,
        actionLabel = null,
        suggestions = []
    } = {}) {
        this.sender = sender;
        this.text = text;
        this.timestamp = timestamp instanceof Date ? timestamp : new Date(timestamp);
        this.actionUrl = actionUrl;
        this.actionLabel = actionLabel;
        this.suggestions = Array.isArray(suggestions) ? suggestions : [];
    }

    // Đọc và lấy dữ liệu TimeFormatted
    getTimeFormatted() {
        return this.timestamp.toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' });
    }
}

const SmashModels = {
    Product,
    CartItem,
    Cart,
    Customer,
    Order,
    WarrantyRecord,
    FilterCriteria,
    ChatMessage
};

    return { Product, CartItem, Cart, Customer, Order, WarrantyRecord, FilterCriteria, ChatMessage, default: SmashModels };
});
