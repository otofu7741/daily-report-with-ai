from django.db import models
from report.models import Report


class AISummary(models.Model):
    class SummaryTypeChoices(models.IntegerChoices):
        WEEKLY = 0, "Weekly"
        MONTHLY = 1, "Monthly"

    summary = models.CharField(max_length=500)
    next_step = models.CharField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    start_date = models.DateField()
    end_date = models.DateField()
    user_id = models.IntegerField()
    is_read = models.BooleanField(default=False)
    type = models.IntegerField(choices=SummaryTypeChoices.choices)

    def __str__(self):
        return f"AISummary {self.id} type {self.type} start {self.start_date} - end {self.end_date} for user {self.user_id}"
