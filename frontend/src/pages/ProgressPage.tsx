import { useProgressSummary, useQuizHistory, useAchievements } from '@/hooks/useProgress';
import { Trophy, Zap, BookOpen, Award, Flame, Target, BarChart3, Code2 } from 'lucide-react';
import { PageLoading } from '@/components/common/LoadingSpinner';
import { useAuthStore } from '@/store/authStore';
import { Link } from 'react-router-dom';

export function ProgressPage() {
  const { data: summary, isLoading } = useProgressSummary();
  const { data: achievements } = useAchievements();
  const { data: quizHistory } = useQuizHistory();
  const { user } = useAuthStore();

  if (isLoading) return <PageLoading />;
  if (!summary) return null;

  const stats = [
    { label: 'Level', value: summary.current_level, icon: Zap, color: 'text-purple-500', bg: 'bg-purple-100 dark:bg-purple-900/30', max: 50 },
    { label: 'XP', value: summary.total_xp, icon: Trophy, color: 'text-amber-500', bg: 'bg-amber-100 dark:bg-amber-900/30', max: Math.max(summary.total_xp, 100) },
    { label: 'Lessons', value: summary.total_lessons_completed, icon: BookOpen, color: 'text-blue-500', bg: 'bg-blue-100 dark:bg-blue-900/30', max: Math.max(summary.total_lessons_completed, 10) },
    { label: 'Courses', value: summary.total_courses_completed, icon: Code2, color: 'text-green-500', bg: 'bg-green-100 dark:bg-green-900/30', max: Math.max(summary.total_courses_completed, 5) },
    { label: 'Quizzes', value: summary.total_quizzes_passed, icon: Award, color: 'text-rose-500', bg: 'bg-rose-100 dark:bg-rose-900/30', max: Math.max(summary.total_quizzes_passed, 10) },
    { label: 'Streak', value: `${summary.streak_days}d`, icon: Flame, color: 'text-orange-500', bg: 'bg-orange-100 dark:bg-orange-900/30', max: 30 },
  ];

  const nextLevelXp = (summary.current_level) * 100;
  const currentLevelXp = (summary.current_level - 1) * 100;
  const xpProgress = ((summary.total_xp - currentLevelXp) / (nextLevelXp - currentLevelXp)) * 100;

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <h1 className="text-3xl font-bold text-slate-900 dark:text-white mb-2">Your Progress</h1>
      <p className="text-slate-500 dark:text-slate-400 mb-8">Track your learning journey</p>

      <div className="card p-6 mb-8">
        <div className="flex items-center justify-between mb-4">
          <div>
            <h2 className="text-lg font-semibold text-slate-900 dark:text-white">Level {summary.current_level}</h2>
            <p className="text-sm text-slate-500">{summary.total_xp} / {nextLevelXp} XP to next level</p>
          </div>
          <div className="h-14 w-14 rounded-2xl bg-csharp-100 dark:bg-csharp-900/30 flex items-center justify-center">
            <Zap className="h-7 w-7 text-csharp-600 dark:text-csharp-400" />
          </div>
        </div>
        <div className="h-3 bg-slate-200 dark:bg-slate-700 rounded-full overflow-hidden">
          <div className="h-full bg-gradient-to-r from-csharp-500 to-primary-500 rounded-full transition-all duration-500" style={{ width: `${Math.min(xpProgress, 100)}%` }} />
        </div>
        <div className="mt-2 text-xs text-slate-400 text-right">{Math.round(xpProgress)}% complete</div>
      </div>

      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-4 mb-8">
        {stats.map((stat) => (
          <div key={stat.label} className="card p-4 text-center">
            <div className={`h-10 w-10 rounded-xl ${stat.bg} flex items-center justify-center mx-auto mb-2`}>
              <stat.icon className={`h-5 w-5 ${stat.color}`} />
            </div>
            <div className="text-2xl font-bold text-slate-900 dark:text-white">
              {typeof stat.value === 'number' ? stat.value.toLocaleString() : stat.value}
            </div>
            <div className="text-xs text-slate-500">{stat.label}</div>
          </div>
        ))}
      </div>

      {achievements && achievements.length > 0 && (
        <div className="mb-8">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-xl font-bold text-slate-900 dark:text-white">Achievements</h2>
            <Link to="/achievements" className="text-sm text-primary-600 hover:text-primary-700">View all</Link>
          </div>
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
            {achievements.slice(0, 4).map((ua) => (
              <div key={ua.id} className="card p-4 text-center">
                <div className="text-3xl mb-2">{ua.achievement.icon}</div>
                <h3 className="font-semibold text-sm text-slate-900 dark:text-white">{ua.achievement.title}</h3>
              </div>
            ))}
          </div>
        </div>
      )}

      {quizHistory && quizHistory.length > 0 && (
        <div>
          <h2 className="text-xl font-bold text-slate-900 dark:text-white mb-4">Quiz History</h2>
          <div className="card divide-y divide-slate-100 dark:divide-slate-700">
            {quizHistory.map((attempt) => (
              <div key={attempt.id} className="p-4 flex items-center justify-between">
                <div className="flex items-center gap-3">
                  <span className={`h-10 w-10 rounded-xl flex items-center justify-center text-sm font-bold ${attempt.passed ? 'bg-green-100 text-green-700 dark:bg-green-900/30 dark:text-green-400' : 'bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400'}`}>
                    {attempt.passed ? '✓' : '✗'}
                  </span>
                  <div>
                    <p className="font-medium text-sm text-slate-900 dark:text-white">Quiz #{attempt.quiz}</p>
                    <p className="text-xs text-slate-500">{Math.round(attempt.percentage)}% ({attempt.score}/{attempt.max_score})</p>
                  </div>
                </div>
                <span className="text-xs text-slate-400">{new Date(attempt.completed_at).toLocaleDateString()}</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
