from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    photo = models.ImageField(
        upload_to="users/%Y/%m/%d/", blank=True, null=True, verbose_name="Photo"
    )
    date_of_birth = models.DateTimeField(
        blank=True, null=True, verbose_name="Date of birth"
    )
