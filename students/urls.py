from django.urls import path
from .views import (
    StudentDashboardView, AdminDashboardView,
    StudentProfileDetailView, StudentProfileUpdateView,
    AdminStudentListView, AdminStudentDetailView, AdminStudentUpdateView
)

urlpatterns = [
    path('dashboard/student/', StudentDashboardView.as_view(), name='dashboard_student'),
    path('dashboard/admin/', AdminDashboardView.as_view(), name='dashboard_admin'),
    path('profile/', StudentProfileDetailView.as_view(), name='profile_detail'),
    path('profile/edit/', StudentProfileUpdateView.as_view(), name='profile_edit'),
    path('admin/students/', AdminStudentListView.as_view(), name='admin_student_list'),
    path('admin/students/<int:pk>/', AdminStudentDetailView.as_view(), name='admin_student_detail'),
    path('admin/students/<int:pk>/edit/', AdminStudentUpdateView.as_view(), name='admin_student_edit'),
]
