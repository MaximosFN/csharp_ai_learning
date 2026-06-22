import { useParams, Link } from 'react-router-dom';
import { Clock, ChevronLeft, Github, Code2 } from 'lucide-react';
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter';
import { oneDark } from 'react-syntax-highlighter/dist/esm/styles/prism';
import { useProject } from '@/hooks/useCourses';
import { DifficultyBadge } from '@/components/common/DifficultyBadge';
import { PageLoading } from '@/components/common/LoadingSpinner';
import { ErrorState } from '@/components/common/ErrorState';

export function ProjectDetailPage() {
  const { slug } = useParams<{ slug: string }>();
  const { data: project, isLoading, error, refetch } = useProject(slug!);

  if (isLoading) return <PageLoading />;
  if (error) return <ErrorState message="Failed to load project" onRetry={refetch} />;
  if (!project) return null;

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <Link to="/projects" className="inline-flex items-center gap-1 text-sm text-slate-500 hover:text-primary-600 mb-4">
        <ChevronLeft className="h-4 w-4" />
        Back to projects
      </Link>

      <div className="card p-8 mb-8">
        <div className="flex items-start gap-4">
          <div className="text-4xl">{project.icon}</div>
          <div className="flex-1">
            <div className="flex items-center gap-3 mb-2">
              <DifficultyBadge difficulty={project.difficulty} />
              <span className="text-sm text-slate-400 flex items-center gap-1">
                <Clock className="h-4 w-4" /> ~{project.estimated_hours} hours
              </span>
            </div>
            <h1 className="text-3xl font-bold text-slate-900 dark:text-white mb-2">{project.title}</h1>
            <p className="text-slate-600 dark:text-slate-300 mb-4">{project.description}</p>
            {project.github_url && (
              <a href={project.github_url} target="_blank" rel="noopener noreferrer" className="btn-ghost inline-flex">
                <Github className="h-4 w-4" />
                View on GitHub
              </a>
            )}
          </div>
        </div>
      </div>

      <div className="lesson-content card p-8 mb-8">
        <div dangerouslySetInnerHTML={{ __html: project.content }} />
      </div>

      {project.steps?.length > 0 && (
        <div>
          <h2 className="text-2xl font-bold text-slate-900 dark:text-white mb-6">Project Steps</h2>
          <div className="space-y-6">
            {project.steps.map((step, idx) => (
              <div key={step.id} className="card overflow-hidden">
                <div className="p-4 bg-slate-50 dark:bg-slate-800/50 border-b border-slate-200 dark:border-slate-700">
                  <span className="text-sm text-primary-600 font-medium">Step {idx + 1}</span>
                  <h3 className="font-semibold text-lg text-slate-900 dark:text-white">{step.title}</h3>
                </div>
                <div className="p-6 lesson-content" dangerouslySetInnerHTML={{ __html: step.content }} />
                {step.code_snippet && (
                  <SyntaxHighlighter language="csharp" style={oneDark} customStyle={{ margin: 0, borderRadius: 0 }}>
                    {step.code_snippet}
                  </SyntaxHighlighter>
                )}
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
