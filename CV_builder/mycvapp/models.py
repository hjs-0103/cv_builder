from django.db import models

# Create your models here.
class Profiles(models.Model):
    user_name = models.CharField(max_length=50)
    user_email = models.CharField(max_length=100)
    user_phone = models.CharField(max_length=20)
    user_degree = models.CharField()
    user_school = models.CharField()
    user_university = models.CharField()
    user_summary = models.TextField(max_length=2000)
    user_previous_work = models.TextField(max_length=2000)
    user_skills = models.CharField(max_length=200)

