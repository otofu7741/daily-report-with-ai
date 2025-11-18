# ListAPIViewを使ったシンプルな一覧取得APIのURL設定
from django.urls import path

from .views import AISummaryListView

urlpatterns = [
    path("", AISummaryListView.as_view(), name="ai-summary-list"),
]
