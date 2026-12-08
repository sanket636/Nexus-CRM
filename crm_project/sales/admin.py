from django.contrib import admin
from .models import Sale


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):

    list_display = (
        'sale_id',
        'product_name',
        'customer',
        'quantity',
        'total_amount',
        'sale_date',
        'status',
        'payment_status',
    )

    list_filter = (
        'status',
        'payment_status',
        'sale_date',
    )

    search_fields = (
        'sale_id',
        'product_name',
        'customer__company_name',
    )

    readonly_fields = (
        'total_amount',
        'created_at',
        'updated_at',
    )

    ordering = ('-sale_date',)
    list_per_page = 20