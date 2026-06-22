import { useAchievements } from '@/hooks/useProgress';
import { Trophy, Lock } from 'lucide-react';
import { PageLoading } from '@/components/common/LoadingSpinner';
import { EmptyState } from '@/components/common/EmptyState';

export function AchievementsPage() {
  const { data: achievements, isLoading } = useAchievements();

  if (isLoading) return <PageLoading />;

  if (!achievements?.length) {
    return (
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <EmptyState icon={Trophy} title="No achievements yet" description="Complete lessons and quizzes to earn achievements" />
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <h1 className="text-3xl font-bold text-slate-900 dark:text-white mb-2">Achievements</h1>
      <p className="text-slate-500 dark:text-slate-400 mb-8">Badges and rewards earned on your learning journey</p>

      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-4">
        {achievements.map((ua) => (
          <div key={ua.id} className="card p-6 text-center hover:shadow-md transition-shadow">
            <div className="text-4xl mb-3">{ua.achievement.icon}</div>
            <h3 className="font-semibold text-sm text-slate-900 dark:text-white">{ua.achievement.title}</h3>
            <p className="text-xs text-slate-500 mt-1">{ua.achievement.description}</p>
            <p className="text-xs text-csharp-600 dark:text-csharp-400 mt-2">
              +{ua.achievement.xp_reward} XP · {new Date(ua.earned_at).toLocaleDateString()}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}
