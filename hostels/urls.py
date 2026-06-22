from django.urls import path
from .views import (
    AdminHostelListView, AdminHostelDetailView, AdminHostelCreateView, AdminHostelUpdateView, AdminHostelDeleteView,
    AdminRoomListView, AdminRoomDetailView, AdminRoomCreateView, AdminRoomUpdateView, AdminRoomDeleteView,
    AdminRoomAllocateView, AdminRoomDeallocateView, StudentRoomDetailView,
    StudentRoomTransferCreateView, StudentRoomTransferListView, AdminRoomTransferListView, AdminRoomTransferStatusView
)

urlpatterns = [
    # Hostels (Admin Only)
    path('admin/hostels/', AdminHostelListView.as_view(), name='hostel_list'),
    path('admin/hostels/<int:pk>/', AdminHostelDetailView.as_view(), name='hostel_detail'),
    path('admin/hostels/add/', AdminHostelCreateView.as_view(), name='hostel_add'),
    path('admin/hostels/<int:pk>/edit/', AdminHostelUpdateView.as_view(), name='hostel_edit'),
    path('admin/hostels/<int:pk>/delete/', AdminHostelDeleteView.as_view(), name='hostel_delete'),

    # Rooms (Admin Only)
    path('admin/rooms/', AdminRoomListView.as_view(), name='room_list'),
    path('admin/rooms/<int:pk>/', AdminRoomDetailView.as_view(), name='room_detail'),
    path('admin/rooms/add/', AdminRoomCreateView.as_view(), name='room_add'),
    path('admin/rooms/<int:pk>/edit/', AdminRoomUpdateView.as_view(), name='room_edit'),
    path('admin/rooms/<int:pk>/delete/', AdminRoomDeleteView.as_view(), name='room_delete'),
    path('admin/rooms/<int:pk>/allocate/', AdminRoomAllocateView.as_view(), name='room_allocate'),
    path('admin/rooms/<int:room_pk>/remove/<int:student_pk>/', AdminRoomDeallocateView.as_view(), name='room_deallocate'),

    # Room Info (Student)
    path('my-room/', StudentRoomDetailView.as_view(), name='my_room'),

    # Room Transfer Requests
    path('room-transfer/', StudentRoomTransferListView.as_view(), name='room_transfer_list'),
    path('room-transfer/add/', StudentRoomTransferCreateView.as_view(), name='room_transfer_add'),
    path('admin/room-transfers/', AdminRoomTransferListView.as_view(), name='admin_room_transfer_list'),
    path('admin/room-transfers/<int:pk>/<str:action>/', AdminRoomTransferStatusView.as_view(), name='admin_room_transfer_status'),
]
