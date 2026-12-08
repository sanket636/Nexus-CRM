from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    list_display = (
        'employee_id',
        'first_name',
        'last_name',
        'email',
        'phone',
        'department',
        'designation',
        'employment_type',
        'status',
        'joining_date',
    )

    list_filter = (
        'department',
        'employment_type',
        'status',
        'joining_date',
    )

    search_fields = (
        'employee_id',
        'first_name',
        'last_name',
        'email',
        'phone',
        'department',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    ordering = ('-created_at',)

    list_per_page = 20