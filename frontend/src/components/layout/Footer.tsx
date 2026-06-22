export function Footer() {
  return (
    <footer className="border-t border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
          <div>
            <h4 className="font-semibold text-sm uppercase tracking-wider text-slate-500 dark:text-slate-400 mb-4">Platform</h4>
            <ul className="space-y-2 text-sm text-slate-600 dark:text-slate-400">
              <li><a href="/courses" className="hover:text-primary-600">Courses</a></li>
              <li><a href="/projects" className="hover:text-primary-600">Projects</a></li>
              <li><a href="/roadmap" className="hover:text-primary-600">Roadmap</a></li>
            </ul>
          </div>
          <div>
            <h4 className="font-semibold text-sm uppercase tracking-wider text-slate-500 dark:text-slate-400 mb-4">Learning</h4>
            <ul className="space-y-2 text-sm text-slate-600 dark:text-slate-400">
              <li><span className="hover:text-primary-600">C# Fundamentals</span></li>
              <li><span className="hover:text-primary-600">Intermediate C#</span></li>
              <li><span className="hover:text-primary-600">Advanced C#</span></li>
            </ul>
          </div>
          <div>
            <h4 className="font-semibold text-sm uppercase tracking-wider text-slate-500 dark:text-slate-400 mb-4">Desktop Dev</h4>
            <ul className="space-y-2 text-sm text-slate-600 dark:text-slate-400">
              <li><span className="hover:text-primary-600">WPF</span></li>
              <li><span className="hover:text-primary-600">WinUI 3</span></li>
              <li><span className="hover:text-primary-600">Avalonia</span></li>
              <li><span className="hover:text-primary-600">MAUI</span></li>
            </ul>
          </div>
          <div>
            <h4 className="font-semibold text-sm uppercase tracking-wider text-slate-500 dark:text-slate-400 mb-4">C# Pro</h4>
            <ul className="space-y-2 text-sm text-slate-600 dark:text-slate-400">
              <li><span className="hover:text-primary-600">About</span></li>
              <li><span className="hover:text-primary-600">GitHub</span></li>
            </ul>
          </div>
        </div>
        <div className="mt-8 pt-8 border-t border-slate-200 dark:border-slate-700 text-center text-sm text-slate-500 dark:text-slate-400">
          <p>C# Pro - Master C# Development. Built with React, Django, and PostgreSQL.</p>
        </div>
      </div>
    </footer>
  );
}
