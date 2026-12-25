from django import forms
from .models import Client, Service

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'phone']

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['client', 'title', 'price', 'is_paid']

