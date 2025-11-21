from django.contrib.auth.models import User
from django.db import models


# Create your models here.
class Product(models.Model):
    image = models.TextField(unique=True)
    name = models.CharField(max_length=100, unique=True)
    price = models.FloatField()

    def __str__(self):
        return self.name


class Shop(models.Model):
    image = models.TextField(unique=True)
    name = models.CharField(max_length=100, unique=True)
    price = models.FloatField()
    description = models.TextField()

    def __str__(self):
        return self.name


class About(models.Model):
    image = models.TextField(unique=True)
    name = models.CharField(max_length=100, unique=True)
    position = models.TextField()
    description = models.TextField()
    content = models.TextField()

    def __str__(self):
        return self.name


class Blog(models.Model):
    image = models.TextField()
    name = models.CharField(max_length=255)
    content = models.TextField()

    def __str__(self):
        return self.name


class UserProfileInfo(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    portfolio = models.URLField(blank=True)
    picture = models.ImageField(upload_to='profile_pics', blank=True)

    def __str__(self):
        return self.user.username
