from django.db import models
from django.contrib.auth.models import AbstractUser,Group,Permission
from django.contrib.auth.models import User
# Create your models here.
class User(AbstractUser):
    first_name = None
    last_name = None

    full_name = models.CharField(max_length=255,blank=True,null=True)
    phone_number = models.CharField(max_length=255,blank=True,null=True)
