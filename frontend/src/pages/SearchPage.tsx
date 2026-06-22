import { useState, useEffect } from 'react';
import { useSearchParams, Link } from 'react-router-dom';
import { Search, BookOpen, Award, ChevronRight } from 'lucide-react';
import { useSearch } from '@/hooks/useCourses';

export function SearchPage() {
  const [searchParams, setSearchParams] = useSearchParams();
  const query = searchParams.get('q') || '';
  const [input, setInput] = useState(query);
  const { data, isLoading } = useSearch(query);

  useEffect(() => {
    setInput(query);
  }, [query]);

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    if (input.trim()) {
      setSearchParams({ q: input.trim() });
    }
  };

  const hasResults = data && (data.courses?.length || data.lessons?.length || data.projects?.length);

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <h1 className="text-3xl font-bold text-slate-900 dark:text-white mb-6">Search</h1>

      <form onSubmit={handleSearch} className="relative mb-8">
        <Search className="absolute left-4 top-1/2 -translate-y-1/2 h-5 w-5 text-slate-400" />
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Search courses, lessons, projects..."
          className="input-field pl-12 py-3 text-lg"
          autoFocus
        />
      </form>

      {!query && (
        <div className="text-center py-16 text-slate-500">
          <Search className="h-12 w-12 mx-auto mb-4 text-slate-300" />
          <p>Type something to search</p>
        </div>
      )}

      {isLoading && (
        <div className="text-center py-8">
          <div className="h-8 w-8 animate-spin rounded-full border-4 border-slate-200 border-t-primary-600 mx-auto" />
        </div>
      )}

      {query && !isLoading && !hasResults && (
        <div className="text-center py-16 text-slate-500">
          <p className="text-lg font-medium text-slate-700 dark:text-slate-300">No results found</p>
          <p className="text-sm mt-1">Try different keywords</p>
        </div>
      )}

      {data?.courses && data.courses.length > 0 && (
        <div className="mb-8">
          <h2 className="text-xl font-bold text-slate-900 dark:text-white mb-4 flex items-center gap-2">
            <BookOpen className="h-5 w-5" /> Courses
          </h2>
          <div className="space-y-2">
            {data.courses.map((course) => (
              <Link key={course.id} to={`/courses/${course.slug}`} className="card-hover p-4 flex items-center justify-between">
                <div className="flex items-center gap-3">
                  <span className="text-2xl">{course.icon}</span>
                  <div>
                    <p className="font-medium text-slate-900 dark:text-white">{course.title}</p>
                    <p className="text-sm text-slate-500">{course.short_description}</p>
                  </div>
                </div>
                <ChevronRight className="h-5 w-5 text-slate-400" />
              </Link>
            ))}
          </div>
        </div>
      )}

      {data?.lessons && data.lessons.length > 0 && (
        <div className="mb-8">
          <h2 className="text-xl font-bold text-slate-900 dark:text-white mb-4">Lessons</h2>
          <div className="space-y-2">
            {data.lessons.map((lesson) => (
              <div key={lesson.id} className="card-hover p-4 flex items-center justify-between">
                <div>
                  <p className="font-medium text-slate-900 dark:text-white">{lesson.title}</p>
                  <p className="text-sm text-slate-500">{lesson.estimated_minutes} min · +{lesson.xp_reward} XP</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {data?.projects && data.projects.length > 0 && (
        <div>
          <h2 className="text-xl font-bold text-slate-900 dark:text-white mb-4 flex items-center gap-2">
            <Award className="h-5 w-5" /> Projects
          </h2>
          <div className="space-y-2">
            {data.projects.map((proj) => (
              <Link key={proj.id} to={`/projects/${proj.slug}`} className="card-hover p-4 flex items-center justify-between">
                <div className="flex items-center gap-3">
                  <span className="text-2xl">{proj.icon}</span>
                  <div>
                    <p className="font-medium text-slate-900 dark:text-white">{proj.title}</p>
                    <p className="text-sm text-slate-500">{proj.short_description}</p>
                  </div>
                </div>
                <ChevronRight className="h-5 w-5 text-slate-400" />
              </Link>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
