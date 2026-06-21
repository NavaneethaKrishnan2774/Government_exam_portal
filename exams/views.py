from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Exam, ExamCategory
from .serializers import (
    ExamSerializer,
    ExamCategorySerializer
)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Exam
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from profiles.models import UserProfile
from .models import EligibilityRule
from .utils import check_eligibility


class CategoryListView(
    generics.ListAPIView
):

    queryset = ExamCategory.objects.all()

    serializer_class = (
        ExamCategorySerializer
    )


class ExamListView(
    generics.ListAPIView
):

    queryset = Exam.objects.filter(
        status='APPROVED'
    )

    serializer_class = ExamSerializer


class ExamDetailView(
    generics.RetrieveAPIView
):

    queryset = Exam.objects.filter(
        status='APPROVED'
    )

    serializer_class = ExamSerializer


class ExamCreateView(
    generics.CreateAPIView
):

    queryset = Exam.objects.all()

    serializer_class = ExamSerializer

    permission_classes = [
        IsAuthenticated
    ]

    def perform_create(
        self,
        serializer
    ):

        serializer.save(
            created_by=self.request.user,
            status='PENDING'
        )

class ApproveExamView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):

        if request.user.role != 'ADMIN':
            return Response(
                {"error": "Permission denied"},
                status=403
            )

        exam = Exam.objects.get(pk=pk)

        exam.status = 'APPROVED'
        exam.save()

        return Response({
            "message": "Exam approved"
        })
    
class RejectExamView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):

        if request.user.role != 'ADMIN':
            return Response(
                {"error": "Permission denied"},
                status=403
            )

        exam = Exam.objects.get(pk=pk)

        exam.status = 'REJECTED'
        exam.save()

        return Response({
            "message": "Exam rejected"
        })
    
class PendingExamListView(
    generics.ListAPIView
):

    serializer_class = ExamSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Exam.objects.filter(
            status='PENDING'
        )
    
class RecommendationView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        profile = UserProfile.objects.get(
            user=request.user
        )

        recommendations = []

        rules = (
            EligibilityRule.objects
            .select_related('exam')
            .all()
        )

        for rule in rules:

            result = check_eligibility(
                profile,
                rule
            )

            recommendations.append({
                "exam_id": rule.exam.id,
                "exam_name": rule.exam.job_title,
                "eligible": result["eligible"],
                "reason": result["reason"]
            })

        return Response(
            recommendations
        )