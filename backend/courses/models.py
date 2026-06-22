from django.db import models
from django.conf import settings
from ckeditor.fields import RichTextField


class Course(models.Model):
    DIFFICULTY_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('expert', 'Expert'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField()
    short_description = models.CharField(max_length=300)
    icon = models.CharField(max_length=50, default='📘')
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default='beginner')
    order = models.IntegerField(default=0)
    is_published = models.BooleanField(default=False)
    estimated_hours = models.IntegerField(default=10)
    prerequisites = models.ManyToManyField('self', blank=True, symmetrical=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title

    @property
    def module_count(self):
        return self.modules.count()

    @property
    def lesson_count(self):
        return sum(m.lesson_count for m in self.modules.all())


class Module(models.Model):
    course = models.ForeignKey(Course, related_name='modules', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200)
    description = models.TextField()
    order = models.IntegerField(default=0)
    estimated_minutes = models.IntegerField(default=30)

    class Meta:
        ordering = ['order']
        unique_together = ['course', 'slug']

    def __str__(self):
        return f"{self.course.title} - {self.title}"

    @property
    def lesson_count(self):
        return self.lessons.count()


class Lesson(models.Model):
    module = models.ForeignKey(Module, related_name='lessons', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200)
    content = RichTextField()
    content_diagram = models.TextField(blank=True, help_text='Mermaid diagram definition')
    video_url = models.URLField(blank=True)
    order = models.IntegerField(default=0)
    estimated_minutes = models.IntegerField(default=15)
    xp_reward = models.IntegerField(default=10)
    is_free = models.BooleanField(default=False)

    class Meta:
        ordering = ['order']
        unique_together = ['module', 'slug']

    def __str__(self):
        return self.title


class CodeExample(models.Model):
    lesson = models.ForeignKey(Lesson, related_name='code_examples', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    code = models.TextField()
    language = models.CharField(max_length=50, default='csharp')
    explanation = models.TextField(blank=True)
    order = models.IntegerField(default=0)
    output = models.TextField(blank=True, help_text='Expected output')

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.lesson.title} - {self.title}"


class CommonMistake(models.Model):
    lesson = models.ForeignKey(Lesson, related_name='common_mistakes', on_delete=models.CASCADE)
    mistake = models.TextField()
    explanation = models.TextField()
    correct_code = models.TextField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"Mistake in {self.lesson.title}"


class Exercise(models.Model):
    lesson = models.ForeignKey(Lesson, related_name='exercises', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    starter_code = models.TextField(blank=True)
    solution_code = models.TextField(blank=True)
    hint = models.TextField(blank=True)
    difficulty = models.CharField(max_length=20, choices=[
        ('easy', 'Easy'), ('medium', 'Medium'), ('hard', 'Hard')
    ], default='easy')
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.lesson.title} - {self.title}"


class Quiz(models.Model):
    lesson = models.ForeignKey(Lesson, related_name='quizzes', on_delete=models.CASCADE, null=True, blank=True)
    module = models.ForeignKey(Module, related_name='quizzes', on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    passing_score = models.IntegerField(default=70)
    xp_reward = models.IntegerField(default=50)
    time_limit_minutes = models.IntegerField(default=10)

    def __str__(self):
        return self.title


class Question(models.Model):
    QUESTION_TYPES = [
        ('multiple_choice', 'Multiple Choice'),
        ('true_false', 'True/False'),
        ('code', 'Code'),
        ('multiple_answer', 'Multiple Answer'),
    ]

    quiz = models.ForeignKey(Quiz, related_name='questions', on_delete=models.CASCADE)
    question_type = models.CharField(max_length=20, choices=QUESTION_TYPES, default='multiple_choice')
    text = models.TextField()
    code_snippet = models.TextField(blank=True)
    explanation = models.TextField(blank=True)
    points = models.IntegerField(default=10)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.quiz.title} - {self.text[:50]}"


class Answer(models.Model):
    question = models.ForeignKey(Question, related_name='answers', on_delete=models.CASCADE)
    text = models.TextField()
    is_correct = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.question.text[:30]} - {self.text[:30]}"


class Resource(models.Model):
    lesson = models.ForeignKey(Lesson, related_name='resources', on_delete=models.CASCADE, null=True, blank=True)
    module = models.ForeignKey(Module, related_name='resources', on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=200)
    url = models.URLField()
    resource_type = models.CharField(max_length=50, choices=[
        ('documentation', 'Documentation'),
        ('video', 'Video'),
        ('article', 'Article'),
        ('github', 'GitHub'),
        ('tool', 'Tool'),
    ], default='article')

    def __str__(self):
        return self.title


class MiniProject(models.Model):
    module = models.ForeignKey(Module, related_name='mini_projects', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    requirements = models.TextField()
    starter_code = models.TextField(blank=True)
    solution_guide = models.TextField(blank=True)
    difficulty = models.CharField(max_length=20, choices=[
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ], default='beginner')
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class GuidedProject(models.Model):
    DIFFICULTY_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('expert', 'Expert'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField()
    short_description = models.CharField(max_length=300)
    icon = models.CharField(max_length=50, default='🚀')
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default='beginner')
    estimated_hours = models.IntegerField(default=5)
    prerequisites = models.ManyToManyField(Course, blank=True)
    content = RichTextField()
    github_url = models.URLField(blank=True)
    order = models.IntegerField(default=0)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class ProjectStep(models.Model):
    project = models.ForeignKey(GuidedProject, related_name='steps', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = RichTextField()
    order = models.IntegerField(default=0)
    code_snippet = models.TextField(blank=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.project.title} - {self.title}"
