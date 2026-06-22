import { Link } from 'react-router-dom';
import { ArrowRight, BookOpen, Award, Code2, Layers, Zap, GraduationCap, Monitor } from 'lucide-react';
import { useCourses } from '@/hooks/useCourses';
import { DifficultyBadge } from '@/components/common/DifficultyBadge';
import { LoadingSpinner } from '@/components/common/LoadingSpinner';

const features = [
  { icon: BookOpen, title: 'Structured Path', description: 'From zero to professional C# developer with carefully designed curriculum' },
  { icon: Code2, title: 'Interactive Learning', description: 'Code examples, exercises, and quizzes to reinforce every concept' },
  { icon: Monitor, title: 'Desktop Focus', description: 'Master WPF, WinUI 3, Avalonia, and MAUI desktop development' },
  { icon: Layers, title: 'Real Projects', description: 'Build real applications from calculator to enterprise software' },
  { icon: Zap, title: 'Modern C#', description: 'Latest C# features, .NET, patterns, and best practices' },
  { icon: Award, title: 'Achievements', description: 'Earn XP, level up, and unlock achievements as you learn' },
];

const sections = [
  { title: 'C# Fundamentals', lessons: 12, icon: '📘', color: 'from-green-500 to-emerald-600' },
  { title: 'Intermediate C#', lessons: 8, icon: '📗', color: 'from-blue-500 to-indigo-600' },
  { title: 'Advanced C#', lessons: 10, icon: '📕', color: 'from-purple-500 to-violet-600' },
  { title: 'Desktop GUI', lessons: 16, icon: '🖥️', color: 'from-orange-500 to-red-600' },
  { title: 'Libraries', lessons: 12, icon: '📚', color: 'from-pink-500 to-rose-600' },
  { title: 'Projects', lessons: 12, icon: '🚀', color: 'from-cyan-500 to-teal-600' },
];

export function HomePage() {
  const { data: courses, isLoading } = useCourses();

  return (
    <div>
      <section className="relative overflow-hidden bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900">
        <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top_right,_var(--tw-gradient-stops))] from-csharp-600/20 via-transparent to-transparent" />
        <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 lg:py-28">
          <div className="max-w-3xl">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-csharp-600/10 border border-csharp-600/20 text-csharp-400 text-sm mb-6">
              <GraduationCap className="h-4 w-4" />
              Complete C# Learning Platform
            </div>
            <h1 className="text-4xl sm:text-5xl lg:text-6xl font-extrabold text-white mb-6 leading-tight">
              Master C# &<br />
              <span className="bg-gradient-to-r from-csharp-400 to-primary-400 bg-clip-text text-transparent">
                Desktop Development
              </span>
            </h1>
            <p className="text-lg sm:text-xl text-slate-300 mb-8 max-w-2xl">
              From complete beginner to professional developer. Learn C#, .NET, WPF, WinUI 3, Avalonia, MAUI,
              and build real-world desktop applications.
            </p>
            <div className="flex flex-wrap gap-4">
              <Link to="/courses" className="inline-flex items-center gap-2 px-6 py-3 bg-csharp-600 hover:bg-csharp-700 text-white rounded-xl font-semibold transition-colors text-lg">
                Start Learning
                <ArrowRight className="h-5 w-5" />
              </Link>
              <Link to="/projects" className="inline-flex items-center gap-2 px-6 py-3 bg-white/10 hover:bg-white/20 text-white rounded-xl font-semibold transition-colors backdrop-blur-sm text-lg">
                View Projects
              </Link>
            </div>
            <div className="flex items-center gap-6 mt-8 text-slate-400 text-sm">
              <span className="flex items-center gap-1">✦ 6 Courses</span>
              <span className="flex items-center gap-1">✦ 70+ Lessons</span>
              <span className="flex items-center gap-1">✦ 12 Projects</span>
            </div>
          </div>
        </div>
      </section>

      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
        <h2 className="text-3xl font-bold text-slate-900 dark:text-white mb-2">Learning Path</h2>
        <p className="text-slate-500 dark:text-slate-400 mb-8">A complete journey from fundamentals to expert-level desktop development</p>
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {sections.map((section) => (
            <div key={section.title} className="card-hover p-5">
              <div className={`h-10 w-10 rounded-lg bg-gradient-to-br ${section.color} flex items-center justify-center text-xl mb-3`}>
                {section.icon}
              </div>
              <h3 className="font-semibold text-slate-900 dark:text-white mb-1">{section.title}</h3>
              <p className="text-sm text-slate-500 dark:text-slate-400">{section.lessons} sections</p>
            </div>
          ))}
        </div>
      </section>

      <section className="bg-slate-100 dark:bg-slate-800/50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
          <h2 className="text-3xl font-bold text-slate-900 dark:text-white mb-2">Featured Courses</h2>
          <p className="text-slate-500 dark:text-slate-400 mb-8">Start your learning journey with our structured courses</p>
          {isLoading ? (
            <LoadingSpinner />
          ) : (
            <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
              {courses?.slice(0, 6).map((course) => (
                <Link key={course.id} to={`/courses/${course.slug}`} className="card-hover p-6 group">
                  <div className="text-3xl mb-3">{course.icon}</div>
                  <h3 className="font-semibold text-lg text-slate-900 dark:text-white mb-2 group-hover:text-primary-600 transition-colors">
                    {course.title}
                  </h3>
                  <p className="text-sm text-slate-500 dark:text-slate-400 mb-4 line-clamp-2">{course.short_description}</p>
                  <div className="flex items-center justify-between">
                    <DifficultyBadge difficulty={course.difficulty} />
                    <span className="text-sm text-slate-400">{course.lesson_count} lessons</span>
                  </div>
                </Link>
              ))}
            </div>
          )}
          <div className="text-center mt-8">
            <Link to="/courses" className="btn-primary">
              View All Courses <ArrowRight className="h-4 w-4" />
            </Link>
          </div>
        </div>
      </section>

      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
        <h2 className="text-3xl font-bold text-slate-900 dark:text-white mb-2">Why C# Pro?</h2>
        <p className="text-slate-500 dark:text-slate-400 mb-8">Everything you need to become a professional C# developer</p>
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {features.map((feature) => (
            <div key={feature.title} className="card-hover p-6">
              <div className="h-10 w-10 rounded-lg bg-primary-100 dark:bg-primary-900/30 flex items-center justify-center mb-4">
                <feature.icon className="h-5 w-5 text-primary-600 dark:text-primary-400" />
              </div>
              <h3 className="font-semibold text-slate-900 dark:text-white mb-2">{feature.title}</h3>
              <p className="text-sm text-slate-500 dark:text-slate-400">{feature.description}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
