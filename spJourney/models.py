from django.db import models

# Profile model to store your personal information
class Profile(models.Model):
    full_name = models.CharField(max_length=120)
    short_bio = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    photo = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return self.full_name

# LearningEntry model to store entries in your learning journey
class LearningEntry(models.Model):
    title = models.CharField(max_length=150)
    summary = models.TextField()
    date = models.DateField()
    resources = models.URLField(blank=True, null=True)

    def __str__(self):
        return f"{self.date} — {self.title}"
