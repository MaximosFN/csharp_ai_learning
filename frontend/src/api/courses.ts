import client from './client';
import type { Course, CourseDetail, LessonDetail, GuidedProject, GuidedProjectDetail, Quiz, SearchResults } from '@/types';

export const coursesApi = {
  list: async (params?: { search?: string; difficulty?: string }): Promise<Course[]> => {
    const res = await client.get('/courses/', { params });
    return res.data.results ?? res.data;
  },

  getBySlug: async (slug: string): Promise<CourseDetail> => {
    const res = await client.get(`/courses/${slug}/`);
    return res.data;
  },

  getModule: async (courseSlug: string, moduleSlug: string): Promise<CourseDetail['modules'][0]> => {
    const res = await client.get(`/courses/${courseSlug}/${moduleSlug}/`);
    return res.data;
  },

  getLesson: async (courseSlug: string, moduleSlug: string, lessonSlug: string): Promise<LessonDetail> => {
    const res = await client.get(`/courses/${courseSlug}/${moduleSlug}/${lessonSlug}/`);
    return res.data;
  },

  getLessonMarkdown: async (courseSlug: string, moduleSlug: string, lessonSlug: string): Promise<{ content: string; content_diagram: string }> => {
    const res = await client.get(`/courses/${courseSlug}/${moduleSlug}/${lessonSlug}/markdown/`);
    return res.data;
  },

  getProjects: async (): Promise<GuidedProject[]> => {
    const res = await client.get('/projects/');
    return res.data.results ?? res.data;
  },

  getProjectBySlug: async (slug: string): Promise<GuidedProjectDetail> => {
    const res = await client.get(`/projects/${slug}/`);
    return res.data;
  },

  getQuiz: async (id: number): Promise<Quiz> => {
    const res = await client.get(`/quizzes/${id}/`);
    return res.data;
  },

  search: async (query: string, type?: string): Promise<SearchResults> => {
    const res = await client.get('/search/', { params: { q: query, type } });
    return res.data;
  },
};
