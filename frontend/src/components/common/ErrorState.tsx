import { AlertCircle, RefreshCw } from 'lucide-react';

export function ErrorState({ message, onRetry }: { message?: string; onRetry?: () => void }) {
  return (
    <div className="min-h-[40vh] flex flex-col items-center justify-center text-center p-8">
      <AlertCircle className="h-12 w-12 text-red-400 mb-4" />
      <h3 className="text-lg font-semibold text-slate-800 dark:text-slate-200 mb-2">Something went wrong</h3>
      <p className="text-slate-500 dark:text-slate-400 mb-4">{message || 'Failed to load data'}</p>
      {onRetry && (
        <button onClick={onRetry} className="btn-primary">
          <RefreshCw className="h-4 w-4" />
          Try Again
        </button>
      )}
    </div>
  );
}
