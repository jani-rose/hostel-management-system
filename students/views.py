from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib import messages
from django.views.generic import ListView, DetailView, UpdateView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import F, Q

from notices.views import AdminRequiredMixin
from notices.models import Notice
from hostels.models import Hostel, Room, RoomTransferRequest
from complaints.models import Complaint
from leaves.models import LeaveRequest
from visitors.models import Visitor
from mess.models import MessChangeRequest
from .models import StudentProfile
from .forms import StudentProfileForm, AdminStudentUpdateForm

# Student Dashboard View
class StudentDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/student.html'

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_staff:
            return redirect('dashboard_admin')
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        student, created = StudentProfile.objects.get_or_create(user=self.request.user)
        context['student'] = student
        context['room'] = student.room
        
        # Student specific active records
        context['active_complaints'] = Complaint.objects.filter(student=student).exclude(status='Closed').order_by('-created_at')[:5]
        context['recent_leaves'] = LeaveRequest.objects.filter(student=student).order_by('-created_at')[:5]
        context['recent_visitors'] = Visitor.objects.filter(student=student).order_by('-visit_date')[:5]
        context['recent_mess_requests'] = MessChangeRequest.objects.filter(student=student).order_by('-created_at')[:5]
        context['recent_room_transfers'] = RoomTransferRequest.objects.filter(student=student).order_by('-created_at')[:5]
        context['recent_notices'] = Notice.objects.all().order_by('-created_at')[:5]
        return context


# Admin Dashboard View
class AdminDashboardView(AdminRequiredMixin, TemplateView):
    template_name = 'dashboard/admin.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_students'] = StudentProfile.objects.count()
        context['total_hostels'] = Hostel.objects.count()
        
        rooms = Room.objects.all()
        context['total_rooms'] = rooms.count()
        context['occupied_rooms'] = rooms.filter(occupancy__gt=0).count()
        context['available_rooms'] = rooms.filter(occupancy__lt=F('capacity')).count()

        context['pending_complaints'] = Complaint.objects.filter(status='Pending').count()
        context['pending_leaves'] = LeaveRequest.objects.filter(status='Pending').count()
        context['pending_visitors'] = Visitor.objects.filter(status='Pending').count()
        context['pending_mess_requests'] = MessChangeRequest.objects.filter(status='Pending').count()
        context['pending_room_transfers'] = RoomTransferRequest.objects.filter(status='Pending').count()

        context['recent_notices'] = Notice.objects.all().order_by('-created_at')[:5]
        return context


# Student Profile Detail View (for Student)
class StudentProfileDetailView(LoginRequiredMixin, DetailView):
    model = StudentProfile
    template_name = 'students/student_detail.html'
    context_object_name = 'student'

    def get_object(self, queryset=None):
        student, created = StudentProfile.objects.get_or_create(user=self.request.user)
        return student

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_own_profile'] = True
        return context


# Student Profile Update View (for Student)
class StudentProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = StudentProfile
    form_class = StudentProfileForm
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('profile_detail')

    def get_object(self, queryset=None):
        student, created = StudentProfile.objects.get_or_create(user=self.request.user)
        return student

    def form_valid(self, form):
        messages.success(self.request, "Profile updated successfully.")
        return super().form_valid(form)


# Student List View (Admin Only)
class AdminStudentListView(AdminRequiredMixin, ListView):
    model = StudentProfile
    template_name = 'students/student_list.html'
    context_object_name = 'students'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('search')
        if query:
            queryset = queryset.filter(
                Q(user__first_name__icontains=query) |
                Q(user__last_name__icontains=query) |
                Q(user__username__icontains=query) |
                Q(register_number__icontains=query) |
                Q(department__icontains=query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        return context


# Student Detail View (Admin Only)
class AdminStudentDetailView(AdminRequiredMixin, DetailView):
    model = StudentProfile
    template_name = 'students/student_detail.html'
    context_object_name = 'student'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_own_profile'] = False
        context['complaints'] = Complaint.objects.filter(student=self.object).order_by('-created_at')
        context['leaves'] = LeaveRequest.objects.filter(student=self.object).order_by('-created_at')
        context['visitors'] = Visitor.objects.filter(student=self.object).order_by('-visit_date')
        return context


# Student Update View (Admin Only)
class AdminStudentUpdateView(AdminRequiredMixin, UpdateView):
    model = StudentProfile
    form_class = AdminStudentUpdateForm
    template_name = 'students/student_form.html'

    def get_success_url(self):
        return reverse_lazy('admin_student_detail', kwargs={'pk': self.object.pk})

    def form_valid(self, form):
        messages.success(self.request, f"Updated student profile for {self.object}.")
        return super().form_valid(form)
