from django.urls import path
from .views import NoticeListView, NoticeDetailView, NoticeCreateView, NoticeUpdateView, NoticeDeleteView

urlpatterns = [
    path('notices/', NoticeListView.as_view(), name='notice_list'),
    path('notices/<int:pk>/', NoticeDetailView.as_view(), name='notice_detail'),
    path('notices/add/', NoticeCreateView.as_view(), name='notice_add'),
    path('notices/<int:pk>/edit/', NoticeUpdateView.as_view(), name='notice_edit'),
    path('notices/<int:pk>/delete/', NoticeDeleteView.as_view(), name='notice_delete'),
]
