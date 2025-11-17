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
    report_id = models.ForeignKey(Report, on_delete=models.CASCADE)
    is_read = models.BooleanField(default=False)
    type = models.IntegerField(choices=SummaryTypeChoices.choices)

    def __str__(self):
        return f"AISummary {self.id} for Report {self.report_id_id}"
