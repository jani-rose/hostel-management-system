from django.urls import path
from .views import StudentLeaveListView, StudentLeaveCreateView, AdminLeaveListView, AdminLeaveStatusView

urlpatterns = [
    path('leaves/', StudentLeaveListView.as_view(), name='leave_list'),
    path('leaves/add/', StudentLeaveCreateView.as_view(), name='leave_add'),
    path('admin/leaves/', AdminLeaveListView.as_view(), name='admin_leave_list'),
    path('admin/leaves/<int:pk>/<str:action>/', AdminLeaveStatusView.as_view(), name='admin_leave_status'),
]
