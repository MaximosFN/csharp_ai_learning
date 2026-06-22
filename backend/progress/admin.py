from django.contrib import admin
from .models import (
    LessonProgress, ModuleProgress, CourseProgress,
    QuizAttempt, Achievement, UserAchievement,
    Bookmark, Note, ExerciseSubmission
)


@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'lesson', 'completed', 'score', 'attempts']


@admin.register(ModuleProgress)
class ModuleProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'module', 'completed', 'progress_percentage']


@admin.register(CourseProgress)
class CourseProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'course', 'completed', 'progress_percentage']


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ['user', 'quiz', 'percentage', 'passed', 'completed_at']


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ['title', 'xp_reward', 'is_hidden']
    prepopulated_fields = {'slug': ('title',)}


@admin.register(UserAchievement)
class UserAchievementAdmin(admin.ModelAdmin):
    list_display = ['user', 'achievement', 'earned_at']


admin.site.register(Bookmark)
admin.site.register(Note)
admin.site.register(ExerciseSubmission)
