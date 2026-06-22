import { useParams, Link } from 'react-router-dom';
import { Clock, ChevronRight, CheckCircle, PlayCircle, FileQuestion, Code2 } from 'lucide-react';
import { useCourse } from '@/hooks/useCourses';
import { DifficultyBadge } from '@/components/common/DifficultyBadge';
import { PageLoading } from '@/components/common/LoadingSpinner';
import { ErrorState } from '@/components/common/ErrorState';

export function CourseDetailPage() {
  const { slug } = useParams<{ slug: string }>();
  const { data: course, isLoading, error, refetch } = useCourse(slug!);

  if (isLoading) return <PageLoading />;
  if (error) return <ErrorState message="Failed to load course" onRetry={refetch} />;
  if (!course) return null;

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="card p-8 mb-8">
        <div className="flex items-start gap-4">
          <div className="text-4xl">{course.icon}</div>
          <div className="flex-1">
            <div className="flex items-center gap-3 mb-2">
              <DifficultyBadge difficulty={course.difficulty} />
              <span className="text-sm text-slate-400">~{course.estimated_hours} hours</span>
            </div>
            <h1 className="text-3xl font-bold text-slate-900 dark:text-white mb-2">{course.title}</h1>
            <p className="text-slate-600 dark:text-slate-300 mb-4">{course.description}</p>
            <div className="flex items-center gap-6 text-sm text-slate-500 dark:text-slate-400">
              <span className="flex items-center gap-1"><PlayCircle className="h-4 w-4" /> {course.module_count} modules</span>
              <span className="flex items-center gap-1"><Code2 className="h-4 w-4" /> {course.lesson_count} lessons</span>
            </div>
          </div>
        </div>
      </div>

      <h2 className="text-2xl font-bold text-slate-900 dark:text-white mb-6">Course Content</h2>
      <div className="space-y-4">
        {course.modules.map((mod, modIdx) => (
          <div key={mod.id} className="card overflow-hidden">
            <div className="p-5 bg-slate-50 dark:bg-slate-800/50 border-b border-slate-200 dark:border-slate-700">
              <div className="flex items-center justify-between">
                <div>
                  <span className="text-sm text-slate-400 font-medium">Module {modIdx + 1}</span>
                  <h3 className="font-semibold text-lg text-slate-900 dark:text-white">{mod.title}</h3>
                </div>
                <div className="flex items-center gap-3 text-sm text-slate-400">
                  <span className="flex items-center gap-1"><Clock className="h-4 w-4" /> {mod.estimated_minutes}min</span>
                  <span>{mod.lesson_count} lessons</span>
                </div>
              </div>
              <p className="text-sm text-slate-500 dark:text-slate-400 mt-1">{mod.description}</p>
            </div>
            <div className="divide-y divide-slate-100 dark:divide-slate-700">
              {mod.lessons.map((lesson) => (
                <Link
                  key={lesson.id}
                  to={`/courses/${course.slug}/${mod.slug}/${lesson.slug}`}
                  className="flex items-center justify-between p-4 hover:bg-slate-50 dark:hover:bg-slate-800/30 transition-colors group"
                >
                  <div className="flex items-center gap-3">
                    <PlayCircle className="h-5 w-5 text-slate-300 group-hover:text-primary-500 transition-colors" />
                    <span className="text-sm font-medium text-slate-700 dark:text-slate-300 group-hover:text-primary-600 dark:group-hover:text-primary-400">
                      {lesson.title}
                    </span>
                  </div>
                  <div className="flex items-center gap-3 text-xs text-slate-400">
                    <span>{lesson.estimated_minutes}min</span>
                    <span className="badge bg-csharp-100 dark:bg-csharp-900/30 text-csharp-700 dark:text-csharp-400">
                      +{lesson.xp_reward} XP
                    </span>
                    <ChevronRight className="h-4 w-4" />
                  </div>
                </Link>
              ))}
              {mod.quizzes?.map((quiz) => (
                <div key={quiz.id} className="flex items-center justify-between p-4 bg-amber-50/50 dark:bg-amber-900/10">
                  <div className="flex items-center gap-3">
                    <FileQuestion className="h-5 w-5 text-amber-500" />
                    <span className="text-sm font-medium text-slate-700 dark:text-slate-300">Quiz: {quiz.title}</span>
                  </div>
                  <div className="flex items-center gap-3 text-xs text-slate-400">
                    <span>{quiz.question_count} questions</span>
                    <span className="badge bg-amber-100 dark:bg-amber-900/30 text-amber-700 dark:text-amber-400">
                      +{quiz.xp_reward} XP
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
