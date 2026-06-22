from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    bio = models.TextField(max_length=500, blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    xp_points = models.IntegerField(default=0)
    level = models.IntegerField(default=1)
    streak_days = models.IntegerField(default=0)
    last_active = models.DateTimeField(auto_now=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    email_notifications = models.BooleanField(default=True)
    dark_mode = models.BooleanField(default=False)

    class Meta:
        ordering = ['-xp_points']

    def __str__(self):
        return self.username

    def add_xp(self, points):
        self.xp_points += points
        self.level = (self.xp_points // 100) + 1
        self.save(update_fields=['xp_points', 'level'])
