from django.urls import path
from .views import (
    StudentComplaintListView, StudentComplaintDetailView, StudentComplaintCreateView,
    AdminComplaintListView, AdminComplaintUpdateView
)

urlpatterns = [
    path('complaints/', StudentComplaintListView.as_view(), name='complaint_list'),
    path('complaints/<int:pk>/', StudentComplaintDetailView.as_view(), name='complaint_detail'),
    path('complaints/add/', StudentComplaintCreateView.as_view(), name='complaint_add'),
    path('admin/complaints/', AdminComplaintListView.as_view(), name='admin_complaint_list'),
    path('admin/complaints/<int:pk>/edit/', AdminComplaintUpdateView.as_view(), name='admin_complaint_edit'),
]
