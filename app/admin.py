from django.contrib import admin

from .models import ScanLog


@admin.register(ScanLog)
class ScanLogAdmin(admin.ModelAdmin):
    list_display = ("prediction", "score", "created_at")
    search_fields = ("prediction", "email_text")
    ordering = ("-created_at",)
