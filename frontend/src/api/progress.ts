import client from './client';
import type { ProgressSummary, LessonProgress, CourseProgress, QuizAttempt, QuizResult, UserAchievement, Bookmark, Note } from '@/types';

export const progressApi = {
  getSummary: async (): Promise<ProgressSummary> => {
    const res = await client.get('/progress/summary/');
    return res.data;
  },

  markLessonComplete: async (lessonId: number): Promise<{ status: string; xp_earned: number }> => {
    const res = await client.post(`/progress/lessons/${lessonId}/complete/`);
    return res.data;
  },

  getLessonProgress: async (): Promise<LessonProgress[]> => {
    const res = await client.get('/progress/lessons/');
    return res.data;
  },

  getCourseProgress: async (): Promise<CourseProgress[]> => {
    const res = await client.get('/progress/courses/');
    return res.data;
  },

  submitQuiz: async (quizId: number, answers: { question_id: number; selected_answers: number[] }[]): Promise<QuizResult> => {
    const res = await client.post('/quizzes/submit/', { quiz_id: quizId, answers });
    return res.data;
  },

  getQuizHistory: async (): Promise<QuizAttempt[]> => {
    const res = await client.get('/quizzes/history/');
    return res.data;
  },

  getAchievements: async (): Promise<UserAchievement[]> => {
    const res = await client.get('/achievements/mine/');
    return res.data;
  },

  getBookmarks: async (): Promise<Bookmark[]> => {
    const res = await client.get('/bookmarks/');
    return res.data;
  },

  addBookmark: async (data: { lesson?: number; project?: number; note?: string }): Promise<Bookmark> => {
    const res = await client.post('/bookmarks/', data);
    return res.data;
  },

  deleteBookmark: async (id: number): Promise<void> => {
    await client.delete(`/bookmarks/${id}/`);
  },

  getNotes: async (): Promise<Note[]> => {
    const res = await client.get('/notes/');
    return res.data;
  },

  createNote: async (data: { lesson?: number; title?: string; content: string; color?: string }): Promise<Note> => {
    const res = await client.post('/notes/', data);
    return res.data;
  },

  updateNote: async (id: number, data: Partial<Note>): Promise<Note> => {
    const res = await client.patch(`/notes/${id}/`, data);
    return res.data;
  },

  deleteNote: async (id: number): Promise<void> => {
    await client.delete(`/notes/${id}/`);
  },
};
