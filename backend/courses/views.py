from rest_framework import generics, permissions, filters, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Q
from .models import Course, Module, Lesson, GuidedProject, Quiz
from .serializers import (
    CourseListSerializer, CourseDetailSerializer,
    ModuleDetailSerializer, LessonDetailSerializer,
    GuidedProjectListSerializer, GuidedProjectDetailSerializer,
    QuizGradingSerializer, SearchSerializer, LessonListSerializer
)


class CourseListView(generics.ListAPIView):
    queryset = Course.objects.filter(is_published=True)
    serializer_class = CourseListSerializer
    permission_classes = (permissions.AllowAny,)
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description', 'short_description']
    ordering_fields = ['order', 'title', 'difficulty']


class CourseDetailView(generics.RetrieveAPIView):
    queryset = Course.objects.filter(is_published=True)
    serializer_class = CourseDetailSerializer
    permission_classes = (permissions.AllowAny,)
    lookup_field = 'slug'


class ModuleDetailView(generics.RetrieveAPIView):
    queryset = Module.objects.all()
    serializer_class = ModuleDetailSerializer
    permission_classes = (permissions.AllowAny,)
    lookup_field = 'slug'

    def get_queryset(self):
        course_slug = self.kwargs.get('course_slug')
        return Module.objects.filter(course__slug=course_slug)


class LessonDetailView(generics.RetrieveAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonDetailSerializer
    permission_classes = (permissions.AllowAny,)
    lookup_field = 'slug'

    def get_queryset(self):
        return Lesson.objects.filter(
            module__slug=self.kwargs.get('module_slug'),
            module__course__slug=self.kwargs.get('course_slug')
        )


class LessonMarkdownView(generics.RetrieveAPIView):
    queryset = Lesson.objects.all()
    permission_classes = (permissions.AllowAny,)
    lookup_field = 'slug'

    def get_queryset(self):
        return Lesson.objects.filter(
            module__slug=self.kwargs.get('module_slug'),
            module__course__slug=self.kwargs.get('course_slug')
        )

    def retrieve(self, request, *args, **kwargs):
        lesson = self.get_object()
        return Response({
            'id': lesson.id,
            'title': lesson.title,
            'content': lesson.content,
            'content_diagram': lesson.content_diagram,
        })


class GuidedProjectListView(generics.ListAPIView):
    queryset = GuidedProject.objects.filter(is_published=True)
    serializer_class = GuidedProjectListSerializer
    permission_classes = (permissions.AllowAny,)
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description', 'short_description']
    ordering_fields = ['order', 'difficulty', 'estimated_hours']


class GuidedProjectDetailView(generics.RetrieveAPIView):
    queryset = GuidedProject.objects.filter(is_published=True)
    serializer_class = GuidedProjectDetailSerializer
    permission_classes = (permissions.AllowAny,)
    lookup_field = 'slug'


class QuizDetailView(generics.RetrieveAPIView):
    queryset = Quiz.objects.all()
    serializer_class = QuizGradingSerializer
    permission_classes = (permissions.AllowAny,)


class SearchView(APIView):
    permission_classes = (permissions.AllowAny,)

    def get(self, request):
        query = request.query_params.get('q', '')
        search_type = request.query_params.get('type', 'all')

        if not query:
            return Response({'results': []})

        results = {}

        if search_type in ['all', 'courses']:
            courses = Course.objects.filter(
                Q(is_published=True) &
                (Q(title__icontains=query) | Q(description__icontains=query))
            )
            results['courses'] = CourseListSerializer(courses, many=True).data

        if search_type in ['all', 'lessons']:
            lessons = Lesson.objects.filter(
                Q(title__icontains=query) | Q(content__icontains=query)
            )
            results['lessons'] = LessonListSerializer(lessons, many=True).data

        if search_type in ['all', 'projects']:
            projects = GuidedProject.objects.filter(
                Q(is_published=True) &
                (Q(title__icontains=query) | Q(description__icontains=query))
            )
            results['projects'] = GuidedProjectListSerializer(projects, many=True).data

        return Response(results)
