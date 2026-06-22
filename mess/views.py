from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib import messages
from django.views import View
from django.views.generic import ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin

from notices.views import AdminRequiredMixin
from .models import MessChangeRequest
from .forms import MessChangeRequestForm

class StudentMessRequestListView(LoginRequiredMixin, ListView):
    model = MessChangeRequest
    template_name = 'mess/mess_request_list.html'
    context_object_name = 'requests'

    def get_queryset(self):
        return MessChangeRequest.objects.filter(student=self.request.user.studentprofile).order_by('-created_at')

class StudentMessRequestCreateView(LoginRequiredMixin, CreateView):
    model = MessChangeRequest
    form_class = MessChangeRequestForm
    template_name = 'mess/mess_request_form.html'
    success_url = reverse_lazy('mess_request_list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['student'] = self.request.user.studentprofile
        return kwargs

    def form_valid(self, form):
        student = self.request.user.studentprofile
        form.instance.student = student
        form.instance.current_mess = student.mess
        form.instance.status = 'Pending'
        messages.success(self.request, "Mess change request submitted successfully.")
        return super().form_valid(form)


class AdminMessRequestListView(AdminRequiredMixin, ListView):
    model = MessChangeRequest
    template_name = 'mess/mess_request_admin_list.html'
    context_object_name = 'requests'
    ordering = ['-created_at']

class AdminMessRequestStatusView(AdminRequiredMixin, View):
    def post(self, request, pk, action, *args, **kwargs):
        req = get_object_or_404(MessChangeRequest, pk=pk)
        if req.status != 'Pending':
            messages.warning(request, "This request has already been processed.")
            return redirect('admin_mess_request_list')

        if action == 'approve':
            student = req.student
            student.mess = req.requested_mess
            student.save()
            
            req.status = 'Approved'
            req.save()
            messages.success(request, f"Approved mess change request for {student}. Assigned to {req.requested_mess.name}.")
        elif action == 'reject':
            req.status = 'Rejected'
            req.save()
            messages.success(request, f"Rejected mess change request for {req.student}.")
        return redirect('admin_mess_request_list')
