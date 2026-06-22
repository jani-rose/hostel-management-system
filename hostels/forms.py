from django import forms
from students.models import StudentProfile
from .models import Hostel, Room, RoomTransferRequest

class HostelForm(forms.ModelForm):
    class Meta:
        model = Hostel
        fields = ['name', 'warden_name', 'warden_phone', 'capacity']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Hostel Name'}),
            'warden_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Warden Name'}),
            'warden_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Warden Phone Number'}),
            'capacity': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Total Capacity'}),
        }

class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = ['hostel', 'room_number', 'floor', 'capacity']
        widgets = {
            'hostel': forms.Select(attrs={'class': 'form-select'}),
            'room_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Room Number'}),
            'floor': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Floor'}),
            'capacity': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Capacity'}),
        }

class RoomAllocationForm(forms.Form):
    student = forms.ModelChoiceField(
        queryset=StudentProfile.objects.all(),
        label="Select Student",
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    def __init__(self, *args, **kwargs):
        room = kwargs.pop('room', None)
        super().__init__(*args, **kwargs)
        if room:
            # Show all students, but exclude those already in this room
            self.fields['student'].queryset = StudentProfile.objects.exclude(room=room)

class RoomTransferRequestForm(forms.ModelForm):
    class Meta:
        model = RoomTransferRequest
        fields = ['requested_room', 'reason']
        widgets = {
            'requested_room': forms.Select(attrs={'class': 'form-select'}),
            'reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'State the reason for transfer'}),
        }

    def __init__(self, *args, **kwargs):
        student = kwargs.pop('student', None)
        super().__init__(*args, **kwargs)
        if student and student.room:
            # Exclude current room
            self.fields['requested_room'].queryset = Room.objects.exclude(id=student.room.id)
