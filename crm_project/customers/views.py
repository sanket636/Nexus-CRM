from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

from .models import Customer


@login_required
def customer_list(request):
    customers = Customer.objects.select_related('assigned_to').all()

    search_query = request.GET.get('search', '')

    if search_query:
        customers = customers.filter(
            Q(company_name__icontains=search_query) |
            Q(contact_person__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(phone__icontains=search_query) |
            Q(city__icontains=search_query)
        )

    context = {
        'customers': customers,
        'search_query': search_query,
        'total_customers': Customer.objects.count(),
    }

    return render(request, 'customers/customer_list.html', context)


@login_required
def customer_detail(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    return render(
        request,
        'customers/customer_detail.html',
        {'customer': customer}
    )


@login_required
def customer_create(request):
    if request.method == 'POST':
        try:
            customer = Customer(
                company_name=request.POST.get('company_name'),
                contact_person=request.POST.get('contact_person'),
                email=request.POST.get('email'),
                phone=request.POST.get('phone'),
                alternate_phone=request.POST.get('alternate_phone', ''),
                website=request.POST.get('website', ''),
                industry=request.POST.get('industry', ''),
                address=request.POST.get('address', ''),
                city=request.POST.get('city', ''),
                state=request.POST.get('state', ''),
                country=request.POST.get('country', 'India'),
                pincode=request.POST.get('pincode', ''),
                status=request.POST.get('status', 'PROSPECT'),
                source=request.POST.get('source', 'OTHER'),
                notes=request.POST.get('notes', ''),
                assigned_to=request.user,
            )

            customer.full_clean()
            customer.save()

            messages.success(request, 'Customer added successfully!')
            return redirect('customer_list')

        except Exception as e:
            messages.error(request, f'Unable to add customer: {e}')

    return render(request, 'customers/customer_form.html')


@login_required
def customer_update(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    if request.method == 'POST':
        try:
            customer.company_name = request.POST.get('company_name')
            customer.contact_person = request.POST.get('contact_person')
            customer.email = request.POST.get('email')
            customer.phone = request.POST.get('phone')
            customer.alternate_phone = request.POST.get('alternate_phone', '')
            customer.website = request.POST.get('website', '')
            customer.industry = request.POST.get('industry', '')
            customer.address = request.POST.get('address', '')
            customer.city = request.POST.get('city', '')
            customer.state = request.POST.get('state', '')
            customer.country = request.POST.get('country', 'India')
            customer.pincode = request.POST.get('pincode', '')
            customer.status = request.POST.get('status', 'PROSPECT')
            customer.source = request.POST.get('source', 'OTHER')
            customer.notes = request.POST.get('notes', '')

            customer.full_clean()
            customer.save()

            messages.success(request, 'Customer updated successfully!')
            return redirect('customer_list')

        except Exception as e:
            messages.error(request, f'Unable to update customer: {e}')

    return render(
        request,
        'customers/customer_form.html',
        {'customer': customer}
    )


@login_required
def customer_delete(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    if request.method == 'POST':
        customer.delete()
        messages.success(request, 'Customer deleted successfully!')
        return redirect('customer_list')

    return render(
        request,
        'customers/customer_confirm_delete.html',
        {'customer': customer}
    )