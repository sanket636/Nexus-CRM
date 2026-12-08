from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'assigned_to',
        'employee',
        'customer',
        'lead',
        'priority',
        'status',
        'start_date',
        'due_date',
        'created_at',
    )

    list_filter = (
        'priority',
        'status',
        'start_date',
        'due_date',
    )

    search_fields = (
        'title',
        'description',
        'assigned_to__username',
        'employee__first_name',
        'employee__last_name',
        'customer__company_name',
        'lead__company_name',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
        'completed_at',
    )

    ordering = ('due_date', '-created_at')

    list_per_page = 20