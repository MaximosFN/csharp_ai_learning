import { useState } from 'react';
import { FileText, Plus, Edit3, Trash2 } from 'lucide-react';
import { useNotes, useCreateNote, useUpdateNote, useDeleteNote } from '@/hooks/useProgress';
import { PageLoading } from '@/components/common/LoadingSpinner';
import { EmptyState } from '@/components/common/EmptyState';
import toast from 'react-hot-toast';

export function NotesPage() {
  const { data: notes, isLoading } = useNotes();
  const createNote = useCreateNote();
  const updateNote = useUpdateNote();
  const deleteNote = useDeleteNote();
  const [editingId, setEditingId] = useState<number | null>(null);
  const [editContent, setEditContent] = useState('');

  const handleCreate = async () => {
    try {
      await createNote.mutateAsync({ title: 'New Note', content: 'Write your notes here...', color: '#1e293b' });
      toast.success('Note created');
    } catch {
      toast.error('Failed to create note');
    }
  };

  const handleSave = async (id: number) => {
    try {
      await updateNote.mutateAsync({ id, data: { content: editContent } as any });
      setEditingId(null);
      toast.success('Note saved');
    } catch {
      toast.error('Failed to save note');
    }
  };

  const handleDelete = async (id: number) => {
    try {
      await deleteNote.mutateAsync(id);
      toast.success('Note deleted');
    } catch {
      toast.error('Failed to delete note');
    }
  };

  if (isLoading) return <PageLoading />;

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="flex items-center justify-between mb-8">
        <div>
          <h1 className="text-3xl font-bold text-slate-900 dark:text-white mb-2">Notes</h1>
          <p className="text-slate-500 dark:text-slate-400">Your personal study notes</p>
        </div>
        <button onClick={handleCreate} className="btn-primary">
          <Plus className="h-4 w-4" /> New Note
        </button>
      </div>

      {!notes?.length ? (
        <EmptyState icon={FileText} title="No notes yet" description="Create notes while studying lessons" action={
          <button onClick={handleCreate} className="btn-primary">Create Note</button>
        } />
      ) : (
        <div className="grid sm:grid-cols-2 gap-4">
          {notes.map((note) => (
            <div key={note.id} className="card overflow-hidden">
              <div className="p-4" style={{ borderTop: `3px solid ${note.color}` }}>
                {editingId === note.id ? (
                  <div>
                    <textarea
                      value={editContent}
                      onChange={(e) => setEditContent(e.target.value)}
                      className="input-field min-h-[120px] text-sm"
                      autoFocus
                    />
                    <div className="flex gap-2 mt-2">
                      <button onClick={() => handleSave(note.id)} className="btn-primary text-xs px-3 py-1">Save</button>
                      <button onClick={() => setEditingId(null)} className="btn-ghost text-xs px-3 py-1">Cancel</button>
                    </div>
                  </div>
                ) : (
                  <div>
                    <h3 className="font-semibold text-sm text-slate-900 dark:text-white mb-2">{note.title}</h3>
                    <p className="text-sm text-slate-600 dark:text-slate-400 whitespace-pre-wrap line-clamp-4">{note.content}</p>
                    <div className="flex items-center gap-2 mt-3">
                      <button onClick={() => { setEditingId(note.id); setEditContent(note.content); }} className="btn-ghost text-xs px-2 py-1">
                        <Edit3 className="h-3 w-3" /> Edit
                      </button>
                      <button onClick={() => handleDelete(note.id)} className="btn-ghost text-xs px-2 py-1 text-red-400">
                        <Trash2 className="h-3 w-3" /> Delete
                      </button>
                      <span className="text-xs text-slate-400 ml-auto">{new Date(note.updated_at).toLocaleDateString()}</span>
                    </div>
                  </div>
                )}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
