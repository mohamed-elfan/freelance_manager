from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from .models import Client, Project, Task, Invoice, Payment
from .forms import ClientForm, ProjectForm, TaskForm, InvoiceForm, PaymentForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

@login_required
def dashboard(request):
    clients = Client.objects.filter(owner=request.user).count()
    projects = Project.objects.filter(owner=request.user).count()
    invoices = Invoice.objects.filter(owner=request.user)
    total_invoiced = invoices.aggregate(Sum('amount'))['amount__sum'] or 0
    unpaid = invoices.filter(status='unpaid').aggregate(Sum('amount'))['amount__sum'] or 0
    context = {
        'clients': clients,
        'projects': projects,
        'invoices': invoices.count(),
        'total_invoiced': total_invoiced,
        'unpaid': unpaid,
    }
    return render(request, 'core/dashboard.html', context)

@login_required
def client_list(request):
    items = Client.objects.filter(owner=request.user).order_by('-created_at')
    return render(request, 'core/list.html', {'title': 'Clients', 'items': items, 'add_url': 'client_create'})

@login_required
def client_create(request):
    form = ClientForm(request.POST or None)
    if form.is_valid():
        obj = form.save(commit=False)
        obj.owner = request.user
        obj.save()
        return redirect('client_list')
    return render(request, 'core/form.html', {'title': 'Ajouter client', 'form': form})

@login_required
def project_list(request):
    items = Project.objects.filter(owner=request.user).order_by('-created_at')
    return render(request, 'core/list.html', {'title': 'Projects', 'items': items, 'add_url': 'project_create'})

@login_required
def project_create(request):
    form = ProjectForm(request.POST or None)
    form.fields['client'].queryset = Client.objects.filter(owner=request.user)
    if form.is_valid():
        obj = form.save(commit=False)
        obj.owner = request.user
        obj.save()
        return redirect('project_list')
    return render(request, 'core/form.html', {'title': 'Ajouter project', 'form': form})

@login_required
def task_list(request):
    items = Task.objects.filter(project__owner=request.user)
    return render(request, 'core/list.html', {'title': 'Tasks', 'items': items, 'add_url': 'task_create'})

@login_required
def task_create(request):
    form = TaskForm(request.POST or None)
    form.fields['project'].queryset = Project.objects.filter(owner=request.user)
    if form.is_valid():
        form.save()
        return redirect('task_list')
    return render(request, 'core/form.html', {'title': 'Ajouter task', 'form': form})

@login_required
def invoice_list(request):
    items = Invoice.objects.filter(owner=request.user).order_by('-created_at')
    return render(request, 'core/list.html', {'title': 'Invoices', 'items': items, 'add_url': 'invoice_create'})

@login_required
def invoice_create(request):
    form = InvoiceForm(request.POST or None)
    form.fields['client'].queryset = Client.objects.filter(owner=request.user)
    form.fields['project'].queryset = Project.objects.filter(owner=request.user)
    if form.is_valid():
        obj = form.save(commit=False)
        obj.owner = request.user
        obj.save()
        return redirect('invoice_list')
    return render(request, 'core/form.html', {'title': 'Ajouter invoice', 'form': form})

@login_required
def payment_list(request):
    items = Payment.objects.filter(invoice__owner=request.user).order_by('-paid_at')
    return render(request, 'core/list.html', {'title': 'Payments', 'items': items, 'add_url': 'payment_create'})

@login_required
def payment_create(request):
    form = PaymentForm(request.POST or None)
    form.fields['invoice'].queryset = Invoice.objects.filter(owner=request.user)
    if form.is_valid():
        form.save()
        return redirect('payment_list')
    return render(request, 'core/form.html', {'title': 'Ajouter payment', 'form': form})
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
def register(request):
    form = UserCreationForm(request.POST or None)

    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('dashboard')

    return render(request, 'core/register.html', {'form': form})
