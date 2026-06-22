from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib import messages
from django.views import View
from django.views.generic import ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin

from notices.views import AdminRequiredMixin
from .models import LeaveRequest
from .forms import LeaveRequestForm

class StudentLeaveListView(LoginRequiredMixin, ListView):
    model = LeaveRequest
    template_name = 'leaves/leave_list.html'
    context_object_name = 'leaves'

    def get_queryset(self):
        queryset = LeaveRequest.objects.filter(student=self.request.user.studentprofile).order_by('-created_at')
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['statuses'] = LeaveRequest.STATUS_CHOICES
        context['selected_status'] = self.request.GET.get('status', '')
        return context

class StudentLeaveCreateView(LoginRequiredMixin, CreateView):
    model = LeaveRequest
    form_class = LeaveRequestForm
    template_name = 'leaves/leave_form.html'
    success_url = reverse_lazy('leave_list')

    def form_valid(self, form):
        form.instance.student = self.request.user.studentprofile
        form.instance.status = 'Pending'
        messages.success(self.request, "Leave request submitted successfully.")
        return super().form_valid(form)


class AdminLeaveListView(AdminRequiredMixin, ListView):
    model = LeaveRequest
    template_name = 'leaves/leave_admin_list.html'
    context_object_name = 'leaves'

    def get_queryset(self):
        queryset = LeaveRequest.objects.all().order_by('-created_at')
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['statuses'] = LeaveRequest.STATUS_CHOICES
        context['selected_status'] = self.request.GET.get('status', '')
        return context

class AdminLeaveStatusView(AdminRequiredMixin, View):
    def post(self, request, pk, action, *args, **kwargs):
        req = get_object_or_404(LeaveRequest, pk=pk)
        if req.status != 'Pending':
            messages.warning(request, "This request has already been processed.")
            return redirect('admin_leave_list')

        if action == 'approve':
            req.status = 'Approved'
            req.save()
            messages.success(request, f"Approved leave request for {req.student}.")
        elif action == 'reject':
            req.status = 'Rejected'
            req.save()
            messages.success(request, f"Rejected leave request for {req.student}.")
        return redirect('admin_leave_list')
