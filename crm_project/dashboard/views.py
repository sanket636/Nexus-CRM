from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from customers.models import Customer
from leads.models import Lead
from employees.models import Employee
from tasks.models import Task
from notifications.models import Notification


@login_required
def dashboard_view(request):

    # Dashboard Statistics
    total_customers = Customer.objects.count()
    total_leads = Lead.objects.count()
    total_employees = Employee.objects.count()

    pending_tasks = Task.objects.exclude(
        status__in=['COMPLETED', 'CANCELLED']
    ).count()

    # User Notifications
    user_notifications = Notification.objects.filter(
        recipient=request.user
    )

    total_notifications = user_notifications.count()

    unread_notifications = user_notifications.filter(
        is_read=False
    ).count()

    recent_notifications = user_notifications[:5]

    # Dashboard Context
    context = {
        'total_customers': total_customers,
        'total_leads': total_leads,
        'total_employees': total_employees,
        'pending_tasks': pending_tasks,

        'total_notifications': total_notifications,
        'unread_notifications': unread_notifications,
        'recent_notifications': recent_notifications,
    }

    return render(request, 'dashboard/index.html', context)