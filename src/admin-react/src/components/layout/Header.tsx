import React, { useEffect, useState } from 'react';
import { useLocation } from 'react-router-dom';
import { Menu, Sun, Moon, Bell, Search, X, CheckCircle2, ShoppingCart, Package, AlertTriangle } from 'lucide-react';
import { useUIStore } from '../../store/useUIStore';
import { cn } from '../../lib/utils';

interface RealNotificationItem {
  id: number;
  type: string;
  title: string;
  content: string;
  link?: string;
  read: boolean;
  time: string;
}

const ROUTE_TITLES: Record<string, string> = {
  '/dashboard': 'Dashboard',
  '/products': 'Quản lý Sản phẩm',
  '/categories': 'Quản lý Danh mục',
  '/orders': 'Quản lý Đơn hàng',
  '/customers': 'Quản lý Khách hàng',
  '/analytics': 'Báo cáo & Thống kê',
  '/messages': 'Tin nhắn',
  '/settings': 'Cài đặt hệ thống',
};

function resolveContextBase(): string {
  const path = window.location.pathname || '';
  return path.startsWith('/shop') ? '/shop' : '';
}

export function Header() {
  const location = useLocation();
  const { theme, setTheme, setMobileSidebar, sidebarCollapsed } = useUIStore();
  const [notifOpen, setNotifOpen] = useState(false);
  const [searchOpen, setSearchOpen] = useState(false);
  const [notifications, setNotifications] = useState<RealNotificationItem[]>([]);
  const [unreadCount, setUnreadCount] = useState(0);
  const [csrfToken, setCsrfToken] = useState('');

  const title = ROUTE_TITLES[location.pathname] ?? 'Admin';
  const basePath = resolveContextBase();

  const loadNotifications = async () => {
    try {
      const res = await fetch(`${basePath}/notifications?action=recent&limit=8`, {
        headers: { 'X-Requested-With': 'XMLHttpRequest', Accept: 'application/json' },
        credentials: 'same-origin',
      });
      if (!res.ok) return;
      const payload = await res.json();
      if (payload?.success && payload?.data) {
        setNotifications(Array.isArray(payload.data.items) ? payload.data.items : []);
        setUnreadCount(typeof payload.data.unreadCount === 'number' ? payload.data.unreadCount : 0);
        if (payload.data.csrfToken) setCsrfToken(payload.data.csrfToken);
      }
    } catch {
      // Keep current state cleanly if backend is offline
    }
  };

  useEffect(() => {
    loadNotifications();
    const timer = window.setInterval(loadNotifications, 30000);
    return () => window.clearInterval(timer);
  }, []);

  const markNotificationRead = async (id: number, link?: string) => {
    try {
      const body = new URLSearchParams({ action: 'read', id: String(id), csrfToken });
      await fetch(`${basePath}/notifications`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8',
          'X-Requested-With': 'XMLHttpRequest',
          'X-CSRF-TOKEN': csrfToken,
        },
        body: body.toString(),
        credentials: 'same-origin',
      });
      await loadNotifications();
    } catch {
      // ignore
    }
    if (link) {
      window.location.href = link.startsWith('/') && !link.startsWith(basePath || '/__none__') ? `${basePath}${link}` : link;
    }
  };

  const renderIcon = (type: string) => {
    const t = (type || '').toUpperCase();
    if (t === 'ORDER') return <ShoppingCart size={14} />;
    if (t === 'PAYMENT') return <CheckCircle2 size={14} />;
    if (t === 'WARRANTY' || t === 'ADMIN_ALERT') return <AlertTriangle size={14} />;
    return <Package size={14} />;
  };

  return (
    <header className={cn(
      'fixed top-0 right-0 z-30 flex items-center gap-3 h-16 px-4 md:px-6',
      'bg-white/80 dark:bg-slate-900/80 backdrop-blur-md',
      'border-b border-slate-200 dark:border-slate-800',
      'transition-all duration-300',
      sidebarCollapsed ? 'left-[72px]' : 'left-[260px]',
      'max-lg:left-0'
    )}>
      {/* Mobile menu button */}
      <button
        className="lg:hidden btn-ghost p-2"
        onClick={() => setMobileSidebar(true)}
        aria-label="Mở menu"
      >
        <Menu size={20} />
      </button>

      {/* Title */}
      <div className="flex-1">
        <h1 className="text-base font-semibold text-slate-900 dark:text-white">{title}</h1>
      </div>

      {/* Search toggle */}
      {searchOpen ? (
        <div className="flex items-center gap-2 flex-1 max-w-xs animate-in">
          <Search size={16} className="text-slate-400 flex-shrink-0" />
          <input autoFocus className="input py-1.5 text-sm" placeholder="Tìm kiếm nhanh…" />
          <button onClick={() => setSearchOpen(false)} className="btn-ghost p-1">
            <X size={16} />
          </button>
        </div>
      ) : (
        <button
          onClick={() => setSearchOpen(true)}
          className="btn-ghost p-2 hidden sm:flex"
          aria-label="Tìm kiếm"
        >
          <Search size={18} />
        </button>
      )}

      {/* Theme toggle */}
      <button
        onClick={() => setTheme(theme === 'light' ? 'dark' : 'light')}
        className="btn-ghost p-2"
        aria-label="Đổi giao diện"
      >
        {theme === 'dark' ? <Sun size={18} /> : <Moon size={18} />}
      </button>

      {/* Notifications */}
      <div className="relative">
        <button
          onClick={() => {
            const next = !notifOpen;
            setNotifOpen(next);
            if (next) loadNotifications();
          }}
          className="btn-ghost p-2 relative"
          aria-label={`${unreadCount} thông báo chưa đọc`}
        >
          <Bell size={18} />
          {unreadCount > 0 && (
            <span className="absolute top-1 right-1 w-4 h-4 bg-red-500 text-white text-[9px] font-bold rounded-full flex items-center justify-center">
              {unreadCount}
            </span>
          )}
        </button>

        {notifOpen && (
          <>
            <div className="fixed inset-0 z-10" onClick={() => setNotifOpen(false)} />
            <div className="absolute right-0 top-full mt-2 w-80 card shadow-modal z-20 animate-in overflow-hidden">
              <div className="flex items-center justify-between px-4 py-3 border-b border-slate-100 dark:border-slate-800">
                <span className="text-sm font-semibold text-slate-900 dark:text-white">Thông báo (CSDL)</span>
                {unreadCount > 0 && <span className="badge bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400">{unreadCount} mới</span>}
              </div>
              <div className="max-h-80 overflow-y-auto">
                {notifications.length === 0 ? (
                  <div className="px-4 py-6 text-center text-xs text-slate-400">
                    Hộp thư trống — chưa có thông báo nào trong CSDL
                  </div>
                ) : notifications.map((n) => (
                  <div
                    key={n.id}
                    onClick={() => markNotificationRead(n.id, n.link)}
                    className={cn(
                      'flex items-start gap-3 px-4 py-3 border-b last:border-0 border-slate-100 dark:border-slate-800 cursor-pointer hover:bg-slate-50 dark:hover:bg-slate-800/50',
                      !n.read && 'bg-brand-50 dark:bg-brand-900/10'
                    )}
                  >
                    <div className={cn('w-8 h-8 rounded-lg flex items-center justify-center flex-shrink-0 mt-0.5',
                      n.type === 'ORDER' ? 'bg-blue-100 dark:bg-blue-900/30 text-blue-600' :
                      n.type === 'PAYMENT' ? 'bg-green-100 dark:bg-green-900/30 text-green-600' :
                      n.type === 'ADMIN_ALERT' ? 'bg-orange-100 dark:bg-orange-900/30 text-orange-600' :
                      'bg-slate-100 dark:bg-slate-800 text-slate-500'
                    )}>
                      {renderIcon(n.type)}
                    </div>
                    <div className="min-w-0 flex-1">
                      <p className="text-xs font-semibold text-slate-900 dark:text-white leading-tight">{n.title}</p>
                      <p className="text-xs text-slate-500 dark:text-slate-400 mt-0.5 leading-relaxed">{n.content}</p>
                      <p className="text-[10px] text-slate-400 mt-1">{n.time}</p>
                    </div>
                    {!n.read && <div className="w-2 h-2 rounded-full bg-brand-500 flex-shrink-0 mt-1.5" />}
                  </div>
                ))}
              </div>
              <div className="px-4 py-2 border-t border-slate-100 dark:border-slate-800 text-center">
                <a href={`${basePath}/admin/notifications`} className="text-xs font-semibold text-brand-600 hover:underline">
                  Mở Hộp Thư Thông Báo Quản Trị
                </a>
              </div>
            </div>
          </>
        )}
      </div>

      {/* User avatar */}
      <div className="flex items-center gap-2 pl-2 border-l border-slate-200 dark:border-slate-700">
        <div className="w-8 h-8 rounded-lg bg-brand-600 flex items-center justify-center text-white font-bold text-sm">
          QT
        </div>
        <div className="hidden md:block">
          <p className="text-xs font-semibold text-slate-900 dark:text-white leading-tight">Quản Trị Viên</p>
          <p className="text-[10px] text-brand-600 dark:text-brand-400">Admin</p>
        </div>
      </div>
    </header>
  );
}
