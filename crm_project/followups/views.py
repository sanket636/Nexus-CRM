from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from django.core.exceptions import ValidationError
from django.urls import reverse

from .models import FollowUp
from customers.models import Customer
from leads.models import Lead
from notifications.utils import create_notification


User = get_user_model()


def get_form_context(followup=None):
    return {
        'followup': followup,
        'customers': Customer.objects.all(),
        'leads': Lead.objects.all(),
        'employees': User.objects.filter(is_active=True),
    }


@login_required
def followup_list(request):
    followups = FollowUp.objects.select_related(
        'customer', 'lead', 'assigned_to', 'created_by'
    )

    search_query = request.GET.get('search', '').strip()
    status_filter = request.GET.get('status', '')
    priority_filter = request.GET.get('priority', '')

    if search_query:
        followups = followups.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(customer__company_name__icontains=search_query) |
            Q(lead__company_name__icontains=search_query)
        )

    if status_filter:
        followups = followups.filter(status=status_filter)

    if priority_filter:
        followups = followups.filter(priority=priority_filter)

    context = {
        'followups': followups,
        'total_followups': FollowUp.objects.count(),
        'pending_followups': FollowUp.objects.filter(status='PENDING').count(),
        'scheduled_followups': FollowUp.objects.filter(status='SCHEDULED').count(),
        'completed_followups': FollowUp.objects.filter(status='COMPLETED').count(),
        'today_followups': FollowUp.objects.filter(
            followup_date__date=timezone.localdate()
        ).count(),
        'status_choices': FollowUp.STATUS_CHOICES,
        'priority_choices': FollowUp.PRIORITY_CHOICES,
        'search_query': search_query,
        'status_filter': status_filter,
        'priority_filter': priority_filter,
    }

    return render(request, 'followups/followup_list.html', context)


@login_required
def followup_create(request):

    if request.method == 'POST':
        try:
            followup_date = parse_datetime(
                request.POST.get('followup_date', '')
            )

            if not followup_date:
                raise ValidationError(
                    'Please enter a valid follow-up date and time.'
                )

            if timezone.is_naive(followup_date):
                followup_date = timezone.make_aware(followup_date)

            followup = FollowUp(
                title=request.POST.get('title', '').strip(),
                followup_type=request.POST.get('followup_type', 'CALL'),
                followup_date=followup_date,
                status=request.POST.get('status', 'SCHEDULED'),
                priority=request.POST.get('priority', 'MEDIUM'),
                description=request.POST.get('description', '').strip(),
                outcome=request.POST.get('outcome', '').strip(),
                reminder=request.POST.get('reminder') == 'on',
                created_by=request.user,
                customer_id=request.POST.get('customer') or None,
                lead_id=request.POST.get('lead') or None,
                assigned_to_id=request.POST.get('assigned_to') or None,
            )

            followup.full_clean()
            followup.save()

            # Automatic Notification
            if followup.assigned_to:
                create_notification(
                    recipient=followup.assigned_to,
                    title='New Follow-up Assigned',
                    message=(
                        f'A new follow-up has been assigned to you: '
                        f'{followup.title}'
                    ),
                    notification_type='FOLLOWUP',
                    related_url=reverse(
                        'followup_detail',
                        args=[followup.pk]
                    )
                )

            messages.success(
                request,
                'Follow-up created successfully!'
            )

            return redirect('followup_list')

        except (ValidationError, ValueError, TypeError) as e:
            messages.error(
                request,
                f'Unable to create follow-up: {e}'
            )

    context = get_form_context()

    context.update({
        'form_title': 'Add New Follow-up',
        'button_text': 'Create Follow-up',
    })

    return render(
        request,
        'followups/followup_form.html',
        context
    )


@login_required
def followup_detail(request, pk):
    followup = get_object_or_404(
        FollowUp.objects.select_related(
            'customer', 'lead', 'assigned_to', 'created_by'
        ),
        pk=pk
    )

    return render(
        request,
        'followups/followup_detail.html',
        {'followup': followup}
    )


@login_required
def followup_update(request, pk):
    followup = get_object_or_404(FollowUp, pk=pk)

    if request.method == 'POST':
        try:
            # Store previous assigned employee
            previous_assigned_to_id = followup.assigned_to_id

            followup_date = parse_datetime(
                request.POST.get('followup_date', '')
            )

            if not followup_date:
                raise ValidationError(
                    'Please enter a valid follow-up date and time.'
                )

            if timezone.is_naive(followup_date):
                followup_date = timezone.make_aware(followup_date)

            followup.title = request.POST.get('title', '').strip()
            followup.followup_type = request.POST.get(
                'followup_type', 'CALL'
            )
            followup.followup_date = followup_date
            followup.status = request.POST.get('status', 'SCHEDULED')
            followup.priority = request.POST.get('priority', 'MEDIUM')
            followup.description = request.POST.get(
                'description', ''
            ).strip()
            followup.outcome = request.POST.get(
                'outcome', ''
            ).strip()
            followup.reminder = request.POST.get('reminder') == 'on'

            followup.customer_id = request.POST.get('customer') or None
            followup.lead_id = request.POST.get('lead') or None
            followup.assigned_to_id = (
                request.POST.get('assigned_to') or None
            )

            followup.full_clean()
            followup.save()

            # Notification when assigned employee changes
            if (
                followup.assigned_to
                and followup.assigned_to_id != previous_assigned_to_id
            ):
                create_notification(
                    recipient=followup.assigned_to,
                    title='Follow-up Assigned to You',
                    message=(
                        f'A follow-up has been assigned to you: '
                        f'{followup.title}'
                    ),
                    notification_type='FOLLOWUP',
                    related_url=reverse(
                        'followup_detail',
                        args=[followup.pk]
                    )
                )

            messages.success(
                request,
                'Follow-up updated successfully!'
            )

            return redirect('followup_list')

        except (ValidationError, ValueError, TypeError) as e:
            messages.error(
                request,
                f'Unable to update follow-up: {e}'
            )

    context = get_form_context(followup)

    context.update({
        'form_title': 'Edit Follow-up',
        'button_text': 'Update Follow-up',
    })

    return render(
        request,
        'followups/followup_form.html',
        context
    )


@login_required
def followup_delete(request, pk):
    followup = get_object_or_404(FollowUp, pk=pk)

    if request.method == 'POST':
        followup.delete()

        messages.success(
            request,
            'Follow-up deleted successfully!'
        )

        return redirect('followup_list')

    return render(
        request,
        'followups/followup_confirm_delete.html',
        {'followup': followup}
    )