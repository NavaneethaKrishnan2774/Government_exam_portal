from django.db import models
from accounts.models import User
from datetime import date


class UserProfile(models.Model):

    GENDER_CHOICES = (
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    )

    CATEGORY_CHOICES = (
        ('General', 'General'),
        ('BC', 'BC'),
        ('MBC', 'MBC'),
        ('SC', 'SC'),
        ('ST', 'ST'),
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    dob = models.DateField()

    age = models.PositiveIntegerField(
        blank=True,
        null=True
    )

    gender = models.CharField(
        max_length=20,
        choices=GENDER_CHOICES
    )

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )

    state = models.CharField(
        max_length=100
    )

    qualification = models.CharField(
        max_length=200
    )

    field_of_study = models.CharField(
        max_length=200
    )

    interested_area = models.CharField(
        max_length=200
    )

    def save(self, *args, **kwargs):
        today = date.today()

        self.age = (
            today.year
            - self.dob.year
            - (
                (today.month, today.day)
                <
                (self.dob.month, self.dob.day)
            )
        )

        super().save(*args, **kwargs)

    def __str__(self):
        return self.user.name