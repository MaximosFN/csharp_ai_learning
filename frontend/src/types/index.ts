export interface User {
  id: number;
  username: string;
  email: string;
  bio: string;
  avatar: string | null;
  xp_points: number;
  level: number;
  streak_days: number;
  last_active: string;
  date_joined: string;
  github_url: string;
  linkedin_url: string;
  dark_mode: boolean;
}

export interface Course {
  id: number;
  title: string;
  slug: string;
  short_description: string;
  icon: string;
  difficulty: 'beginner' | 'intermediate' | 'advanced' | 'expert';
  order: number;
  estimated_hours: number;
  module_count: number;
  lesson_count: number;
  is_published: boolean;
}

export interface CourseDetail extends Course {
  description: string;
  prerequisites: number[];
  modules: Module[];
  created_at: string;
  updated_at: string;
}

export interface Module {
  id: number;
  title: string;
  slug: string;
  description: string;
  order: number;
  estimated_minutes: number;
  lesson_count: number;
  lessons: LessonSummary[];
  quizzes: Quiz[];
  mini_projects: MiniProject[];
}

export interface LessonSummary {
  id: number;
  title: string;
  slug: string;
  order: number;
  estimated_minutes: number;
  xp_reward: number;
  is_free: boolean;
}

export interface LessonDetail extends LessonSummary {
  content: string;
  content_diagram: string;
  video_url: string;
  code_examples: CodeExample[];
  common_mistakes: CommonMistake[];
  exercises: Exercise[];
  quizzes: Quiz[];
  resources: Resource[];
}

export interface CodeExample {
  id: number;
  title: string;
  code: string;
  language: string;
  explanation: string;
  order: number;
  output: string;
}

export interface CommonMistake {
  id: number;
  mistake: string;
  explanation: string;
  correct_code: string;
  order: number;
}

export interface Exercise {
  id: number;
  title: string;
  description: string;
  starter_code: string;
  solution_code: string;
  hint: string;
  difficulty: 'easy' | 'medium' | 'hard';
  order: number;
}

export interface Quiz {
  id: number;
  title: string;
  description: string;
  passing_score: number;
  xp_reward: number;
  time_limit_minutes: number;
  questions: Question[];
  question_count: number;
}

export interface Question {
  id: number;
  question_type: 'multiple_choice' | 'true_false' | 'code' | 'multiple_answer';
  text: string;
  code_snippet: string;
  explanation: string;
  points: number;
  order: number;
  answers: Answer[];
}

export interface Answer {
  id: number;
  text: string;
  order: number;
  is_correct?: boolean;
}

export interface MiniProject {
  id: number;
  title: string;
  description: string;
  requirements: string;
  starter_code: string;
  solution_guide: string;
  difficulty: string;
  order: number;
}

export interface Resource {
  id: number;
  title: string;
  url: string;
  resource_type: string;
}

export interface GuidedProject {
  id: number;
  title: string;
  slug: string;
  short_description: string;
  icon: string;
  difficulty: string;
  estimated_hours: number;
  order: number;
}

export interface GuidedProjectDetail extends GuidedProject {
  description: string;
  content: string;
  github_url: string;
  prerequisites: number[];
  steps: ProjectStep[];
}

export interface ProjectStep {
  id: number;
  title: string;
  content: string;
  order: number;
  code_snippet: string;
}

export interface QuizAttempt {
  id: number;
  quiz: number;
  score: number;
  max_score: number;
  percentage: number;
  passed: boolean;
  started_at: string;
  completed_at: string;
}

export interface QuizResult {
  attempt_id: number;
  score: number;
  max_score: number;
  percentage: number;
  passed: boolean;
  results: QuestionResult[];
}

export interface QuestionResult {
  question_id: number;
  correct: boolean;
  correct_answers: number[];
  points_earned: number;
}

export interface Achievement {
  id: number;
  title: string;
  slug: string;
  description: string;
  icon: string;
  xp_reward: number;
  is_hidden: boolean;
}

export interface UserAchievement {
  id: number;
  achievement: Achievement;
  earned_at: string;
}

export interface Bookmark {
  id: number;
  lesson: number | null;
  project: number | null;
  created_at: string;
  note: string;
}

export interface Note {
  id: number;
  lesson: number | null;
  title: string;
  content: string;
  color: string;
  is_public: boolean;
  created_at: string;
  updated_at: string;
}

export interface ProgressSummary {
  total_lessons_completed: number;
  total_courses_completed: number;
  total_quizzes_passed: number;
  total_xp: number;
  current_level: number;
  streak_days: number;
  achievements_count: number;
  courses_in_progress: number;
}

export interface LessonProgress {
  id: number;
  lesson: LessonSummary;
  completed: boolean;
  completed_at: string | null;
  score: number;
  attempts: number;
  time_spent_minutes: number;
}

export interface CourseProgress {
  id: number;
  course: number;
  completed: boolean;
  completed_at: string | null;
  progress_percentage: number;
  started_at: string;
}

export interface SearchResults {
  courses: Course[];
  lessons: LessonSummary[];
  projects: GuidedProject[];
}

export interface AuthTokens {
  access: string;
  refresh: string;
}

export interface RegisterData {
  username: string;
  email: string;
  password: string;
  password2: string;
}

export interface LoginData {
  username: string;
  password: string;
}
