from django.contrib import admin
from .models import (
    Course, Module, Lesson, CodeExample, CommonMistake,
    Exercise, Quiz, Question, Answer, Resource,
    MiniProject, GuidedProject, ProjectStep
)


class ModuleInline(admin.TabularInline):
    model = Module
    extra = 0


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 0


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'difficulty', 'order', 'is_published', 'module_count']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ModuleInline]


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'order']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [LessonInline]


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'module', 'order', 'xp_reward', 'is_free']
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ['title', 'passing_score', 'xp_reward']


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['text', 'quiz', 'question_type', 'points']


@admin.register(GuidedProject)
class GuidedProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'difficulty', 'estimated_hours', 'is_published']
    prepopulated_fields = {'slug': ('title',)}


admin.site.register(CodeExample)
admin.site.register(CommonMistake)
admin.site.register(Exercise)
admin.site.register(Answer)
admin.site.register(Resource)
admin.site.register(MiniProject)
admin.site.register(ProjectStep)
