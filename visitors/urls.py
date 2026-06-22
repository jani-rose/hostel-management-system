from django.urls import path
from .views import (
    StudentVisitorListView, StudentVisitorCreateView,
    AdminVisitorListView, AdminVisitorUpdateView, AdminVisitorStatusView
)

urlpatterns = [
    path('visitors/', StudentVisitorListView.as_view(), name='visitor_list'),
    path('visitors/add/', StudentVisitorCreateView.as_view(), name='visitor_add'),
    path('admin/visitors/', AdminVisitorListView.as_view(), name='admin_visitor_list'),
    path('admin/visitors/<int:pk>/edit/', AdminVisitorUpdateView.as_view(), name='admin_visitor_edit'),
    path('admin/visitors/<int:pk>/<str:action>/', AdminVisitorStatusView.as_view(), name='admin_visitor_status'),
]
