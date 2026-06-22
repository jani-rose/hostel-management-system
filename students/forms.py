from django import forms
from .models import StudentProfile
from django.contrib.auth.models import User

class StudentProfileForm(forms.ModelForm):
    first_name = forms.CharField(max_length=30, required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name = forms.CharField(max_length=30, required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control'}))

    class Meta:
        model = StudentProfile
        fields = [
            'register_number', 'phone', 'gender', 'department', 'year',
            'parent_name', 'parent_phone', 'address', 'photo'
        ]
        widgets = {
            'register_number': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
            'year': forms.Select(attrs={'class': 'form-select'}),
            'parent_name': forms.TextInput(attrs={'class': 'form-control'}),
            'parent_phone': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.user:
            self.fields['first_name'].initial = self.instance.user.first_name
            self.fields['last_name'].initial = self.instance.user.last_name
            self.fields['email'].initial = self.instance.user.email

    def save(self, commit=True):
        profile = super().save(commit=False)
        if commit:
            profile.save()
            user = profile.user
            user.first_name = self.cleaned_data['first_name']
            user.last_name = self.cleaned_data['last_name']
            user.email = self.cleaned_data['email']
            user.save()
        return profile


class AdminStudentUpdateForm(StudentProfileForm):
    class Meta(StudentProfileForm.Meta):
        fields = StudentProfileForm.Meta.fields + ['room', 'mess']
        widgets = {
            **StudentProfileForm.Meta.widgets,
            'room': forms.Select(attrs={'class': 'form-select'}),
            'mess': forms.Select(attrs={'class': 'form-select'}),
        }

    def save(self, commit=True):
        profile = super().save(commit=False)
        
        # Track if room changes
        old_room = None
        if profile.pk:
            try:
                old_profile = StudentProfile.objects.get(pk=profile.pk)
                old_room = old_profile.room
            except StudentProfile.DoesNotExist:
                pass
            
        new_room = self.cleaned_data['room']
        
        if commit:
            if old_room != new_room:
                profile.room = old_room # Temporarily reset to run assign_to_room helper
                profile.assign_to_room(new_room)
            else:
                profile.save()
                
            user = profile.user
            user.first_name = self.cleaned_data['first_name']
            user.last_name = self.cleaned_data['last_name']
            user.email = self.cleaned_data['email']
            user.save()
            
        return profile
