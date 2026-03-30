from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models 
from .manager import UserManager
# Create your models here.

class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length = 50, blank=True)
    last_name = models.CharField(max_length=50, blank=True)
    phone  = models.CharField(max_length=20, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    objects = UserManager()

    is_active= models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS  = []

    def __str__(self):
        return self.email
    
    @property
    def full_nam(self):
        return f"{self.first_name} {self.last_name}".strip()