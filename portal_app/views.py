from django.shortcuts import redirect, render, get_object_or_404
from portal_app.models import Manual, SoftwareDownload, DataDownload, Organization, Ticket
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model

User = get_user_model()

@login_required
def home(request):
    if request.user.is_staff:
        context = {
            'manuals': Manual.objects.all().prefetch_related('organizations'),
            'software': SoftwareDownload.objects.all().prefetch_related('organizations'),
            'data': DataDownload.objects.all().prefetch_related('organizations'),
            'tickets': Ticket.objects.all().select_related('user', 'organization').order_by('-created_at'),
            'open_ticket_count': Ticket.objects.filter(status='open').count(),
            'organizations': Organization.objects.all(),
            'users': User.objects.all().select_related('organization'),
        }
        return render(request, 'staff_home.html', context)

    org = request.user.organization
    context = {
        'manuals': Manual.objects.filter(organizations=org),
        'software': SoftwareDownload.objects.filter(organizations=org),
        'data': DataDownload.objects.filter(organizations=org),
        'tickets': Ticket.objects.filter(user=request.user).order_by('-created_at'),
        'org': org,
    }
    return render(request, 'home.html', context)

@login_required
def upload_manual(request):
    if not request.user.is_staff:
        return redirect('home')
    if request.method == 'POST':
        try:
            name = request.POST.get('name')
            if name == '':
                name = request.FILES.get('file').name
            manual = Manual.objects.create(
                name=name,
                file=request.FILES.get('file'),
                description=request.POST.get('description'),
            )
            for org_id in request.POST.getlist('organizations'):
                org = get_object_or_404(Organization, pk=org_id)
                manual.organizations.add(org)
        except Exception as e:
            pass
    return redirect('home')

@login_required
def upload_software(request):
    if not request.user.is_staff:
        return redirect('home')
    if request.method == 'POST':
        name = request.POST.get('name')
        if name == '':
            name = request.FILES.get('file').name
        try:
            software = SoftwareDownload.objects.create(
                name=name,
                file=request.FILES.get('file'),
                description=request.POST.get('description'),
            )
            for org_id in request.POST.getlist('organizations'):
                org = get_object_or_404(Organization, pk=org_id)
                software.organizations.add(org)
        except Exception as e:
            pass
    return redirect('home')

@login_required
def upload_data(request):
    if not request.user.is_staff:
        return redirect('home')
    if request.method == 'POST':
        name = request.POST.get('name')
        if name == '':
            name = request.FILES.get('file').name
        try:
            data = DataDownload.objects.create(
                name=name,
                file=request.FILES.get('file'),
                description=request.POST.get('description'),
            )
            for org_id in request.POST.getlist('organizations'):
                org = get_object_or_404(Organization, pk=org_id)
                data.organizations.add(org)
        except Exception as e:
            pass
    return redirect('home')

@login_required
def delete_manual(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    manual = get_object_or_404(Manual, pk=pk)
    manual.delete()
    return redirect('home')

@login_required
def delete_software(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    software = get_object_or_404(SoftwareDownload, pk=pk)
    software.delete()
    return redirect('home')

@login_required
def delete_data(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    data = get_object_or_404(DataDownload, pk=pk)
    data.delete()
    return redirect('home')

@login_required
def create_organization(request):
    if not request.user.is_staff:
        return redirect('home')
    if request.method == 'POST':
        try:
            Organization.objects.create(
                name=request.POST.get('name'),
                address=request.POST.get('address'),
                phone=request.POST.get('phone'),
                logo=request.FILES.get('logo'),
            )
        except Exception as e:
            pass
    return redirect('home')

@login_required
def delete_organization(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    organization = get_object_or_404(Organization, pk=pk)
    organization.delete()
    return redirect('home')

@login_required
def create_user(request):
    if not request.user.is_staff:
        return redirect('home')
    if request.method == 'POST':
        try:
            organization = get_object_or_404(Organization, pk=request.POST.get('organization'))
            is_staff = organization.name == 'SeaTerra'
            User.objects.create_user(
                username=request.POST.get('username'),
                email=request.POST.get('email'),
                first_name=request.POST.get('first_name'),
                last_name=request.POST.get('last_name'),
                organization=organization,
                password=request.POST.get('password'),
            )
        except Exception as e:
            pass
    return redirect('home')

@login_required
def delete_user(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    user = get_object_or_404(User, pk=pk)
    user.delete()
    return redirect('home')

@login_required
def open_ticket(request):
    if request.method == 'POST':
        Ticket.objects.create(
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            user=request.user,
            organization=request.user.organization
        )
    return redirect('home')

@login_required
def update_ticket_status(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    ticket = get_object_or_404(Ticket, pk=pk, user=request.user)
    if request.method == 'POST':
        ticket.status = request.POST.get('status')
        ticket.save()
    return redirect('home')

@login_required
def delete_ticket(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    ticket = get_object_or_404(Ticket, pk=pk, user=request.user)
    ticket.delete()
    return redirect('home')

@login_required
def edit_manual(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    manual = get_object_or_404(Manual, pk=pk)
    if request.method == 'POST':
        manual.name = request.POST.get('name')
        manual.description = request.POST.get('description')
        if request.FILES.get('file'):
            manual.file = request.FILES['file']
        manual.save()
        manual.organizations.set(request.POST.getlist('organizations'))
    return redirect('home')

@login_required
def edit_software(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    software = get_object_or_404(SoftwareDownload, pk=pk)
    if request.method == 'POST':
        software.name = request.POST.get('name')
        software.description = request.POST.get('description')
        if request.FILES.get('file'):
            software.file = request.FILES['file']
        software.save()
        software.organizations.set(request.POST.getlist('organizations'))
    return redirect('home')

@login_required
def edit_data(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    data = get_object_or_404(DataDownload, pk=pk)
    if request.method == 'POST':
        data.name = request.POST.get('name')
        data.description = request.POST.get('description')
        if request.FILES.get('file'):
            data.file = request.FILES['file']
        data.save()
        data.organizations.set(request.POST.getlist('organizations'))
    return redirect('home')

@login_required
def edit_organization(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    organization = get_object_or_404(Organization, pk=pk)
    if request.method == 'POST':
        organization.name = request.POST.get('name')
        organization.phone = request.POST.get('phone')
        organization.address = request.POST.get('address')
        if request.FILES.get('logo'):
            organization.logo = request.FILES['logo']
        organization.save()
    return redirect('home')

@login_required
def edit_user(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        if (request.POST.get('is_staff')):
            user.is_staff = True
        user.organization = get_object_or_404(Organization, pk=request.POST.get('organization'))
        user.save()
    return redirect('home')

@login_required
def reset_password(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        new_password = request.POST.get('password')
        user.set_password(new_password)
        user.save()
    return redirect('home')
