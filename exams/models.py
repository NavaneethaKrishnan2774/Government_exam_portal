from django.db import models
from accounts.models import User
from datetime import date


class ExamCategory(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.name


class Exam(models.Model):

    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    )

    category = models.ForeignKey(
        ExamCategory,
        on_delete=models.CASCADE,
        related_name='exams'
    )

    job_title = models.CharField(
        max_length=255
    )

    eligibility_criteria = models.TextField()

    job_description = models.TextField()

    salary = models.CharField(
        max_length=100
    )

    rounds = models.TextField(
        help_text="Prelims, Mains, Interview"
    )

    topics = models.TextField(
        help_text="Reasoning, Aptitude, English, GK"
    )

    exam_date = models.DateField(
        null=True,
        blank=True
    )

    apply_deadline = models.DateField(
        null=True,
        blank=True
    )

    apply_link = models.URLField()

    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='APPROVED'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    @property
    def days_remaining(self):

        if not self.exam_date:
            return None

        return (
            self.exam_date - date.today()
        ).days

    def __str__(self):
        return self.job_title


class EligibilityRule(models.Model):

    exam = models.OneToOneField(
        Exam,
        on_delete=models.CASCADE,
        related_name='eligibility_rule'
    )

    min_age = models.PositiveIntegerField()

    max_age = models.PositiveIntegerField()

    qualification = models.CharField(
        max_length=200
    )

    state_requirement = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    category_requirement = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.exam.job_title} Eligibility"