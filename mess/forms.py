from django import forms
from .models import MessChangeRequest, Mess

class MessChangeRequestForm(forms.ModelForm):
    class Meta:
        model = MessChangeRequest
        fields = ['requested_mess', 'reason']
        widgets = {
            'requested_mess': forms.Select(attrs={'class': 'form-select'}),
            'reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Reason for requesting mess change'}),
        }

    def __init__(self, *args, **kwargs):
        student = kwargs.pop('student', None)
        super().__init__(*args, **kwargs)
        if student and student.mess:
            # Exclude current mess from options
            self.fields['requested_mess'].queryset = Mess.objects.exclude(id=student.mess.id)
