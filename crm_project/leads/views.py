from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.urls import reverse

from .models import Lead
from notifications.utils import create_notification


@login_required
def lead_list(request):

    leads = Lead.objects.select_related('assigned_to').all()

    search_query = request.GET.get('search', '')

    if search_query:
        leads = leads.filter(
            Q(company_name__icontains=search_query) |
            Q(contact_person__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(phone__icontains=search_query)
        )

    context = {
        'leads': leads,
        'search_query': search_query,
        'total_leads': Lead.objects.count(),
    }

    return render(request, 'leads/lead_list.html', context)


@login_required
def lead_create(request):

    if request.method == 'POST':

        try:
            lead = Lead(
                company_name=request.POST.get('company_name'),
                contact_person=request.POST.get('contact_person'),
                email=request.POST.get('email'),
                phone=request.POST.get('phone'),
                alternate_phone=request.POST.get('alternate_phone', ''),
                website=request.POST.get('website', ''),
                industry=request.POST.get('industry', ''),
                source=request.POST.get('source', 'OTHER'),
                status=request.POST.get('status', 'NEW'),
                priority=request.POST.get('priority', 'MEDIUM'),
                estimated_value=request.POST.get('estimated_value') or 0,
                assigned_to=request.user,
                description=request.POST.get('description', ''),
                notes=request.POST.get('notes', ''),
                expected_close_date=request.POST.get('expected_close_date') or None,
            )

            lead.full_clean()
            lead.save()

            # Automatic notification for assigned user
            if lead.assigned_to:
                create_notification(
                    recipient=lead.assigned_to,
                    title='New Lead Created',
                    message=f'A new lead has been assigned to you: {lead.company_name}',
                    notification_type='LEAD',
                    related_url=reverse('lead_detail', args=[lead.pk])
                )

            messages.success(request, 'Lead added successfully!')
            return redirect('lead_list')

        except Exception as e:
            messages.error(request, f'Unable to add lead: {e}')

    return render(request, 'leads/lead_form.html')


@login_required
def lead_detail(request, pk):

    lead = get_object_or_404(Lead, pk=pk)

    return render(
        request,
        'leads/lead_detail.html',
        {'lead': lead}
    )


@login_required
def lead_update(request, pk):

    lead = get_object_or_404(Lead, pk=pk)

    if request.method == 'POST':

        try:
            lead.company_name = request.POST.get('company_name')
            lead.contact_person = request.POST.get('contact_person')
            lead.email = request.POST.get('email')
            lead.phone = request.POST.get('phone')
            lead.alternate_phone = request.POST.get('alternate_phone', '')
            lead.website = request.POST.get('website', '')
            lead.industry = request.POST.get('industry', '')
            lead.source = request.POST.get('source', 'OTHER')
            lead.status = request.POST.get('status', 'NEW')
            lead.priority = request.POST.get('priority', 'MEDIUM')
            lead.estimated_value = request.POST.get('estimated_value') or 0
            lead.description = request.POST.get('description', '')
            lead.notes = request.POST.get('notes', '')
            lead.expected_close_date = request.POST.get('expected_close_date') or None

            lead.full_clean()
            lead.save()

            messages.success(request, 'Lead updated successfully!')
            return redirect('lead_list')

        except Exception as e:
            messages.error(request, f'Unable to update lead: {e}')

    return render(
        request,
        'leads/lead_form.html',
        {'lead': lead}
    )


@login_required
def lead_delete(request, pk):

    lead = get_object_or_404(Lead, pk=pk)

    if request.method == 'POST':
        lead.delete()
        messages.success(request, 'Lead deleted successfully!')
        return redirect('lead_list')

    return render(
        request,
        'leads/lead_confirm_delete.html',
        {'lead': lead}
    )