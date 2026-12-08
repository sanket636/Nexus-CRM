from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from django.urls import reverse

from .models import Task
from employees.models import Employee
from customers.models import Customer
from leads.models import Lead
from notifications.utils import create_notification

User = get_user_model()


def get_form_context(task=None):
    return {
        'task': task,
        'users': User.objects.filter(is_active=True),
        'employees': Employee.objects.all(),
        'customers': Customer.objects.all(),
        'leads': Lead.objects.all(),
    }


@login_required
def task_list(request):

    tasks = Task.objects.select_related(
        'assigned_to', 'employee', 'customer', 'lead', 'created_by'
    ).all()

    search_query = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')
    priority_filter = request.GET.get('priority', '')

    if search_query:
        tasks = tasks.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(employee__first_name__icontains=search_query) |
            Q(employee__last_name__icontains=search_query) |
            Q(customer__company_name__icontains=search_query) |
            Q(lead__company_name__icontains=search_query)
        )

    if status_filter:
        tasks = tasks.filter(status=status_filter)

    if priority_filter:
        tasks = tasks.filter(priority=priority_filter)

    context = {
        'tasks': tasks,
        'search_query': search_query,
        'status_filter': status_filter,
        'priority_filter': priority_filter,
        'total_tasks': Task.objects.count(),
        'pending_tasks': Task.objects.filter(status='PENDING').count(),
        'completed_tasks': Task.objects.filter(status='COMPLETED').count(),
        'priority_choices': Task.PRIORITY_CHOICES,
        'status_choices': Task.STATUS_CHOICES,
    }

    return render(request, 'tasks/task_list.html', context)


@login_required
def task_create(request):

    if request.method == 'POST':
        try:
            task = Task(
                title=request.POST.get('title'),
                description=request.POST.get('description', ''),
                assigned_to_id=request.POST.get('assigned_to') or None,
                employee_id=request.POST.get('employee') or None,
                customer_id=request.POST.get('customer') or None,
                lead_id=request.POST.get('lead') or None,
                priority=request.POST.get('priority'),
                status=request.POST.get('status'),
                start_date=request.POST.get('start_date'),
                due_date=request.POST.get('due_date'),
                created_by=request.user,
            )

            if task.status == 'COMPLETED':
                task.completed_at = timezone.now()

            task.full_clean()
            task.save()

            # Automatic notification for assigned user
            if task.assigned_to:
                create_notification(
                    recipient=task.assigned_to,
                    title='New Task Assigned',
                    message=f'You have been assigned a new task: {task.title}',
                    notification_type='TASK',
                    related_url=reverse('task_detail', args=[task.pk])
                )

            messages.success(request, 'Task created successfully!')
            return redirect('task_list')

        except Exception as e:
            messages.error(request, f'Unable to create task: {e}')

    return render(
        request,
        'tasks/task_form.html',
        get_form_context()
    )


@login_required
def task_detail(request, pk):

    task = get_object_or_404(Task, pk=pk)

    return render(
        request,
        'tasks/task_detail.html',
        {'task': task}
    )


@login_required
def task_update(request, pk):

    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        try:

            # Store previous assigned user
            previous_assigned_to_id = task.assigned_to_id

            task.title = request.POST.get('title')
            task.description = request.POST.get('description', '')
            task.assigned_to_id = request.POST.get('assigned_to') or None
            task.employee_id = request.POST.get('employee') or None
            task.customer_id = request.POST.get('customer') or None
            task.lead_id = request.POST.get('lead') or None
            task.priority = request.POST.get('priority')
            task.status = request.POST.get('status')
            task.start_date = request.POST.get('start_date')
            task.due_date = request.POST.get('due_date')

            if task.status == 'COMPLETED' and not task.completed_at:
                task.completed_at = timezone.now()

            elif task.status != 'COMPLETED':
                task.completed_at = None

            task.full_clean()
            task.save()

            # Send notification only when assigned user changes
            if (
                task.assigned_to and
                task.assigned_to_id != previous_assigned_to_id
            ):
                create_notification(
                    recipient=task.assigned_to,
                    title='Task Assigned to You',
                    message=f'A task has been assigned to you: {task.title}',
                    notification_type='TASK',
                    related_url=reverse('task_detail', args=[task.pk])
                )

            messages.success(request, 'Task updated successfully!')
            return redirect('task_list')

        except Exception as e:
            messages.error(request, f'Unable to update task: {e}')

    return render(
        request,
        'tasks/task_form.html',
        get_form_context(task)
    )


@login_required
def task_delete(request, pk):

    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully!')
        return redirect('task_list')

    return render(
        request,
        'tasks/task_confirm_delete.html',
        {'task': task}
    )