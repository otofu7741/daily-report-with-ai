from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/ai-summary/", include("ai_summary.urls")),
    path("user/", include("user.urls")),
]
