
from django.contrib import admin
from .models import DownloadStats

@admin.register(DownloadStats)
class DownloadStatsAdmin(admin.ModelAdmin):
    # منع إضافة سجلات جديدة (نريد سجلاً واحداً فقط للعداد)
    def has_add_permission(self, request):
        return not DownloadStats.objects.exists()
    
    list_display = ('total_downloads',)