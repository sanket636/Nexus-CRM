from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q

from .models import Notification


@login_required
def notification_list(request):

    notifications = Notification.objects.filter(
        recipient=request.user
    )

    search_query = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')

    if search_query:
        notifications = notifications.filter(
            Q(title__icontains=search_query) |
            Q(message__icontains=search_query)
        )

    if status_filter == 'read':
        notifications = notifications.filter(is_read=True)

    elif status_filter == 'unread':
        notifications = notifications.filter(is_read=False)

    context = {
        'notifications': notifications,
        'total_notifications': Notification.objects.filter(
            recipient=request.user
        ).count(),

        'unread_notifications': Notification.objects.filter(
            recipient=request.user,
            is_read=False
        ).count(),

        'read_notifications': Notification.objects.filter(
            recipient=request.user,
            is_read=True
        ).count(),

        'search_query': search_query,
        'status_filter': status_filter,
    }

    return render(
        request,
        'notifications/notification_list.html',
        context
    )


@login_required
def mark_as_read(request, pk):

    notification = get_object_or_404(
        Notification,
        pk=pk,
        recipient=request.user
    )

    if request.method == 'POST' and not notification.is_read:
        notification.is_read = True
        notification.read_at = timezone.now()

        notification.save(
            update_fields=['is_read', 'read_at', 'updated_at']
        )

        messages.success(request, 'Notification marked as read.')

    return redirect('notification_list')


@login_required
def mark_all_as_read(request):

    if request.method == 'POST':

        Notification.objects.filter(
            recipient=request.user,
            is_read=False
        ).update(
            is_read=True,
            read_at=timezone.now()
        )

        messages.success(
            request,
            'All notifications marked as read.'
        )

    return redirect('notification_list')


@login_required
def delete_notification(request, pk):

    notification = get_object_or_404(
        Notification,
        pk=pk,
        recipient=request.user
    )

    if request.method == 'POST':
        notification.delete()

        messages.success(
            request,
            'Notification deleted successfully.'
        )

    return redirect('notification_list')