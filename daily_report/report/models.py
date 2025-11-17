from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class Report(models.Model):
    """日報モデル contents_set と関連付け 一つの日報につき、最大5つの ContentSet"""

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()  # 日報の日付
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Report by {self.user} on {self.date}"


class ContentSet(models.Model):
    """日報の内容セットモデル 日報ごとに最大5つ"""

    report = models.ForeignKey(Report, related_name="content_sets", on_delete=models.CASCADE)
    free_text = models.CharField(
        max_length=300,
        blank=True,
        help_text="自由記述欄。300文字以内で入力してください。",
        default="",
    )

    def __str__(self):
        return f"ContentSet for {self.report} - {self.free_text[:20]}"
