from rest_framework import serializers
from .models import (
    LessonProgress, ModuleProgress, CourseProgress,
    QuizAttempt, Achievement, UserAchievement,
    Bookmark, Note, ExerciseSubmission
)
from courses.serializers import LessonListSerializer


class LessonProgressSerializer(serializers.ModelSerializer):
    lesson = LessonListSerializer(read_only=True)

    class Meta:
        model = LessonProgress
        fields = ['id', 'lesson', 'completed', 'completed_at', 'score', 'attempts', 'time_spent_minutes']


class LessonProgressCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = LessonProgress
        fields = ['lesson', 'completed', 'score', 'time_spent_minutes']


class ModuleProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = ModuleProgress
        fields = ['id', 'module', 'completed', 'completed_at', 'progress_percentage']


class CourseProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseProgress
        fields = ['id', 'course', 'completed', 'completed_at', 'progress_percentage', 'started_at']


class QuizAttemptSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuizAttempt
        fields = ['id', 'quiz', 'score', 'max_score', 'percentage', 'passed', 'started_at', 'completed_at']
        read_only_fields = ['id', 'started_at', 'completed_at']


class QuizSubmitSerializer(serializers.Serializer):
    quiz_id = serializers.IntegerField()
    answers = serializers.ListField(
        child=serializers.DictField()
    )


class AchievementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Achievement
        fields = ['id', 'title', 'slug', 'description', 'icon', 'xp_reward', 'is_hidden']


class UserAchievementSerializer(serializers.ModelSerializer):
    achievement = AchievementSerializer(read_only=True)

    class Meta:
        model = UserAchievement
        fields = ['id', 'achievement', 'earned_at']


class BookmarkSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bookmark
        fields = ['id', 'lesson', 'project', 'created_at', 'note']


class BookmarkCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bookmark
        fields = ['lesson', 'project', 'note']


class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ['id', 'lesson', 'title', 'content', 'color', 'is_public', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class ExerciseSubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExerciseSubmission
        fields = ['id', 'exercise', 'code', 'passed', 'feedback', 'submitted_at']
        read_only_fields = ['id', 'passed', 'feedback', 'submitted_at']


class ProgressSummarySerializer(serializers.Serializer):
    total_lessons_completed = serializers.IntegerField()
    total_courses_completed = serializers.IntegerField()
    total_quizzes_passed = serializers.IntegerField()
    total_xp = serializers.IntegerField()
    current_level = serializers.IntegerField()
    streak_days = serializers.IntegerField()
    achievements_count = serializers.IntegerField()
    courses_in_progress = serializers.IntegerField()
