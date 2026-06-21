from django.db import models
from exams.models import Exam


class PreparationRoadmap(models.Model):

    exam = models.OneToOneField(
        Exam,
        on_delete=models.CASCADE,
        related_name='roadmap'
    )

    month_1 = models.TextField()

    month_2 = models.TextField()

    month_3 = models.TextField()

    revision_plan = models.TextField()

    mock_test_strategy = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return (
            f"{self.exam.job_title} Roadmap"
        )