from django import forms
from .models import Client, Project, Task, Invoice, Payment

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'email', 'phone', 'company']

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['client', 'title', 'description', 'budget', 'status', 'deadline']
        widgets = {'deadline': forms.DateInput(attrs={'type': 'date'})}

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['project', 'title', 'is_done']

class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = ['client', 'project', 'number', 'amount', 'status', 'due_date']
        widgets = {'due_date': forms.DateInput(attrs={'type': 'date'})}

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['invoice', 'amount', 'paid_at', 'method']
        widgets = {'paid_at': forms.DateInput(attrs={'type': 'date'})}
