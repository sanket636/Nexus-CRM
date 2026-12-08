import json

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count
from django.utils import timezone

from customers.models import Customer
from leads.models import Lead
from employees.models import Employee
from tasks.models import Task
from sales.models import Sale
from followups.models import FollowUp


@login_required
def reports_dashboard(request):

    today = timezone.localdate()
    current_year = today.year

    # Basic Statistics
    total_customers = Customer.objects.count()
    total_leads = Lead.objects.count()
    total_employees = Employee.objects.count()

    total_tasks = Task.objects.count()

    completed_tasks = Task.objects.filter(
        status='COMPLETED'
    ).count()

    pending_tasks = Task.objects.exclude(
        status__in=['COMPLETED', 'CANCELLED']
    ).count()

    total_sales = Sale.objects.count()

    total_revenue = Sale.objects.filter(
        status='COMPLETED'
    ).aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    total_followups = FollowUp.objects.count()

    completed_followups = FollowUp.objects.filter(
        status='COMPLETED'
    ).count()

    # Monthly Sales Revenue
    monthly_sales = Sale.objects.filter(
        status='COMPLETED',
        sale_date__year=current_year
    ).values(
        'sale_date__month'
    ).annotate(
        total=Sum('total_amount')
    )

    monthly_sales_dict = {
        item['sale_date__month']: float(item['total'] or 0)
        for item in monthly_sales
    }

    month_labels = [
        'Jan', 'Feb', 'Mar', 'Apr',
        'May', 'Jun', 'Jul', 'Aug',
        'Sep', 'Oct', 'Nov', 'Dec'
    ]

    monthly_sales_data = [
        monthly_sales_dict.get(month, 0)
        for month in range(1, 13)
    ]

    # Sales Status
    sales_labels = [
        label for value, label in Sale.STATUS_CHOICES
    ]

    sales_counts = [
        Sale.objects.filter(status=value).count()
        for value, label in Sale.STATUS_CHOICES
    ]

    # Lead Status
    lead_labels = [
        label for value, label in Lead.STATUS_CHOICES
    ]

    lead_counts = [
        Lead.objects.filter(status=value).count()
        for value, label in Lead.STATUS_CHOICES
    ]

    # Task Status
    task_labels = [
        label for value, label in Task.STATUS_CHOICES
    ]

    task_counts = [
        Task.objects.filter(status=value).count()
        for value, label in Task.STATUS_CHOICES
    ]

    context = {

        # Basic Statistics
        'total_customers': total_customers,
        'total_leads': total_leads,
        'total_employees': total_employees,

        # Tasks
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,

        # Sales
        'total_sales': total_sales,
        'total_revenue': total_revenue,

        # Follow-ups
        'total_followups': total_followups,
        'completed_followups': completed_followups,

        # Report Date
        'today': today,

        # Chart Data
        'monthly_sales_labels': month_labels,
        'monthly_sales_data': monthly_sales_data,

        'sales_labels': sales_labels,
        'sales_counts': sales_counts,

        'lead_labels': lead_labels,
        'lead_counts': lead_counts,

        'task_labels': task_labels,
        'task_counts': task_counts,
    }

    return render(
        request,
        'crm_reports/reports_dashboard.html',
        context
    )