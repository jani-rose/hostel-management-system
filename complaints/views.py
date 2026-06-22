from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin

from notices.views import AdminRequiredMixin
from .models import Complaint
from .forms import ComplaintForm, ComplaintStatusForm

class StudentComplaintListView(LoginRequiredMixin, ListView):
    model = Complaint
    template_name = 'complaints/complaint_list.html'
    context_object_name = 'complaints'

    def get_queryset(self):
        queryset = Complaint.objects.filter(student=self.request.user.studentprofile).order_by('-created_at')
        category = self.request.GET.get('category')
        status = self.request.GET.get('status')
        if category:
            queryset = queryset.filter(category=category)
        if status:
            queryset = queryset.filter(status=status)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Complaint.CATEGORY_CHOICES
        context['statuses'] = Complaint.STATUS_CHOICES
        context['selected_category'] = self.request.GET.get('category', '')
        context['selected_status'] = self.request.GET.get('status', '')
        return context

class StudentComplaintDetailView(LoginRequiredMixin, DetailView):
    model = Complaint
    template_name = 'complaints/complaint_detail.html'
    context_object_name = 'complaint'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_admin'] = False
        return context

class StudentComplaintCreateView(LoginRequiredMixin, CreateView):
    model = Complaint
    form_class = ComplaintForm
    template_name = 'complaints/complaint_form.html'
    success_url = reverse_lazy('complaint_list')

    def form_valid(self, form):
        form.instance.student = self.request.user.studentprofile
        form.instance.status = 'Pending'
        messages.success(self.request, "Complaint submitted successfully.")
        return super().form_valid(form)


class AdminComplaintListView(AdminRequiredMixin, ListView):
    model = Complaint
    template_name = 'complaints/complaint_admin_list.html'
    context_object_name = 'complaints'

    def get_queryset(self):
        queryset = Complaint.objects.all().order_by('-created_at')
        category = self.request.GET.get('category')
        status = self.request.GET.get('status')
        if category:
            queryset = queryset.filter(category=category)
        if status:
            queryset = queryset.filter(status=status)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Complaint.CATEGORY_CHOICES
        context['statuses'] = Complaint.STATUS_CHOICES
        context['selected_category'] = self.request.GET.get('category', '')
        context['selected_status'] = self.request.GET.get('status', '')
        return context

class AdminComplaintUpdateView(AdminRequiredMixin, UpdateView):
    model = Complaint
    form_class = ComplaintStatusForm
    template_name = 'complaints/complaint_detail.html'
    success_url = reverse_lazy('admin_complaint_list')

    def form_valid(self, form):
        messages.success(self.request, "Complaint status updated successfully.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_admin'] = True
        return context
