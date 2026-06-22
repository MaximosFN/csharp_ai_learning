from rest_framework import serializers
from .models import (
    Course, Module, Lesson, CodeExample, CommonMistake,
    Exercise, Quiz, Question, Answer, Resource,
    MiniProject, GuidedProject, ProjectStep
)


class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ['id', 'text', 'order']
        read_only_fields = ['id']


class AnswerWithCorrectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ['id', 'text', 'is_correct', 'order']


class QuestionSerializer(serializers.ModelSerializer):
    answers = AnswerSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'question_type', 'text', 'code_snippet', 'explanation', 'points', 'order', 'answers']


class QuestionGradingSerializer(serializers.ModelSerializer):
    answers = AnswerWithCorrectSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'question_type', 'text', 'code_snippet', 'explanation', 'points', 'order', 'answers']


class QuizSerializer(serializers.ModelSerializer):
    questions = QuestionSerializer(many=True, read_only=True)
    question_count = serializers.SerializerMethodField()

    class Meta:
        model = Quiz
        fields = ['id', 'title', 'description', 'passing_score', 'xp_reward', 'time_limit_minutes', 'questions', 'question_count']

    def get_question_count(self, obj):
        return obj.questions.count()


class QuizGradingSerializer(serializers.ModelSerializer):
    questions = QuestionGradingSerializer(many=True, read_only=True)

    class Meta:
        model = Quiz
        fields = ['id', 'title', 'description', 'passing_score', 'xp_reward', 'time_limit_minutes', 'questions']


class CodeExampleSerializer(serializers.ModelSerializer):
    class Meta:
        model = CodeExample
        fields = ['id', 'title', 'code', 'language', 'explanation', 'order', 'output']


class CommonMistakeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommonMistake
        fields = ['id', 'mistake', 'explanation', 'correct_code', 'order']


class ExerciseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exercise
        fields = ['id', 'title', 'description', 'starter_code', 'solution_code', 'hint', 'difficulty', 'order']


class ResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resource
        fields = ['id', 'title', 'url', 'resource_type']


class LessonListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['id', 'title', 'slug', 'order', 'estimated_minutes', 'xp_reward', 'is_free']


class LessonDetailSerializer(serializers.ModelSerializer):
    code_examples = CodeExampleSerializer(many=True, read_only=True)
    common_mistakes = CommonMistakeSerializer(many=True, read_only=True)
    exercises = ExerciseSerializer(many=True, read_only=True)
    quizzes = QuizSerializer(many=True, read_only=True)
    resources = ResourceSerializer(many=True, read_only=True)

    class Meta:
        model = Lesson
        fields = [
            'id', 'title', 'slug', 'content', 'content_diagram',
            'video_url', 'order', 'estimated_minutes', 'xp_reward',
            'is_free', 'code_examples', 'common_mistakes',
            'exercises', 'quizzes', 'resources'
        ]


class MiniProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = MiniProject
        fields = ['id', 'title', 'description', 'requirements', 'starter_code', 'solution_guide', 'difficulty', 'order']


class ModuleListSerializer(serializers.ModelSerializer):
    lessons = LessonListSerializer(many=True, read_only=True)
    lesson_count = serializers.IntegerField(read_only=True)
    quizzes = QuizSerializer(many=True, read_only=True)
    mini_projects = MiniProjectSerializer(many=True, read_only=True)

    class Meta:
        model = Module
        fields = ['id', 'title', 'slug', 'description', 'order', 'estimated_minutes', 'lesson_count', 'lessons', 'quizzes', 'mini_projects']


class ModuleDetailSerializer(serializers.ModelSerializer):
    lessons = LessonDetailSerializer(many=True, read_only=True)
    quizzes = QuizSerializer(many=True, read_only=True)
    mini_projects = MiniProjectSerializer(many=True, read_only=True)

    class Meta:
        model = Module
        fields = ['id', 'title', 'slug', 'description', 'order', 'estimated_minutes', 'lessons', 'quizzes', 'mini_projects']


class CourseListSerializer(serializers.ModelSerializer):
    module_count = serializers.IntegerField(read_only=True)
    lesson_count = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = [
            'id', 'title', 'slug', 'short_description', 'icon',
            'difficulty', 'order', 'estimated_hours',
            'module_count', 'lesson_count', 'is_published'
        ]

    def get_lesson_count(self, obj):
        return obj.lesson_count


class CourseDetailSerializer(serializers.ModelSerializer):
    modules = ModuleListSerializer(many=True, read_only=True)

    class Meta:
        model = Course
        fields = [
            'id', 'title', 'slug', 'description', 'short_description',
            'icon', 'difficulty', 'order', 'estimated_hours',
            'prerequisites', 'modules', 'created_at', 'updated_at'
        ]


class ProjectStepSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectStep
        fields = ['id', 'title', 'content', 'order', 'code_snippet']


class GuidedProjectListSerializer(serializers.ModelSerializer):
    class Meta:
        model = GuidedProject
        fields = [
            'id', 'title', 'slug', 'short_description', 'icon',
            'difficulty', 'estimated_hours', 'order'
        ]


class GuidedProjectDetailSerializer(serializers.ModelSerializer):
    steps = ProjectStepSerializer(many=True, read_only=True)

    class Meta:
        model = GuidedProject
        fields = [
            'id', 'title', 'slug', 'description', 'short_description',
            'icon', 'difficulty', 'estimated_hours', 'prerequisites',
            'content', 'github_url', 'steps'
        ]


class SearchSerializer(serializers.Serializer):
    query = serializers.CharField()
    type = serializers.ChoiceField(choices=['all', 'courses', 'lessons', 'projects'], default='all')
