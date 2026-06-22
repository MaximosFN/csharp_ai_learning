import { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { CheckCircle, XCircle, ArrowLeft, Clock, AlertCircle } from 'lucide-react';
import { useQuiz } from '@/hooks/useCourses';
import { useQuizSubmit } from '@/hooks/useProgress';
import { PageLoading } from '@/components/common/LoadingSpinner';
import { ErrorState } from '@/components/common/ErrorState';
import { useAuthStore } from '@/store/authStore';
import type { Question, QuizResult } from '@/types';
import toast from 'react-hot-toast';

interface SelectedAnswers {
  [questionId: number]: number[];
}

export function QuizPage() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const { isAuthenticated } = useAuthStore();
  const { data: quiz, isLoading, error, refetch } = useQuiz(id ? parseInt(id) : null);
  const submitQuiz = useQuizSubmit();

  const [selectedAnswers, setSelectedAnswers] = useState<SelectedAnswers>({});
  const [activeQuestion, setActiveQuestion] = useState(0);
  const [result, setResult] = useState<QuizResult | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  if (isLoading) return <PageLoading />;
  if (error) return <ErrorState message="Failed to load quiz" onRetry={refetch} />;
  if (!quiz) return null;

  const questions = quiz.questions || [];
  const currentQuestion = questions[activeQuestion];

  const handleSelect = (questionId: number, answerId: number) => {
    const question = questions.find(q => q.id === questionId);
    if (!question) return;

    if (question.question_type === 'multiple_choice' || question.question_type === 'true_false') {
      setSelectedAnswers(prev => ({ ...prev, [questionId]: [answerId] }));
    } else {
      const current = selectedAnswers[questionId] || [];
      const updated = current.includes(answerId)
        ? current.filter(id => id !== answerId)
        : [...current, answerId];
      setSelectedAnswers(prev => ({ ...prev, [questionId]: updated }));
    }
  };

  const handleSubmit = async () => {
    if (!isAuthenticated) {
      toast.error('Sign in to submit quiz');
      return;
    }

    const answerList = Object.entries(selectedAnswers).map(([qId, ansIds]) => ({
      question_id: parseInt(qId),
      selected_answers: ansIds,
    }));

    setIsSubmitting(true);
    try {
      const res = await submitQuiz.mutateAsync({ quizId: quiz.id, answers: answerList });
      setResult(res);
    } catch {
      toast.error('Failed to submit quiz');
    } finally {
      setIsSubmitting(false);
    }
  };

  const answeredCount = Object.keys(selectedAnswers).length;
  const allAnswered = answeredCount === questions.length;

  if (result) {
    return (
      <div className="max-w-2xl mx-auto px-4 py-8">
        <div className={`card p-8 text-center ${result.passed ? 'border-green-500' : 'border-red-500'} border-2`}>
          <div className={`h-20 w-20 rounded-full flex items-center justify-center mx-auto mb-4 ${result.passed ? 'bg-green-100 dark:bg-green-900/30' : 'bg-red-100 dark:bg-red-900/30'}`}>
            {result.passed ? <CheckCircle className="h-10 w-10 text-green-600" /> : <XCircle className="h-10 w-10 text-red-600" />}
          </div>
          <h2 className="text-2xl font-bold text-slate-900 dark:text-white mb-2">
            {result.passed ? 'Congratulations!' : 'Keep Trying!'}
          </h2>
          <p className="text-slate-500 mb-4">{result.passed ? 'You passed the quiz!' : 'You didn\'t pass this time'}</p>
          <div className="flex items-center justify-center gap-8 mb-6">
            <div>
              <div className="text-3xl font-bold text-slate-900 dark:text-white">{Math.round(result.percentage)}%</div>
              <div className="text-sm text-slate-500">Score</div>
            </div>
            <div>
              <div className="text-3xl font-bold text-slate-900 dark:text-white">{result.score}/{result.max_score}</div>
              <div className="text-sm text-slate-500">Correct</div>
            </div>
          </div>
          {result.results && (
            <div className="text-left space-y-2 mb-6">
              {result.results.map((r, idx) => (
                <div key={idx} className={`p-3 rounded-lg text-sm flex items-center gap-2 ${r.correct ? 'bg-green-50 dark:bg-green-900/20 text-green-700 dark:text-green-400' : 'bg-red-50 dark:bg-red-900/20 text-red-700 dark:text-red-400'}`}>
                  {r.correct ? <CheckCircle className="h-4 w-4" /> : <XCircle className="h-4 w-4" />}
                  Question {idx + 1}: {r.correct ? `+${r.points_earned} pts` : '0 pts'}
                </div>
              ))}
            </div>
          )}
          <div className="flex gap-3 justify-center">
            <button onClick={() => navigate(-1)} className="btn-secondary">Back</button>
            <button onClick={() => { setResult(null); setSelectedAnswers({}); setActiveQuestion(0); }} className="btn-primary">
              Retry
            </button>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-3xl mx-auto px-4 py-8">
      <button onClick={() => navigate(-1)} className="inline-flex items-center gap-1 text-sm text-slate-500 hover:text-primary-600 mb-4">
        <ArrowLeft className="h-4 w-4" /> Back
      </button>

      <div className="flex items-center justify-between mb-6">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 dark:text-white">{quiz.title}</h1>
          <p className="text-sm text-slate-500">{quiz.description}</p>
        </div>
        <div className="text-right text-sm text-slate-400">
          <div className="flex items-center gap-1"><Clock className="h-4 w-4" /> {quiz.time_limit_minutes} min</div>
          <div>Pass: {quiz.passing_score}%</div>
        </div>
      </div>

      <div className="flex gap-2 mb-6">
        {questions.map((q, idx) => (
          <button
            key={q.id}
            onClick={() => setActiveQuestion(idx)}
            className={`h-8 w-8 rounded-lg text-xs font-medium transition-colors ${
              idx === activeQuestion
                ? 'bg-primary-600 text-white'
                : selectedAnswers[q.id]
                ? 'bg-csharp-100 dark:bg-csharp-900/30 text-csharp-700 dark:text-csharp-400'
                : 'bg-slate-100 dark:bg-slate-800 text-slate-500'
            }`}
          >
            {idx + 1}
          </button>
        ))}
      </div>

      <div className="card p-6 mb-6">
        <div className="flex items-center gap-2 text-sm text-slate-400 mb-4">
          <span className="badge bg-primary-100 dark:bg-primary-900/30 text-primary-700 dark:text-primary-400">
            {currentQuestion?.question_type === 'multiple_choice' ? 'Single Choice' :
             currentQuestion?.question_type === 'true_false' ? 'True/False' :
             currentQuestion?.question_type === 'multiple_answer' ? 'Multiple Choice' : 'Code'}
          </span>
          <span className="font-medium">{currentQuestion?.points} pts</span>
        </div>

        <h3 className="text-lg font-semibold text-slate-900 dark:text-white mb-4">{currentQuestion?.text}</h3>

        {currentQuestion?.code_snippet && (
          <pre className="p-4 bg-slate-900 rounded-lg text-sm text-green-400 font-mono mb-4 overflow-x-auto">
            {currentQuestion.code_snippet}
          </pre>
        )}

        <div className="space-y-2">
          {currentQuestion?.answers.map((answer) => {
            const isSelected = selectedAnswers[currentQuestion.id]?.includes(answer.id);
            return (
              <button
                key={answer.id}
                onClick={() => handleSelect(currentQuestion.id, answer.id)}
                className={`w-full text-left p-4 rounded-xl border-2 transition-all ${
                  isSelected
                    ? 'border-primary-500 bg-primary-50 dark:bg-primary-900/20'
                    : 'border-slate-200 dark:border-slate-700 hover:border-slate-300 dark:hover:border-slate-600'
                }`}
              >
                <span className="text-sm font-medium text-slate-800 dark:text-slate-200">{answer.text}</span>
              </button>
            );
          })}
        </div>
      </div>

      <div className="flex items-center justify-between">
        <div className="flex gap-2">
          <button
            onClick={() => setActiveQuestion(Math.max(0, activeQuestion - 1))}
            disabled={activeQuestion === 0}
            className="btn-secondary disabled:opacity-50"
          >
            Previous
          </button>
          <button
            onClick={() => setActiveQuestion(Math.min(questions.length - 1, activeQuestion + 1))}
            disabled={activeQuestion === questions.length - 1}
            className="btn-secondary disabled:opacity-50"
          >
            Next
          </button>
        </div>
        <div className="flex items-center gap-3">
          <span className="text-sm text-slate-500">{answeredCount}/{questions.length} answered</span>
          {allAnswered && (
            <button onClick={handleSubmit} disabled={isSubmitting} className="btn-primary">
              {isSubmitting ? 'Submitting...' : 'Submit Quiz'}
            </button>
          )}
        </div>
      </div>
    </div>
  );
}
