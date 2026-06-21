from django.db import models
from accounts.models import User


class Notification(models.Model):

    NOTIFICATION_TYPES = (
        ('JOB', 'New Job'),
        ('DEADLINE', 'Deadline'),
        ('EXAM', 'Exam Update'),
        ('RESULT', 'Result'),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    title = models.CharField(
        max_length=255
    )

    message = models.TextField()

    notification_type = models.CharField(
        max_length=20,
        choices=NOTIFICATION_TYPES
    )

    is_read = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title