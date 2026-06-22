from django.urls import path
from . import views

urlpatterns = [
    path('courses/', views.CourseListView.as_view(), name='course-list'),
    path('courses/<slug:slug>/', views.CourseDetailView.as_view(), name='course-detail'),
    path('courses/<slug:course_slug>/<slug:slug>/', views.ModuleDetailView.as_view(), name='module-detail'),
    path('courses/<slug:course_slug>/<slug:module_slug>/<slug:slug>/', views.LessonDetailView.as_view(), name='lesson-detail'),
    path('courses/<slug:course_slug>/<slug:module_slug>/<slug:slug>/markdown/', views.LessonMarkdownView.as_view(), name='lesson-markdown'),
    path('projects/', views.GuidedProjectListView.as_view(), name='project-list'),
    path('projects/<slug:slug>/', views.GuidedProjectDetailView.as_view(), name='project-detail'),
    path('quizzes/<int:pk>/', views.QuizDetailView.as_view(), name='quiz-detail'),
    path('search/', views.SearchView.as_view(), name='search'),
]
