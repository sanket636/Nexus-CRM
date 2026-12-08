from django.contrib import admin
from .models import FollowUp


@admin.register(FollowUp)
class FollowUpAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'customer',
        'lead',
        'followup_type',
        'followup_date',
        'assigned_to',
        'status',
        'priority',
    )

    list_filter = (
        'followup_type',
        'status',
        'priority',
        'followup_date',
    )

    search_fields = (
        'title',
        'customer__company_name',
        'lead__company_name',
        'description',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    ordering = ('followup_date',)

    list_per_page = 20