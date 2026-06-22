import { Link } from 'react-router-dom';
import { User, Settings, Award, BarChart3, BookOpen, Code2, Trophy, Zap, Flame, Calendar } from 'lucide-react';
import { useAuthStore } from '@/store/authStore';
import { useProgressSummary, useAchievements, useQuizHistory } from '@/hooks/useProgress';
import { PageLoading } from '@/components/common/LoadingSpinner';

export function ProfilePage() {
  const { user } = useAuthStore();
  const { data: summary, isLoading: summaryLoading } = useProgressSummary();
  const { data: achievements } = useAchievements();
  const { data: quizHistory } = useQuizHistory();

  if (!user) return null;
  if (summaryLoading) return <PageLoading />;

  const stats = [
    { label: 'Current Level', value: summary?.current_level ?? user.level, icon: Zap, color: 'text-purple-500 bg-purple-100 dark:bg-purple-900/30' },
    { label: 'Total XP', value: summary?.total_xp ?? user.xp_points, icon: Trophy, color: 'text-amber-500 bg-amber-100 dark:bg-amber-900/30' },
    { label: 'Lessons Done', value: summary?.total_lessons_completed ?? 0, icon: BookOpen, color: 'text-blue-500 bg-blue-100 dark:bg-blue-900/30' },
    { label: 'Courses Done', value: summary?.total_courses_completed ?? 0, icon: Code2, color: 'text-green-500 bg-green-100 dark:bg-green-900/30' },
    { label: 'Quizzes Passed', value: summary?.total_quizzes_passed ?? 0, icon: Award, color: 'text-rose-500 bg-rose-100 dark:bg-rose-900/30' },
    { label: 'Streak Days', value: summary?.streak_days ?? user.streak_days, icon: Flame, color: 'text-orange-500 bg-orange-100 dark:bg-orange-900/30' },
  ];

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="card p-8 mb-8">
        <div className="flex items-center gap-6">
          <div className="h-20 w-20 rounded-full bg-primary-100 dark:bg-primary-900/30 flex items-center justify-center">
            <User className="h-10 w-10 text-primary-600 dark:text-primary-400" />
          </div>
          <div className="flex-1">
            <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{user.username}</h1>
            <p className="text-slate-500 dark:text-slate-400">{user.email}</p>
            {user.bio && <p className="text-sm text-slate-600 dark:text-slate-300 mt-1">{user.bio}</p>}
            <div className="flex items-center gap-2 mt-2">
              <span className="badge bg-csharp-100 dark:bg-csharp-900/30 text-csharp-700 dark:text-csharp-400">
                Level {summary?.current_level ?? user.level}
              </span>
              <span className="badge bg-primary-100 dark:bg-primary-900/30 text-primary-700 dark:text-primary-400">
                {(summary?.total_xp ?? user.xp_points).toLocaleString()} XP
              </span>
            </div>
          </div>
          <Link to="/profile/settings" className="btn-ghost">
            <Settings className="h-5 w-5" />
          </Link>
        </div>
      </div>

      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-4 mb-8">
        {stats.map((stat) => (
          <div key={stat.label} className="card p-4 text-center">
            <div className={`h-10 w-10 rounded-xl ${stat.color} flex items-center justify-center mx-auto mb-2`}>
              <stat.icon className="h-5 w-5" />
            </div>
            <div className="text-2xl font-bold text-slate-900 dark:text-white">{stat.value}</div>
            <div className="text-xs text-slate-500">{stat.label}</div>
          </div>
        ))}
      </div>

      {achievements && achievements.length > 0 && (
        <div className="mb-8">
          <h2 className="text-xl font-bold text-slate-900 dark:text-white mb-4">Achievements</h2>
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
            {achievements.slice(0, 8).map((ua) => (
              <div key={ua.id} className="card p-4 text-center">
                <div className="text-3xl mb-2">{ua.achievement.icon}</div>
                <h3 className="font-semibold text-sm text-slate-900 dark:text-white">{ua.achievement.title}</h3>
                <p className="text-xs text-slate-500 mt-1">{ua.achievement.description}</p>
              </div>
            ))}
          </div>
          {achievements.length > 8 && (
            <div className="text-center mt-4">
              <Link to="/achievements" className="text-sm text-primary-600 hover:text-primary-700">
                View all {achievements.length} achievements
              </Link>
            </div>
          )}
        </div>
      )}

      {quizHistory && quizHistory.length > 0 && (
        <div>
          <h2 className="text-xl font-bold text-slate-900 dark:text-white mb-4">Recent Quiz Results</h2>
          <div className="space-y-2">
            {quizHistory.slice(0, 5).map((attempt) => (
              <div key={attempt.id} className="card p-4 flex items-center justify-between">
                <div className="flex items-center gap-3">
                  <span className={`h-8 w-8 rounded-lg flex items-center justify-center text-sm font-bold ${attempt.passed ? 'bg-green-100 text-green-700 dark:bg-green-900/30 dark:text-green-400' : 'bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400'}`}>
                    {attempt.passed ? 'P' : 'F'}
                  </span>
                  <div>
                    <p className="font-medium text-sm text-slate-900 dark:text-white">Quiz #{attempt.quiz}</p>
                    <p className="text-xs text-slate-500">{Math.round(attempt.percentage)}% - {attempt.score}/{attempt.max_score}</p>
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
