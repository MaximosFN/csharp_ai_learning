import { useQuery } from '@tanstack/react-query';
import { coursesApi } from '@/api/courses';

export function useCourses(params?: { search?: string; difficulty?: string }) {
  return useQuery({
    queryKey: ['courses', params],
    queryFn: () => coursesApi.list(params),
  });
}

export function useCourse(slug: string) {
  return useQuery({
    queryKey: ['course', slug],
    queryFn: () => coursesApi.getBySlug(slug),
    enabled: !!slug,
  });
}

export function useModule(courseSlug: string, moduleSlug: string) {
  return useQuery({
    queryKey: ['module', courseSlug, moduleSlug],
    queryFn: () => coursesApi.getModule(courseSlug, moduleSlug),
    enabled: !!courseSlug && !!moduleSlug,
  });
}

export function useLesson(courseSlug: string, moduleSlug: string, lessonSlug: string) {
  return useQuery({
    queryKey: ['lesson', courseSlug, moduleSlug, lessonSlug],
    queryFn: () => coursesApi.getLesson(courseSlug, moduleSlug, lessonSlug),
    enabled: !!courseSlug && !!moduleSlug && !!lessonSlug,
  });
}

export function useProjects() {
  return useQuery({
    queryKey: ['projects'],
    queryFn: coursesApi.getProjects,
  });
}

export function useProject(slug: string) {
  return useQuery({
    queryKey: ['project', slug],
    queryFn: () => coursesApi.getProjectBySlug(slug),
    enabled: !!slug,
  });
}

export function useQuiz(id: number | null) {
  return useQuery({
    queryKey: ['quiz', id],
    queryFn: () => coursesApi.getQuiz(id!),
    enabled: !!id,
  });
}

export function useSearch(query: string, type?: string) {
  return useQuery({
    queryKey: ['search', query, type],
    queryFn: () => coursesApi.search(query, type),
    enabled: query.length > 1,
  });
}
