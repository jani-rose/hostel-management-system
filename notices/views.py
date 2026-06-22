from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Notice
from .forms import NoticeForm

class AdminRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_staff

class NoticeListView(LoginRequiredMixin, ListView):
    model = Notice
    template_name = 'notices/notice_list.html'
    context_object_name = 'notices'
    ordering = ['-created_at']

class NoticeDetailView(LoginRequiredMixin, DetailView):
    model = Notice
    template_name = 'notices/notice_detail.html'
    context_object_name = 'notice'

class NoticeCreateView(AdminRequiredMixin, CreateView):
    model = Notice
    form_class = NoticeForm
    template_name = 'notices/notice_form.html'
    success_url = reverse_lazy('notice_list')

class NoticeUpdateView(AdminRequiredMixin, UpdateView):
    model = Notice
    form_class = NoticeForm
    template_name = 'notices/notice_form.html'
    success_url = reverse_lazy('notice_list')

class NoticeDeleteView(AdminRequiredMixin, DeleteView):
    model = Notice
    template_name = 'notices/notice_confirm_delete.html'
    success_url = reverse_lazy('notice_list')
