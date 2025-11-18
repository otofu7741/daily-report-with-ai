from rest_framework import serializers

from .models import AISummary


# レスポンス用フィールドを明示的に定義するシリアライザー
class AISummarySerializer(serializers.ModelSerializer):
    start = serializers.DateField(source="start_date")
    end = serializers.DateField(source="end_date")
    title = serializers.SerializerMethodField()
    type = serializers.SerializerMethodField()

    class Meta:
        model = AISummary
        # 必要なフィールドだけを指定
        fields = [
            "id",
            "type",
            "title",
            "start",
            "end",
            "summary",
            "next_step",
            "created_at",
            "updated_at",
            "is_read",
        ]

    def get_title(self, obj):
        if obj.type == AISummary.SummaryTypeChoices.WEEKLY:
            # Jan.1 - Jan.7 (2025-W20)のようにフォーマットする
            return f"{obj.start_date.strftime('%b.%d')} - {obj.end_date.strftime('%b.%d (%Y-W%W)')}"
        elif obj.type == AISummary.SummaryTypeChoices.MONTHLY:
            # January 2025のようにフォーマットする
            return obj.start_date.strftime("%B %Y")

    def get_type(self, obj):
        # typeフィールドの表示名を取得。`week`か`month`を返す
        if obj.type == AISummary.SummaryTypeChoices.WEEKLY:
            return "week"
        elif obj.type == AISummary.SummaryTypeChoices.MONTHLY:
            return "month"


# limit, offset, type をクエリパラメータとして受け取るためのシリアライザー
class AISummaryQuerySerializer(serializers.Serializer):
    limit = serializers.IntegerField(required=False, min_value=1, default=20)
    offset = serializers.IntegerField(required=False, min_value=0, default=0)
    type = serializers.ChoiceField(choices=["week", "month"], required=False)
