from django.db import models

# Create your models here.


class DownloadStats(models.Model):
    total_downloads = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"إجمالي التحميلات: {self.total_downloads}"

    class Meta:
        verbose_name = "إحصائيات التحميل"
        verbose_name_plural = "إحصائيات التحميل"