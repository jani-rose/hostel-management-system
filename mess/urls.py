from django.urls import path
from .views import (
    StudentMessRequestListView, StudentMessRequestCreateView,
    AdminMessRequestListView, AdminMessRequestStatusView
)

urlpatterns = [
    path('mess/requests/', StudentMessRequestListView.as_view(), name='mess_request_list'),
    path('mess/requests/add/', StudentMessRequestCreateView.as_view(), name='mess_request_add'),
    path('admin/mess/requests/', AdminMessRequestListView.as_view(), name='admin_mess_request_list'),
    path('admin/mess/requests/<int:pk>/<str:action>/', AdminMessRequestStatusView.as_view(), name='admin_mess_request_status'),
]
