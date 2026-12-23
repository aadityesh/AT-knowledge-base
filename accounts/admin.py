from django.contrib import admin

from .models import Company


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("company_name", "user", "role", "created_at")
    list_filter = ("role",)
    readonly_fields = ("api_key",)
