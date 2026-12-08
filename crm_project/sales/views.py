from decimal import Decimal, InvalidOperation

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.db.models import Q, Sum
from django.core.exceptions import ValidationError
from django.utils.dateparse import parse_date
from django.urls import reverse

from .models import Sale
from customers.models import Customer
from leads.models import Lead
from notifications.utils import create_notification

User = get_user_model()


# =====================================================
# SALES LIST
# =====================================================

@login_required
def sale_list(request):

    sales = Sale.objects.select_related(
        'customer',
        'lead',
        'assigned_to',
        'created_by'
    ).all()

    search_query = request.GET.get('search', '').strip()
    status_filter = request.GET.get('status', '')
    payment_filter = request.GET.get('payment_status', '')

    if search_query:
        sales = sales.filter(
            Q(sale_id__icontains=search_query) |
            Q(product_name__icontains=search_query) |
            Q(customer__company_name__icontains=search_query)
        )

    if status_filter:
        sales = sales.filter(status=status_filter)

    if payment_filter:
        sales = sales.filter(payment_status=payment_filter)

    context = {
        'sales': sales,
        'search_query': search_query,
        'status_filter': status_filter,
        'payment_filter': payment_filter,

        'total_sales': Sale.objects.count(),

        'total_revenue': Sale.objects.filter(
            status='COMPLETED'
        ).aggregate(
            total=Sum('total_amount')
        )['total'] or Decimal('0.00'),

        'pending_sales': Sale.objects.filter(
            status='PENDING'
        ).count(),

        'completed_sales': Sale.objects.filter(
            status='COMPLETED'
        ).count(),

        'status_choices': Sale.STATUS_CHOICES,
        'payment_choices': Sale.PAYMENT_STATUS_CHOICES,
    }

    return render(request, 'sales/sale_list.html', context)


# =====================================================
# CREATE SALE
# =====================================================

@login_required
def sale_create(request):

    if request.method == 'POST':

        try:

            quantity = int(request.POST.get('quantity') or 0)

            unit_price = Decimal(
                request.POST.get('unit_price') or '0'
            )

            if quantity <= 0:
                raise ValidationError('Quantity must be greater than zero.')

            if unit_price < 0:
                raise ValidationError('Unit price cannot be negative.')

            sale = Sale(

                sale_id=request.POST.get('sale_id'),

                customer_id=request.POST.get('customer') or None,

                lead_id=request.POST.get('lead') or None,

                assigned_to_id=request.POST.get('assigned_to') or None,

                product_name=request.POST.get('product_name'),

                description=request.POST.get('description', ''),

                quantity=quantity,

                unit_price=unit_price,

                total_amount=quantity * unit_price,

                sale_date=parse_date(request.POST.get('sale_date') or ''),

                expected_delivery_date=parse_date(
                    request.POST.get('expected_delivery_date') or ''
                ),

                status=request.POST.get('status'),

                payment_status=request.POST.get('payment_status'),

                notes=request.POST.get('notes', ''),

                created_by=request.user,

            )

            sale.full_clean()
            sale.save()

            # Automatic notification for assigned user
            if sale.assigned_to:
                create_notification(
                    recipient=sale.assigned_to,
                    title='New Sale Assigned',
                    message=(
                        f'A new sale has been assigned to you: '
                        f'{sale.sale_id} - {sale.product_name}'
                    ),
                    notification_type='SALE',
                    related_url=reverse('sale_detail', args=[sale.pk])
                )

            messages.success(request, 'Sale created successfully!')

            return redirect('sale_list')

        except (ValueError, TypeError, InvalidOperation, ValidationError) as e:

            messages.error(request, f'Unable to create sale: {e}')

        except Exception as e:

            messages.error(request, f'Unable to create sale: {e}')

    context = {

        'customers': Customer.objects.all(),

        'leads': Lead.objects.all(),

        'users': User.objects.filter(is_active=True),

        'status_choices': Sale.STATUS_CHOICES,

        'payment_choices': Sale.PAYMENT_STATUS_CHOICES,

    }

    return render(request, 'sales/sale_form.html', context)


# =====================================================
# SALE DETAIL
# =====================================================

@login_required
def sale_detail(request, pk):

    sale = get_object_or_404(
        Sale.objects.select_related(
            'customer',
            'lead',
            'assigned_to',
            'created_by'
        ),
        pk=pk
    )

    return render(
        request,
        'sales/sale_detail.html',
        {'sale': sale}
    )


# =====================================================
# UPDATE SALE
# =====================================================

@login_required
def sale_update(request, pk):

    sale = get_object_or_404(Sale, pk=pk)

    if request.method == 'POST':

        try:

            # Store previously assigned user
            previous_assigned_to_id = sale.assigned_to_id

            quantity = int(request.POST.get('quantity') or 0)

            unit_price = Decimal(
                request.POST.get('unit_price') or '0'
            )

            if quantity <= 0:
                raise ValidationError('Quantity must be greater than zero.')

            if unit_price < 0:
                raise ValidationError('Unit price cannot be negative.')

            sale.sale_id = request.POST.get('sale_id')

            sale.customer_id = request.POST.get('customer') or None

            sale.lead_id = request.POST.get('lead') or None

            sale.assigned_to_id = request.POST.get('assigned_to') or None

            sale.product_name = request.POST.get('product_name')

            sale.description = request.POST.get('description', '')

            sale.quantity = quantity

            sale.unit_price = unit_price

            sale.total_amount = quantity * unit_price

            sale.sale_date = parse_date(
                request.POST.get('sale_date') or ''
            )

            sale.expected_delivery_date = parse_date(
                request.POST.get('expected_delivery_date') or ''
            )

            sale.status = request.POST.get('status')

            sale.payment_status = request.POST.get('payment_status')

            sale.notes = request.POST.get('notes', '')

            sale.full_clean()
            sale.save()

            # Notify only when assigned user changes
            if (
                sale.assigned_to and
                sale.assigned_to_id != previous_assigned_to_id
            ):
                create_notification(
                    recipient=sale.assigned_to,
                    title='Sale Assigned to You',
                    message=(
                        f'A sale has been assigned to you: '
                        f'{sale.sale_id} - {sale.product_name}'
                    ),
                    notification_type='SALE',
                    related_url=reverse('sale_detail', args=[sale.pk])
                )

            messages.success(request, 'Sale updated successfully!')

            return redirect('sale_list')

        except (ValueError, TypeError, InvalidOperation, ValidationError) as e:

            messages.error(request, f'Unable to update sale: {e}')

        except Exception as e:

            messages.error(request, f'Unable to update sale: {e}')

    context = {

        'sale': sale,

        'customers': Customer.objects.all(),

        'leads': Lead.objects.all(),

        'users': User.objects.filter(is_active=True),

        'status_choices': Sale.STATUS_CHOICES,

        'payment_choices': Sale.PAYMENT_STATUS_CHOICES,

    }

    return render(request, 'sales/sale_form.html', context)


# =====================================================
# DELETE SALE
# =====================================================

@login_required
def sale_delete(request, pk):

    sale = get_object_or_404(Sale, pk=pk)

    if request.method == 'POST':

        sale.delete()

        messages.success(request, 'Sale deleted successfully!')

        return redirect('sale_list')

    return render(
        request,
        'sales/sale_confirm_delete.html',
        {'sale': sale}
    )