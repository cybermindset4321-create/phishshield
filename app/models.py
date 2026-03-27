from django.db import models


class ScanLog(models.Model):
    email_text = models.TextField()
    prediction = models.CharField(max_length=32)
    score = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.prediction} ({self.score})"
