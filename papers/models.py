from django.db import models
from exams.models import Exam
from accounts.models import User


class PreviousPaper(models.Model):

    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE,
        related_name='papers'
    )

    year = models.PositiveIntegerField()

    paper_file = models.FileField(
        upload_to='previous_papers/'
    )

    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.exam.job_title} - {self.year}"