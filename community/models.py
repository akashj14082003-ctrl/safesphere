from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class HelpPost(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=100)
    is_help = models.BooleanField(default=True)
    created_at = models.DateField(auto_now_add=True)