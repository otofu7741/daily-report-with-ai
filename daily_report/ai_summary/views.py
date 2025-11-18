from rest_framework.generics import ListAPIView
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.permissions import IsAuthenticated

from .models import AISummary
from .serializers import AISummaryQuerySerializer, AISummarySerializer


# このAPI専用のページネーション設定
class AISummaryPagination(LimitOffsetPagination):
    default_limit = 10  # デフォルトの取得件数


class AISummaryListView(ListAPIView):
    serializer_class = AISummarySerializer
    pagination_class = AISummaryPagination
    permission_classes = [IsAuthenticated]  # 認証済みのみ利用可能

    def get_queryset(self):
        # クエリパラメータをシリアライザーでバリデーション
        query_serializer = AISummaryQuerySerializer(data=self.request.query_params)
        query_serializer.is_valid(raise_exception=True)
        validated = query_serializer.validated_data

        queryset = AISummary.objects.filter(user_id=self.request.user.id)
        type_param = validated.get("type")
        if type_param == "week":
            queryset = queryset.filter(type=AISummary.SummaryTypeChoices.WEEKLY)
        elif type_param == "month":
            queryset = queryset.filter(type=AISummary.SummaryTypeChoices.MONTHLY)
        return queryset
