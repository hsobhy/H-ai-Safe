
from django.contrib import admin
from .models import Threat, SafetyTip, Category


@admin.register(Threat)
class ThreatAdmin(admin.ModelAdmin):
    list_display = ("threat_id", "name", "category", "severity")
    search_fields = ("name", "category")
    list_filter = ("category", "severity")


@admin.register(SafetyTip)
class SafetyTipAdmin(admin.ModelAdmin):
    list_display = ("tip_id", "title", "category")
    search_fields = ("title", "category")
    list_filter = ("category",)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
