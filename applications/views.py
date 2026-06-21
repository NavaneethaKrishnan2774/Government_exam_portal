from datetime import date

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics

from exams.models import Exam

from .models import (
    UserApplication,
    ActivityLog
)

from .serializers import (
    UserApplicationSerializer,
    ActivityLogSerializer
)
class ApplyExamView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def post(self, request):

        exam_id = request.data.get(
            'exam_id'
        )

        exam = Exam.objects.get(
            id=exam_id
        )

        if UserApplication.objects.filter(
            user=request.user,
            exam=exam
        ).exists():

            return Response({
                "message":
                "Already Applied"
            })

        application = (
            UserApplication.objects.create(
                user=request.user,
                exam=exam
            )
        )

        ActivityLog.objects.create(
            user=request.user,
            action=f"Applied for {exam.job_title}"
        )

        return Response({
            "message":
            "Application Submitted"
        })
class MyApplicationsView(
    generics.ListAPIView
):

    serializer_class = (
        UserApplicationSerializer
    )

    permission_classes = [
        IsAuthenticated
    ]

    def get_queryset(self):

        return UserApplication.objects.filter(
            user=self.request.user
        )
    
class UpdateApplicationStatusView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def put(
        self,
        request,
        pk
    ):

        application = (
            UserApplication.objects.get(
                id=pk,
                user=request.user
            )
        )

        new_status = request.data.get(
            'status'
        )

        application.status = (
            new_status
        )

        application.save()

        ActivityLog.objects.create(
            user=request.user,
            action=
            f"{application.exam.job_title} : {new_status}"
        )

        return Response({
            "message":
            "Status Updated"
        })
    
class ActivityView(
    generics.ListAPIView
):

    serializer_class = (
        ActivityLogSerializer
    )

    permission_classes = [
        IsAuthenticated
    ]

    def get_queryset(self):

        return ActivityLog.objects.filter(
            user=self.request.user
        ).order_by(
            '-created_at'
        )