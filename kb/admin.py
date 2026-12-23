from django.contrib import admin

from .models import KBEntry, QueryLog


@admin.register(KBEntry)
class KBEntryAdmin(admin.ModelAdmin):
    list_display = ("question", "category", "created_at")
    list_filter = ("category",)
    search_fields = ("question", "answer")


@admin.register(QueryLog)
class QueryLogAdmin(admin.ModelAdmin):
    list_display = ("company", "search_term", "results_count", "queried_at")
    list_filter = ("company",)
