from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

from .models import Employee


@login_required
def employee_list(request):

    employees = Employee.objects.select_related(
        'assigned_manager', 'user_account'
    ).all()

    search_query = request.GET.get('search', '')

    if search_query:
        employees = employees.filter(
            Q(employee_id__icontains=search_query) |
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(phone__icontains=search_query) |
            Q(department__icontains=search_query) |
            Q(designation__icontains=search_query)
        )

    context = {
        'employees': employees,
        'search_query': search_query,
        'total_employees': Employee.objects.count(),
    }

    return render(request, 'employees/employee_list.html', context)


@login_required
def employee_create(request):

    if request.method == 'POST':
        try:
            employee = Employee(
                employee_id=request.POST.get('employee_id'),
                first_name=request.POST.get('first_name'),
                last_name=request.POST.get('last_name'),
                email=request.POST.get('email'),
                phone=request.POST.get('phone'),
                alternate_phone=request.POST.get('alternate_phone', ''),
                department=request.POST.get('department'),
                designation=request.POST.get('designation'),
                employment_type=request.POST.get('employment_type'),
                status=request.POST.get('status', 'ACTIVE'),
                joining_date=request.POST.get('joining_date'),
                salary=request.POST.get('salary') or 0,
                address=request.POST.get('address', ''),
                notes=request.POST.get('notes', ''),
                assigned_manager=request.user,
            )

            employee.full_clean()
            employee.save()

            messages.success(request, 'Employee added successfully!')
            return redirect('employee_list')

        except Exception as e:
            messages.error(request, f'Unable to add employee: {e}')

    return render(request, 'employees/employee_form.html')


@login_required
def employee_detail(request, pk):

    employee = get_object_or_404(Employee, pk=pk)

    return render(
        request,
        'employees/employee_detail.html',
        {'employee': employee}
    )


@login_required
def employee_update(request, pk):

    employee = get_object_or_404(Employee, pk=pk)

    if request.method == 'POST':
        try:
            employee.employee_id = request.POST.get('employee_id')
            employee.first_name = request.POST.get('first_name')
            employee.last_name = request.POST.get('last_name')
            employee.email = request.POST.get('email')
            employee.phone = request.POST.get('phone')
            employee.alternate_phone = request.POST.get('alternate_phone', '')
            employee.department = request.POST.get('department')
            employee.designation = request.POST.get('designation')
            employee.employment_type = request.POST.get('employment_type')
            employee.status = request.POST.get('status')
            employee.joining_date = request.POST.get('joining_date')
            employee.salary = request.POST.get('salary') or 0
            employee.address = request.POST.get('address', '')
            employee.notes = request.POST.get('notes', '')

            employee.full_clean()
            employee.save()

            messages.success(request, 'Employee updated successfully!')
            return redirect('employee_list')

        except Exception as e:
            messages.error(request, f'Unable to update employee: {e}')

    return render(
        request,
        'employees/employee_form.html',
        {'employee': employee}
    )


@login_required
def employee_delete(request, pk):

    employee = get_object_or_404(Employee, pk=pk)

    if request.method == 'POST':
        employee.delete()

        messages.success(request, 'Employee deleted successfully!')
        return redirect('employee_list')

    return render(
        request,
        'employees/employee_confirm_delete.html',
        {'employee': employee}
    )