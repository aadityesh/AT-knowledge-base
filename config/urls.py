from django.contrib import admin
from django.urls import include, path

from kb.views import KBQueryView, UsageSummaryView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("accounts.urls")),
    path("api/kb/query/", KBQueryView.as_view(), name="kb-query"),
    path("api/admin/usage-summary/", UsageSummaryView.as_view(), name="usage-summary"),
]
