from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Count, Sum, Q
from django.utils import timezone
from .models import (
    LessonProgress, ModuleProgress, CourseProgress,
    QuizAttempt, Achievement, UserAchievement,
    Bookmark, Note, ExerciseSubmission
)
from courses.models import Lesson, Quiz, Question
from .serializers import (
    LessonProgressSerializer, LessonProgressCreateSerializer,
    ModuleProgressSerializer, CourseProgressSerializer,
    QuizAttemptSerializer, QuizSubmitSerializer,
    AchievementSerializer, UserAchievementSerializer,
    BookmarkSerializer, BookmarkCreateSerializer,
    NoteSerializer, ExerciseSubmissionSerializer,
    ProgressSummarySerializer
)


class LessonProgressListCreateView(generics.ListCreateAPIView):
    serializer_class = LessonProgressSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return LessonProgress.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class LessonProgressDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = LessonProgressSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return LessonProgress.objects.filter(user=self.request.user)


class ModuleProgressView(generics.ListAPIView):
    serializer_class = ModuleProgressSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return ModuleProgress.objects.filter(user=self.request.user)


class CourseProgressView(generics.ListAPIView):
    serializer_class = CourseProgressSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return CourseProgress.objects.filter(user=self.request.user)


class CourseProgressDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = CourseProgressSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return CourseProgress.objects.filter(user=self.request.user)


class QuizSubmitView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def post(self, request):
        serializer = QuizSubmitSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        quiz = Quiz.objects.get(id=serializer.validated_data['quiz_id'])
        answers = serializer.validated_data['answers']
        questions = quiz.questions.all()

        score = 0
        max_score = sum(q.points for q in questions)
        results = []

        for answer in answers:
            question_id = answer.get('question_id')
            selected_answer_ids = answer.get('selected_answers', [])

            try:
                question = questions.get(id=question_id)
            except Question.DoesNotExist:
                continue

            correct_answers = question.answers.filter(is_correct=True)
            correct_ids = set(correct_answers.values_list('id', flat=True))
            selected_ids = set(selected_answer_ids)

            is_correct = correct_ids == selected_ids
            if is_correct:
                score += question.points

            results.append({
                'question_id': question_id,
                'correct': is_correct,
                'correct_answers': list(correct_ids),
                'points_earned': question.points if is_correct else 0,
            })

        percentage = (score / max_score * 100) if max_score > 0 else 0
        passed = percentage >= quiz.passing_score

        attempt = QuizAttempt.objects.create(
            user=request.user,
            quiz=quiz,
            score=score,
            max_score=max_score,
            percentage=percentage,
            answers=answers,
            passed=passed,
            completed_at=timezone.now()
        )

        if passed:
            request.user.add_xp(quiz.xp_reward)

        return Response({
            'attempt_id': attempt.id,
            'score': score,
            'max_score': max_score,
            'percentage': percentage,
            'passed': passed,
            'results': results,
        })


class QuizHistoryView(generics.ListAPIView):
    serializer_class = QuizAttemptSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return QuizAttempt.objects.filter(user=self.request.user)


class AchievementListView(generics.ListAPIView):
    queryset = Achievement.objects.all()
    serializer_class = AchievementSerializer
    permission_classes = (permissions.AllowAny,)


class UserAchievementListView(generics.ListAPIView):
    serializer_class = UserAchievementSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return UserAchievement.objects.filter(user=self.request.user)


class BookmarkListCreateView(generics.ListCreateAPIView):
    permission_classes = (permissions.IsAuthenticated,)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return BookmarkCreateSerializer
        return BookmarkSerializer

    def get_queryset(self):
        return Bookmark.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BookmarkDeleteView(generics.DestroyAPIView):
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Bookmark.objects.filter(user=self.request.user)


class NoteListCreateView(generics.ListCreateAPIView):
    serializer_class = NoteSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Note.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class NoteDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = NoteSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Note.objects.filter(user=self.request.user)


class ExerciseSubmissionView(generics.CreateAPIView):
    serializer_class = ExerciseSubmissionSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ProgressSummaryView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def get(self, request):
        user = request.user
        data = {
            'total_lessons_completed': LessonProgress.objects.filter(user=user, completed=True).count(),
            'total_courses_completed': CourseProgress.objects.filter(user=user, completed=True).count(),
            'total_quizzes_passed': QuizAttempt.objects.filter(user=user, passed=True).count(),
            'total_xp': user.xp_points,
            'current_level': user.level,
            'streak_days': user.streak_days,
            'achievements_count': UserAchievement.objects.filter(user=user).count(),
            'courses_in_progress': CourseProgress.objects.filter(user=user, completed=False).exclude(progress_percentage=0).count(),
        }
        return Response(data)


class MarkLessonCompleteView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def post(self, request, lesson_id):
        lesson = Lesson.objects.get(id=lesson_id)
        progress, created = LessonProgress.objects.get_or_create(
            user=request.user,
            lesson=lesson,
            defaults={'completed': True, 'completed_at': timezone.now()}
        )
        if not progress.completed:
            progress.completed = True
            progress.completed_at = timezone.now()
            progress.save()
            request.user.add_xp(lesson.xp_reward)

        return Response({'status': 'completed', 'xp_earned': lesson.xp_reward})
