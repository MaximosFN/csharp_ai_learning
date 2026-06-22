import { useState } from 'react';
import { Link } from 'react-router-dom';
import { Search, Filter } from 'lucide-react';
import { useCourses } from '@/hooks/useCourses';
import { DifficultyBadge } from '@/components/common/DifficultyBadge';
import { PageLoading } from '@/components/common/LoadingSpinner';
import { ErrorState } from '@/components/common/ErrorState';

export function CoursesPage() {
  const [search, setSearch] = useState('');
  const [difficulty, setDifficulty] = useState('');
  const { data: courses, isLoading, error, refetch } = useCourses({ search, difficulty });

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-slate-900 dark:text-white mb-2">Courses</h1>
        <p className="text-slate-500 dark:text-slate-400">Structured learning paths for every skill level</p>
      </div>

      <div className="flex flex-col sm:flex-row gap-4 mb-8">
        <div className="relative flex-1">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-5 w-5 text-slate-400" />
          <input
            type="text"
            placeholder="Search courses..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="input-field pl-10"
          />
        </div>
        <select
          value={difficulty}
          onChange={(e) => setDifficulty(e.target.value)}
          className="input-field sm:w-48"
        >
          <option value="">All Levels</option>
          <option value="beginner">Beginner</option>
          <option value="intermediate">Intermediate</option>
          <option value="advanced">Advanced</option>
          <option value="expert">Expert</option>
        </select>
      </div>

      {isLoading ? (
        <PageLoading />
      ) : error ? (
        <ErrorState message="Failed to load courses" onRetry={refetch} />
      ) : !courses?.length ? (
        <div className="text-center py-16">
          <Filter className="h-12 w-12 text-slate-300 mx-auto mb-4" />
          <h3 className="text-lg font-semibold text-slate-700 dark:text-slate-300">No courses found</h3>
          <p className="text-slate-500">Try adjusting your search or filter</p>
        </div>
      ) : (
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {courses.map((course) => (
            <Link key={course.id} to={`/courses/${course.slug}`} className="card-hover p-6 group">
              <div className="text-3xl mb-3">{course.icon}</div>
              <h3 className="font-semibold text-lg text-slate-900 dark:text-white mb-2 group-hover:text-primary-600 transition-colors">
                {course.title}
              </h3>
              <p className="text-sm text-slate-500 dark:text-slate-400 mb-4 line-clamp-2">{course.short_description}</p>
              <div className="flex items-center justify-between">
                <DifficultyBadge difficulty={course.difficulty} />
                <div className="flex items-center gap-3 text-sm text-slate-400">
                  <span>{course.module_count} modules</span>
                  <span>{course.lesson_count} lessons</span>
                </div>
              </div>
              <div className="mt-3 text-sm text-slate-400">
                ~{course.estimated_hours} hours
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
