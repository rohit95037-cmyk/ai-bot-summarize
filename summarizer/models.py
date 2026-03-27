from django.db import models

class SummaryTask(models.Model):  # Check this name!
    url = models.URLField()
    title = models.CharField(max_length=255, blank=True, null=True)
    summary_text = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Summary of {self.url}"