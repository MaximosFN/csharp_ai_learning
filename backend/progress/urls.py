from django.urls import path
from . import views

urlpatterns = [
    path('progress/lessons/', views.LessonProgressListCreateView.as_view(), name='lesson-progress-list'),
    path('progress/lessons/<int:pk>/', views.LessonProgressDetailView.as_view(), name='lesson-progress-detail'),
    path('progress/lessons/<int:lesson_id>/complete/', views.MarkLessonCompleteView.as_view(), name='lesson-complete'),
    path('progress/modules/', views.ModuleProgressView.as_view(), name='module-progress-list'),
    path('progress/courses/', views.CourseProgressView.as_view(), name='course-progress-list'),
    path('progress/courses/<int:pk>/', views.CourseProgressDetailView.as_view(), name='course-progress-detail'),
    path('progress/summary/', views.ProgressSummaryView.as_view(), name='progress-summary'),
    path('quizzes/submit/', views.QuizSubmitView.as_view(), name='quiz-submit'),
    path('quizzes/history/', views.QuizHistoryView.as_view(), name='quiz-history'),
    path('achievements/', views.AchievementListView.as_view(), name='achievement-list'),
    path('achievements/mine/', views.UserAchievementListView.as_view(), name='user-achievements'),
    path('bookmarks/', views.BookmarkListCreateView.as_view(), name='bookmark-list'),
    path('bookmarks/<int:pk>/', views.BookmarkDeleteView.as_view(), name='bookmark-delete'),
    path('notes/', views.NoteListCreateView.as_view(), name='note-list'),
    path('notes/<int:pk>/', views.NoteDetailView.as_view(), name='note-detail'),
    path('exercises/submit/', views.ExerciseSubmissionView.as_view(), name='exercise-submit'),
]
