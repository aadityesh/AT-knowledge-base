from django.db import transaction
from django.db.models import Count, Q
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import KBEntry, QueryLog
from .permissions import IsAdminUser
from .serializers import KBEntrySerializer


class KBQueryView(APIView):
    def post(self, request):
        search = request.data.get("search")
        if not isinstance(search, str) or not search.strip():
            return Response(
                {"search": ["This field is required and cannot be blank."]},
                status=status.HTTP_400_BAD_REQUEST,
            )
        search = search.strip()[:255]
        company = request.user.company

        with transaction.atomic():
            entries = list(
                KBEntry.objects.filter(
                    Q(question__icontains=search) | Q(answer__icontains=search)
                ).order_by("id")
            )
            QueryLog.objects.create(
                company=company,
                search_term=search,
                results_count=len(entries),
            )

        return Response(
            {
                "search": search,
                "count": len(entries),
                "results": KBEntrySerializer(entries, many=True).data,
            }
        )


class UsageSummaryView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        total = QueryLog.objects.aggregate(total=Count("id"))["total"]
        active_companies = QueryLog.objects.values("company").distinct().count()
        top_terms = (
            QueryLog.objects.values("search_term")
            .annotate(count=Count("id"))
            .order_by("-count")[:5]
        )

        return Response(
            {
                "total_queries": total,
                "active_companies": active_companies,
                "top_search_terms": list(top_terms),
            }
        )
