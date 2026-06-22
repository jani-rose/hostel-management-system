from django import forms
from .models import Visitor

class VisitorRegistrationForm(forms.ModelForm):
    class Meta:
        model = Visitor
        fields = ['visitor_name', 'relationship', 'phone', 'visit_date']
        widgets = {
            'visitor_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Visitor Name'}),
            'relationship': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Relationship (e.g. Parent, Friend)'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'visit_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

class VisitorAdminUpdateForm(forms.ModelForm):
    class Meta:
        model = Visitor
        fields = ['status', 'check_in', 'check_out']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select'}),
            'check_in': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'check_out': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
        }
