from django.db import models
from exams.models import Exam


class Cutoff(models.Model):

    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE,
        related_name='cutoffs'
    )

    year = models.PositiveIntegerField()

    general = models.PositiveIntegerField()

    obc = models.PositiveIntegerField()

    ews = models.PositiveIntegerField()

    sc = models.PositiveIntegerField()

    st = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.exam.job_title} - {self.year}"