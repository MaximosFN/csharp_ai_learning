import { Link } from 'react-router-dom';
import { Clock, ArrowRight } from 'lucide-react';
import { useProjects } from '@/hooks/useCourses';
import { DifficultyBadge } from '@/components/common/DifficultyBadge';
import { PageLoading } from '@/components/common/LoadingSpinner';
import { ErrorState } from '@/components/common/ErrorState';

export function ProjectsPage() {
  const { data: projects, isLoading, error, refetch } = useProjects();

  if (isLoading) return <PageLoading />;
  if (error) return <ErrorState message="Failed to load projects" onRetry={refetch} />;

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-slate-900 dark:text-white mb-2">Projects</h1>
        <p className="text-slate-500 dark:text-slate-400">Build real-world applications and strengthen your portfolio</p>
      </div>

      {!projects?.length ? (
        <div className="text-center py-16">
          <p className="text-slate-500">No projects available yet</p>
        </div>
      ) : (
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {projects.map((project) => (
            <Link key={project.id} to={`/projects/${project.slug}`} className="card-hover p-6 group">
              <div className="text-3xl mb-3">{project.icon}</div>
              <h3 className="font-semibold text-lg text-slate-900 dark:text-white mb-2 group-hover:text-primary-600 transition-colors">
                {project.title}
              </h3>
              <p className="text-sm text-slate-500 dark:text-slate-400 mb-4 line-clamp-2">{project.short_description}</p>
              <div className="flex items-center justify-between">
                <DifficultyBadge difficulty={project.difficulty} />
                <div className="flex items-center gap-1 text-sm text-slate-400">
                  <Clock className="h-4 w-4" />
                  {project.estimated_hours}h
                </div>
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
