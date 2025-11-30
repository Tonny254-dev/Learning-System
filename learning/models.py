from django.db import models

# Create your models here.

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    duration = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class Trainer(models.Model):
    name = models.CharField(max_length=200)
    bio = models.TextField(blank=True, null=True)
    experience_years = models.IntegerField()

    def __str__(self):
        return self.name


class Announcement(models.Model):
    title = models.CharField(max_length=200)
    message = models.TextField()
    date_posted = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
