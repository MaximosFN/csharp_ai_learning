import { Link, useNavigate } from 'react-router-dom';
import { Menu, Search, BookOpen, Moon, Sun, User, LogOut, Award } from 'lucide-react';
import { useAuthStore } from '@/store/authStore';
import { useUIStore } from '@/store/uiStore';
import { useState } from 'react';

export function Navbar() {
  const { user, isAuthenticated } = useAuthStore();
  const { darkMode, toggleDarkMode, setSidebarOpen } = useUIStore();
  const navigate = useNavigate();
  const [searchOpen, setSearchOpen] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      navigate(`/search?q=${encodeURIComponent(searchQuery)}`);
      setSearchOpen(false);
      setSearchQuery('');
    }
  };

  return (
    <nav className="sticky top-0 z-50 bg-white/80 dark:bg-slate-900/80 backdrop-blur-lg border-b border-slate-200 dark:border-slate-700">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          <div className="flex items-center gap-4">
            <button onClick={() => setSidebarOpen(true)} className="lg:hidden btn-ghost p-2">
              <Menu className="h-5 w-5" />
            </button>
            <Link to="/" className="flex items-center gap-2">
              <div className="h-8 w-8 rounded-lg bg-csharp-600 flex items-center justify-center">
                <span className="text-white font-bold text-sm">C#</span>
              </div>
              <span className="font-bold text-xl hidden sm:block bg-gradient-to-r from-csharp-600 to-primary-600 bg-clip-text text-transparent">
                C# Pro
              </span>
            </Link>
          </div>

          <div className="hidden md:flex items-center gap-1">
            <Link to="/courses" className="btn-ghost">
              <BookOpen className="h-4 w-4" />
              Courses
            </Link>
            <Link to="/projects" className="btn-ghost">
              <Award className="h-4 w-4" />
              Projects
            </Link>
          </div>

          <div className="flex items-center gap-2">
            {searchOpen ? (
              <form onSubmit={handleSearch} className="flex items-center">
                <input
                  type="text"
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  placeholder="Search courses, lessons..."
                  className="input-field w-64 text-sm"
                  autoFocus
                  onBlur={() => !searchQuery && setSearchOpen(false)}
                />
              </form>
            ) : (
              <button onClick={() => setSearchOpen(true)} className="btn-ghost p-2">
                <Search className="h-5 w-5" />
              </button>
            )}
            <button onClick={toggleDarkMode} className="btn-ghost p-2">
              {darkMode ? <Sun className="h-5 w-5" /> : <Moon className="h-5 w-5" />}
            </button>
            {isAuthenticated ? (
              <div className="flex items-center gap-3">
                <Link to="/profile" className="flex items-center gap-2 btn-ghost">
                  <div className="h-7 w-7 rounded-full bg-primary-100 dark:bg-primary-900 flex items-center justify-center">
                    <User className="h-4 w-4 text-primary-600" />
                  </div>
                  <span className="hidden sm:block text-sm font-medium">{user?.username}</span>
                </Link>
              </div>
            ) : (
              <Link to="/login" className="btn-primary text-sm">
                Sign In
              </Link>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
}
