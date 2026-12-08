from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):

    list_display = (
        'company_name',
        'contact_person',
        'email',
        'phone',
        'status',
        'source',
        'assigned_to',
        'created_at',
    )

    list_filter = (
        'status',
        'source',
        'industry',
        'created_at',
    )

    search_fields = (
        'company_name',
        'contact_person',
        'email',
        'phone',
        'city',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    ordering = ('-created_at',)

    list_per_page = 20