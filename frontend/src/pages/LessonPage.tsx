import { useParams, Link } from 'react-router-dom';
import { ArrowLeft, CheckCircle, Clock, Zap, AlertCircle, Lightbulb, Code2, ChevronLeft, ChevronRight } from 'lucide-react';
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter';
import { oneDark } from 'react-syntax-highlighter/dist/esm/styles/prism';
import { useLesson } from '@/hooks/useCourses';
import { useMarkLessonComplete } from '@/hooks/useProgress';
import { PageLoading } from '@/components/common/LoadingSpinner';
import { ErrorState } from '@/components/common/ErrorState';
import { useAuthStore } from '@/store/authStore';
import { useState } from 'react';
import toast from 'react-hot-toast';

export function LessonPage() {
  const { slug, module_slug, course_slug } = useParams<{ slug: string; module_slug: string; course_slug: string }>();
  const { data: lesson, isLoading, error, refetch } = useLesson(course_slug!, module_slug!, slug!);
  const { isAuthenticated } = useAuthStore();
  const markComplete = useMarkLessonComplete();
  const [completed, setCompleted] = useState(false);

  const handleComplete = async () => {
    if (!isAuthenticated) {
      toast.error('Sign in to track progress');
      return;
    }
    try {
      await markComplete.mutateAsync(lesson!.id);
      setCompleted(true);
      toast.success(`Lesson completed! +${lesson?.xp_reward} XP`);
    } catch {
      toast.error('Failed to mark complete');
    }
  };

  if (isLoading) return <PageLoading />;
  if (error) return <ErrorState message="Failed to load lesson" onRetry={refetch} />;
  if (!lesson) return null;

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-6">
        <Link to={`/courses/${course_slug}`} className="inline-flex items-center gap-1 text-sm text-slate-500 hover:text-primary-600 mb-4">
          <ChevronLeft className="h-4 w-4" />
          Back to course
        </Link>
        <div className="flex items-center gap-3 text-sm text-slate-400 mb-2">
          <span className="flex items-center gap-1"><Clock className="h-4 w-4" /> {lesson.estimated_minutes} min</span>
          <span className="flex items-center gap-1"><Zap className="h-4 w-4 text-amber-500" /> {lesson.xp_reward} XP</span>
        </div>
        <h1 className="text-3xl font-bold text-slate-900 dark:text-white">{lesson.title}</h1>
      </div>

      <div className="lesson-content card p-8 mb-8">
        <div dangerouslySetInnerHTML={{ __html: lesson.content }} />

        {lesson.content_diagram && (
          <div className="my-8 p-4 bg-white dark:bg-slate-900 rounded-xl border border-slate-200 dark:border-slate-700">
            <div className="mermaid">{lesson.content_diagram}</div>
          </div>
        )}

        {lesson.code_examples?.length > 0 && (
          <div className="space-y-6 mt-8">
            <h2 className="text-2xl font-bold text-slate-900 dark:text-white">Code Examples</h2>
            {lesson.code_examples.map((example) => (
              <div key={example.id} className="card overflow-hidden">
                <div className="px-4 py-2 bg-slate-50 dark:bg-slate-800 border-b border-slate-200 dark:border-slate-700 flex items-center justify-between">
                  <span className="font-medium text-sm text-slate-700 dark:text-slate-300">{example.title}</span>
                  <span className="text-xs text-slate-400">{example.language}</span>
                </div>
                <SyntaxHighlighter language={example.language} style={oneDark} customStyle={{ margin: 0, borderRadius: 0 }}>
                  {example.code}
                </SyntaxHighlighter>
                {example.output && (
                  <div className="p-4 bg-slate-900 border-t border-slate-700">
                    <span className="text-xs text-slate-400 mb-1 block">Output:</span>
                    <pre className="text-green-400 text-sm font-mono whitespace-pre-wrap">{example.output}</pre>
                  </div>
                )}
                {example.explanation && (
                  <div className="p-4 bg-slate-50 dark:bg-slate-800/50 text-sm text-slate-600 dark:text-slate-400">
                    {example.explanation}
                  </div>
                )}
              </div>
            ))}
          </div>
        )}

        {lesson.common_mistakes?.length > 0 && (
          <div className="mt-8">
            <h2 className="text-2xl font-bold text-slate-900 dark:text-white mb-4 flex items-center gap-2">
              <AlertCircle className="h-6 w-6 text-red-500" />
              Common Mistakes
            </h2>
            <div className="space-y-4">
              {lesson.common_mistakes.map((mistake) => (
                <div key={mistake.id} className="card p-5 border-l-4 border-l-red-500">
                  <h4 className="font-semibold text-red-600 dark:text-red-400 mb-2">{mistake.mistake}</h4>
                  <p className="text-sm text-slate-600 dark:text-slate-400 mb-3">{mistake.explanation}</p>
                  {mistake.correct_code && (
                    <SyntaxHighlighter language="csharp" style={oneDark} customStyle={{ borderRadius: '0.5rem' }}>
                      {mistake.correct_code}
                    </SyntaxHighlighter>
                  )}
                </div>
              ))}
            </div>
          </div>
        )}

        {lesson.exercises?.length > 0 && (
          <div className="mt-8">
            <h2 className="text-2xl font-bold text-slate-900 dark:text-white mb-4 flex items-center gap-2">
              <Code2 className="h-6 w-6 text-csharp-500" />
              Exercises
            </h2>
            <div className="space-y-6">
              {lesson.exercises.map((exercise) => (
                <div key={exercise.id} className="card p-6">
                  <div className="flex items-start justify-between mb-3">
                    <div>
                      <h3 className="font-semibold text-slate-900 dark:text-white">{exercise.title}</h3>
                      <span className={`inline-block mt-1 text-xs font-medium px-2 py-0.5 rounded-full ${
                        exercise.difficulty === 'easy' ? 'bg-green-100 text-green-700 dark:bg-green-900/30 dark:text-green-400' :
                        exercise.difficulty === 'medium' ? 'bg-yellow-100 text-yellow-700 dark:bg-yellow-900/30 dark:text-yellow-400' :
                        'bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400'
                      }`}>
                        {exercise.difficulty}
                      </span>
                    </div>
                  </div>
                  <p className="text-sm text-slate-600 dark:text-slate-400 mb-4">{exercise.description}</p>
                  {exercise.starter_code && (
                    <SyntaxHighlighter language="csharp" style={oneDark} customStyle={{ borderRadius: '0.5rem' }}>
                      {exercise.starter_code}
                    </SyntaxHighlighter>
                  )}
                  {exercise.hint && (
                    <div className="mt-3 p-3 bg-amber-50 dark:bg-amber-900/20 rounded-lg border border-amber-200 dark:border-amber-800">
                      <div className="flex items-start gap-2">
                        <Lightbulb className="h-4 w-4 text-amber-500 mt-0.5" />
                        <p className="text-sm text-amber-700 dark:text-amber-400">{exercise.hint}</p>
                      </div>
                    </div>
                  )}
                  {exercise.solution_code && (
                    <details className="mt-4">
                      <summary className="text-sm text-primary-600 cursor-pointer hover:text-primary-700 font-medium">Show Solution</summary>
                      <div className="mt-2">
                        <SyntaxHighlighter language="csharp" style={oneDark} customStyle={{ borderRadius: '0.5rem' }}>
                          {exercise.solution_code}
                        </SyntaxHighlighter>
                      </div>
                    </details>
                  )}
                </div>
              ))}
            </div>
          </div>
        )}
      </div>

      <div className="flex items-center justify-between">
        <div />
        <button
          onClick={handleComplete}
          disabled={completed || markComplete.isPending}
          className="btn-primary disabled:bg-green-600"
        >
          {completed ? (
            <><CheckCircle className="h-5 w-5" /> Completed</>
          ) : (
            <><CheckCircle className="h-5 w-5" /> Mark as Complete (+{lesson.xp_reward} XP)</>
          )}
        </button>
      </div>
    </div>
  );
}
