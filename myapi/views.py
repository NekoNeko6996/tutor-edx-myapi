from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.core.paginator import Paginator, EmptyPage
from openedx.core.djangoapps.content.course_overviews.models import CourseOverview

class CourseList(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        q       = request.GET.get("q", "")
        org     = request.GET.get("org", "")
        after   = request.GET.get("after", "")   # yyyy-mm-dd
        page    = max(int(request.GET.get("page", 1)), 1)
        per     = min(max(int(request.GET.get("page_size", 20)), 1), 100)

        qs = CourseOverview.objects.all()
        if q:
            qs = qs.filter(title__icontains=q)
        if org:
            qs = qs.filter(org__iexact=org)
        if after:
            qs = qs.filter(start__gte=after)

        qs = qs.order_by("-start")
        paginator = Paginator(qs, per)
        try:
            page_obj = paginator.page(page)
        except EmptyPage:
            page_obj = paginator.page(paginator.num_pages or 1)

        results = page_obj.object_list.values("id", "org", "number", "title", "start")
        return Response({
            "count": paginator.count,
            "page": page_obj.number,
            "page_size": per,
            "results": list(results),
        })
