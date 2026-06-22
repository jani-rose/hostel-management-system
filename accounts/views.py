from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.views.generic import CreateView
from students.models import StudentProfile
from .forms import StudentRegistrationForm

class StudentRegisterView(CreateView):
    form_class = StudentRegistrationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('home')

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        user = form.save()
        # Automatically create StudentProfile for the user
        StudentProfile.objects.get_or_create(user=user)
        login(self.request, user)
        return redirect(self.success_url)

class HomeRedirectView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        if request.user.is_staff:
            return redirect('dashboard_admin')
        else:
            # Ensure student profile exists just in case
            StudentProfile.objects.get_or_create(user=request.user)
            return redirect('dashboard_student')
