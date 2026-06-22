import { Link, useLocation } from 'react-router-dom';
import { X, BookOpen, Award, User, BarChart3, Bookmark, FileText, Home, LogOut } from 'lucide-react';
import { useAuthStore } from '@/store/authStore';
import { useUIStore } from '@/store/uiStore';
import { useAuth } from '@/hooks/useAuth';

const navItems = [
  { to: '/', icon: Home, label: 'Home' },
  { to: '/courses', icon: BookOpen, label: 'Courses' },
  { to: '/projects', icon: Award, label: 'Projects' },
  { to: '/progress', icon: BarChart3, label: 'Progress' },
  { to: '/bookmarks', icon: Bookmark, label: 'Bookmarks' },
  { to: '/notes', icon: FileText, label: 'Notes' },
];

export function Sidebar() {
  const { isAuthenticated } = useAuthStore();
  const { sidebarOpen, setSidebarOpen } = useUIStore();
  const { logout } = useAuth();
  const location = useLocation();

  return (
    <>
      {sidebarOpen && (
        <div className="fixed inset-0 bg-black/50 z-40 lg:hidden" onClick={() => setSidebarOpen(false)} />
      )}
      <aside className={`fixed top-0 left-0 z-50 h-full w-72 bg-white dark:bg-slate-800 border-r border-slate-200 dark:border-slate-700 transform transition-transform duration-200 lg:translate-x-0 lg:static lg:z-auto ${sidebarOpen ? 'translate-x-0' : '-translate-x-full'}`}>
        <div className="flex items-center justify-between p-4 border-b border-slate-200 dark:border-slate-700">
          <Link to="/" className="flex items-center gap-2" onClick={() => setSidebarOpen(false)}>
            <div className="h-8 w-8 rounded-lg bg-csharp-600 flex items-center justify-center">
              <span className="text-white font-bold text-sm">C#</span>
            </div>
            <span className="font-bold text-lg">C# Pro</span>
          </Link>
          <button onClick={() => setSidebarOpen(false)} className="lg:hidden btn-ghost p-1">
            <X className="h-5 w-5" />
          </button>
        </div>
        <nav className="p-4 space-y-1">
          {navItems.map((item) => (
            <Link
              key={item.to}
              to={item.to}
              onClick={() => setSidebarOpen(false)}
              className={`flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-colors ${
                location.pathname === item.to
                  ? 'bg-primary-50 dark:bg-primary-900/30 text-primary-700 dark:text-primary-400'
                  : 'text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-700'
              }`}
            >
              <item.icon className="h-5 w-5" />
              {item.label}
            </Link>
          ))}
        </nav>
        <div className="absolute bottom-0 left-0 right-0 p-4 border-t border-slate-200 dark:border-slate-700">
          {isAuthenticated ? (
            <div className="space-y-2">
              <Link to="/profile" onClick={() => setSidebarOpen(false)} className="flex items-center gap-3 btn-ghost w-full justify-start">
                <User className="h-5 w-5" />
                Profile
              </Link>
              <button onClick={logout} className="flex items-center gap-3 btn-ghost w-full justify-start text-red-500 hover:text-red-600">
                <LogOut className="h-5 w-5" />
                Sign Out
              </button>
            </div>
          ) : (
            <Link to="/login" className="btn-primary w-full justify-center" onClick={() => setSidebarOpen(false)}>
              Sign In
            </Link>
          )}
        </div>
      </aside>
    </>
  );
}
