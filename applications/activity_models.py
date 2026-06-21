from django.db import models
from accounts.models import User
from exams.models import Exam


class UserApplication(models.Model):
    ...
    

class ActivityLog(models.Model):

    ACTIONS = (
        ('APPLIED', 'Applied'),
        ('STATUS_UPDATED', 'Status Updated'),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE
    )

    action = models.CharField(
        max_length=50,
        choices=ACTIONS
    )

    description = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.description