from django.contrib.auth.base_user import AbstractBaseUser
from django.contrib.auth.models import UserManager
from django.db import models


class User(AbstractBaseUser):
    login = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=128)
    user_id = models.AutoField(primary_key=True)
    objects = UserManager()
    USERNAME_FIELD = 'login'
    REQUIRED_FIELDS = []


class Filter(models.Model):
    topic = models.CharField(max_length=3)
    sentiment = models.CharField(max_length=3)
    AI = models.BooleanField()
    time_for_reading = models.IntegerField()  # in minutes
    user_creator = models.CharField()


class Article(models.Model):
    title = models.TextField()
    topic = models.CharField(max_length=3)
    time_for_reading = models.IntegerField()  # in minutes
    AI = models.BooleanField()

