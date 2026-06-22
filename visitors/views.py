from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib import messages
from django.views import View
from django.views.generic import ListView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from datetime import datetime

from notices.views import AdminRequiredMixin
from .models import Visitor
from .forms import VisitorRegistrationForm, VisitorAdminUpdateForm

class StudentVisitorListView(LoginRequiredMixin, ListView):
    model = Visitor
    template_name = 'visitors/visitor_list.html'
    context_object_name = 'visitors'

    def get_queryset(self):
        return Visitor.objects.filter(student=self.request.user.studentprofile).order_by('-visit_date')

class StudentVisitorCreateView(LoginRequiredMixin, CreateView):
    model = Visitor
    form_class = VisitorRegistrationForm
    template_name = 'visitors/visitor_form.html'
    success_url = reverse_lazy('visitor_list')

    def form_valid(self, form):
        form.instance.student = self.request.user.studentprofile
        form.instance.status = 'Pending'
        messages.success(self.request, "Visitor registered successfully.")
        return super().form_valid(form)


class AdminVisitorListView(AdminRequiredMixin, ListView):
    model = Visitor
    template_name = 'visitors/visitor_admin_list.html'
    context_object_name = 'visitors'

    def get_queryset(self):
        return Visitor.objects.all().order_by('-visit_date')

class AdminVisitorUpdateView(AdminRequiredMixin, UpdateView):
    model = Visitor
    form_class = VisitorAdminUpdateForm
    template_name = 'visitors/visitor_detail.html'
    success_url = reverse_lazy('admin_visitor_list')

    def form_valid(self, form):
        messages.success(self.request, "Visitor record updated successfully.")
        return super().form_valid(form)

class AdminVisitorStatusView(AdminRequiredMixin, View):
    def post(self, request, pk, action, *args, **kwargs):
        visitor = get_object_or_404(Visitor, pk=pk)
        now_time = datetime.now().time()
        
        if action == 'approve':
            visitor.status = 'Approved'
            messages.success(request, f"Approved visitor request for {visitor.visitor_name}.")
        elif action == 'reject':
            visitor.status = 'Rejected'
            messages.success(request, f"Rejected visitor request for {visitor.visitor_name}.")
        elif action == 'check_in':
            visitor.status = 'Approved'
            visitor.check_in = now_time
            messages.success(request, f"Checked-in {visitor.visitor_name} at {now_time.strftime('%H:%M')}.")
        elif action == 'check_out':
            visitor.status = 'Completed'
            visitor.check_out = now_time
            messages.success(request, f"Checked-out {visitor.visitor_name} at {now_time.strftime('%H:%M')}.")
        
        visitor.save()
        return redirect('admin_visitor_list')
