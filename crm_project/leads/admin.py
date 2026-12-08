from django.contrib import admin

# Register your models here.from django.contrib import admin
from .models import Lead


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):

    list_display = (
        'company_name',
        'contact_person',
        'email',
        'phone',
        'status',
        'priority',
        'source',
        'assigned_to',
        'created_at',
    )

    list_filter = (
        'status',
        'priority',
        'source',
        'industry',
        'created_at',
    )

    search_fields = (
        'company_name',
        'contact_person',
        'email',
        'phone',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    ordering = ('-created_at',)

    list_per_page = 20