from django.contrib import admin
from .models import (
    ExamCategory,
    Exam,
    EligibilityRule
)

admin.site.register(ExamCategory)
admin.site.register(Exam)
admin.site.register(EligibilityRule)