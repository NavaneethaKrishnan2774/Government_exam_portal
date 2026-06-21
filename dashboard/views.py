from datetime import date

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from profiles.models import UserProfile
from exams.models import Exam
from applications.models import UserApplication


class DashboardSummaryView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        user = request.user

        profile = UserProfile.objects.get(
            user=user
        )

        eligible_exams = Exam.objects.count()

        applied_exams = (
            UserApplication.objects
            .filter(user=user)
            .count()
        )

        prelims_cleared = (
            UserApplication.objects
            .filter(
                user=user,
                status='PRELIMS_CLEARED'
            )
            .count()
        )

        mains_cleared = (
            UserApplication.objects
            .filter(
                user=user,
                status='MAINS_CLEARED'
            )
            .count()
        )

        interview_cleared = (
            UserApplication.objects
            .filter(
                user=user,
                status='INTERVIEW_CLEARED'
            )
            .count()
        )

        selected = (
            UserApplication.objects
            .filter(
                user=user,
                status='SELECTED'
            )
            .count()
        )

        failed = (
            UserApplication.objects
            .filter(
                user=user,
                status='FAILED'
            )
            .count()
        )

        return Response({

            "name": user.name,

            "age": profile.age,

            "qualification":
            profile.qualification,

            "eligible_exams":
            eligible_exams,

            "applied_exams":
            applied_exams,

            "prelims_cleared":
            prelims_cleared,

            "mains_cleared":
            mains_cleared,

            "interview_cleared":
            interview_cleared,

            "selected":
            selected,

            "failed":
            failed
        })
    
class UpcomingExamsView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        applications = (
            UserApplication.objects
            .filter(
                user=request.user
            )
            .select_related('exam')
        )

        data = []

        for app in applications:

            if app.exam.exam_date:

                days_remaining = (
                    app.exam.exam_date
                    - date.today()
                ).days

                data.append({

                    "exam_name":
                    app.exam.job_title,

                    "exam_date":
                    app.exam.exam_date,

                    "days_remaining":
                    days_remaining,

                    "status":
                    app.status
                })

        return Response(data)