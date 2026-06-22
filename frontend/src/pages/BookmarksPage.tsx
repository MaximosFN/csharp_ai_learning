import { useBookmarks } from '@/hooks/useProgress';
import { Bookmark, Trash2, ExternalLink } from 'lucide-react';
import { PageLoading } from '@/components/common/LoadingSpinner';
import { EmptyState } from '@/components/common/EmptyState';
import { progressApi } from '@/api/progress';
import { useQueryClient } from '@tanstack/react-query';
import toast from 'react-hot-toast';

export function BookmarksPage() {
  const { data: bookmarks, isLoading } = useBookmarks();
  const queryClient = useQueryClient();

  const handleDelete = async (id: number) => {
    try {
      await progressApi.deleteBookmark(id);
      queryClient.invalidateQueries({ queryKey: ['bookmarks'] });
      toast.success('Bookmark removed');
    } catch {
      toast.error('Failed to remove bookmark');
    }
  };

  if (isLoading) return <PageLoading />;

  if (!bookmarks?.length) {
    return (
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <EmptyState icon={Bookmark} title="No bookmarks yet" description="Save lessons and projects to access them later" />
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <h1 className="text-3xl font-bold text-slate-900 dark:text-white mb-2">Bookmarks</h1>
      <p className="text-slate-500 dark:text-slate-400 mb-8">Your saved learning resources</p>

      <div className="space-y-3">
        {bookmarks.map((bm) => (
          <div key={bm.id} className="card p-4 flex items-center justify-between">
            <div className="flex items-center gap-3">
              <Bookmark className="h-5 w-5 text-primary-500" />
              <div>
                <p className="font-medium text-slate-900 dark:text-white">
                  {bm.lesson ? `Lesson #${bm.lesson}` : bm.project ? `Project #${bm.project}` : 'Bookmark'}
                </p>
                {bm.note && <p className="text-sm text-slate-500">{bm.note}</p>}
                <p className="text-xs text-slate-400">{new Date(bm.created_at).toLocaleDateString()}</p>
              </div>
            </div>
            <button onClick={() => handleDelete(bm.id)} className="btn-ghost p-2 text-red-400 hover:text-red-500">
              <Trash2 className="h-4 w-4" />
            </button>
          </div>
        ))}
      </div>
    </div>
  );
}
