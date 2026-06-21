from django.db import models
from accounts.models import User
from exams.models import Exam


class UserApplication(models.Model):

    STATUS_CHOICES = (
        ('APPLIED', 'Applied'),
        ('PRELIMS_CLEARED', 'Prelims Cleared'),
        ('MAINS_CLEARED', 'Mains Cleared'),
        ('INTERVIEW_CLEARED', 'Interview Cleared'),
        ('SELECTED', 'Selected'),
        ('FAILED', 'Failed'),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE
    )

    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default='APPLIED'
    )

    applied_date = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = (
            'user',
            'exam'
        )

    def __str__(self):
        return f"{self.user.name} - {self.exam.job_title}"


class ActivityLog(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    action = models.CharField(
        max_length=255
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.action