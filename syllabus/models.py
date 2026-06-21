from django.db import models
from exams.models import Exam


class Syllabus(models.Model):

    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE,
        related_name='syllabus'
    )

    subject = models.CharField(
        max_length=200
    )

    topics = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"{self.exam.job_title} - "
            f"{self.subject}"
        )