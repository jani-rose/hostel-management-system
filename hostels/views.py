from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib import messages
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView, FormView
from django.contrib.auth.mixins import LoginRequiredMixin

from notices.views import AdminRequiredMixin
from students.models import StudentProfile
from .models import Hostel, Room, RoomTransferRequest
from .forms import HostelForm, RoomForm, RoomAllocationForm, RoomTransferRequestForm

# Hostel Views
class AdminHostelListView(AdminRequiredMixin, ListView):
    model = Hostel
    template_name = 'hostels/hostel_list.html'
    context_object_name = 'hostels'

class AdminHostelDetailView(AdminRequiredMixin, DetailView):
    model = Hostel
    template_name = 'hostels/hostel_detail.html'
    context_object_name = 'hostel'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rooms'] = self.object.rooms.all()
        return context

class AdminHostelCreateView(AdminRequiredMixin, CreateView):
    model = Hostel
    form_class = HostelForm
    template_name = 'hostels/hostel_form.html'
    success_url = reverse_lazy('hostel_list')

    def form_valid(self, form):
        messages.success(self.request, "Hostel created successfully.")
        return super().form_valid(form)

class AdminHostelUpdateView(AdminRequiredMixin, UpdateView):
    model = Hostel
    form_class = HostelForm
    template_name = 'hostels/hostel_form.html'
    success_url = reverse_lazy('hostel_list')

    def form_valid(self, form):
        messages.success(self.request, "Hostel updated successfully.")
        return super().form_valid(form)

class AdminHostelDeleteView(AdminRequiredMixin, DeleteView):
    model = Hostel
    template_name = 'hostels/hostel_confirm_delete.html'
    success_url = reverse_lazy('hostel_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Hostel deleted successfully.")
        return super().delete(request, *args, **kwargs)


# Room Views
class AdminRoomListView(AdminRequiredMixin, ListView):
    model = Room
    template_name = 'hostels/room_list.html'
    context_object_name = 'rooms'

    def get_queryset(self):
        queryset = super().get_queryset()
        hostel_id = self.request.GET.get('hostel')
        room_number = self.request.GET.get('room_number')
        if hostel_id:
            queryset = queryset.filter(hostel_id=hostel_id)
        if room_number:
            queryset = queryset.filter(room_number__icontains=room_number)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['hostels'] = Hostel.objects.all()
        context['selected_hostel'] = self.request.GET.get('hostel', '')
        context['selected_room_number'] = self.request.GET.get('room_number', '')
        return context

class AdminRoomDetailView(AdminRequiredMixin, DetailView):
    model = Room
    template_name = 'hostels/room_detail.html'
    context_object_name = 'room'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['students'] = StudentProfile.objects.filter(room=self.object)
        return context

class AdminRoomCreateView(AdminRequiredMixin, CreateView):
    model = Room
    form_class = RoomForm
    template_name = 'hostels/room_form.html'
    success_url = reverse_lazy('room_list')

    def form_valid(self, form):
        messages.success(self.request, "Room created successfully.")
        return super().form_valid(form)

class AdminRoomUpdateView(AdminRequiredMixin, UpdateView):
    model = Room
    form_class = RoomForm
    template_name = 'hostels/room_form.html'
    success_url = reverse_lazy('room_list')

    def form_valid(self, form):
        messages.success(self.request, "Room updated successfully.")
        return super().form_valid(form)

class AdminRoomDeleteView(AdminRequiredMixin, DeleteView):
    model = Room
    template_name = 'hostels/room_confirm_delete.html'
    success_url = reverse_lazy('room_list')

    def delete(self, request, *args, **kwargs):
        room = self.get_object()
        # De-allocate all students in this room
        students = StudentProfile.objects.filter(room=room)
        for s in students:
            s.room = None
            s.save()
        messages.success(self.request, "Room deleted successfully and all student occupants de-allocated.")
        return super().delete(request, *args, **kwargs)


# Student Room Info View
class StudentRoomDetailView(LoginRequiredMixin, TemplateView):
    template_name = 'hostels/my_room.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        student = self.request.user.studentprofile
        context['student'] = student
        context['room'] = student.room
        if student.room:
            context['roommates'] = StudentProfile.objects.filter(room=student.room).exclude(id=student.id)
        return context


# Room Allocation
class AdminRoomAllocateView(AdminRequiredMixin, FormView):
    template_name = 'hostels/room_allocate.html'
    form_class = RoomAllocationForm

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        self.room = get_object_or_404(Room, pk=self.kwargs['pk'])
        kwargs['room'] = self.room
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['room'] = self.room
        return context

    def form_valid(self, form):
        student = form.cleaned_data['student']
        if self.room.occupancy >= self.room.capacity:
            messages.error(self.request, "This room is already at full capacity.")
            return self.form_invalid(form)
        if student.assign_to_room(self.room):
            messages.success(self.request, f"Successfully allocated {student} to Room {self.room.room_number}.")
        else:
            messages.error(self.request, "Failed to allocate room.")
        return redirect('room_detail', pk=self.room.pk)

class AdminRoomDeallocateView(AdminRequiredMixin, View):
    def post(self, request, room_pk, student_pk, *args, **kwargs):
        student = get_object_or_404(StudentProfile, pk=student_pk)
        if student.room and student.room.pk == room_pk:
            room = student.room
            student.room = None
            student.save()
            room.occupancy = max(0, room.occupancy - 1)
            room.save()
            messages.success(request, f"De-allocated {student} from Room {room.room_number}.")
        return redirect('room_detail', pk=room_pk)


# Room Transfer Views
class StudentRoomTransferCreateView(LoginRequiredMixin, CreateView):
    model = RoomTransferRequest
    form_class = RoomTransferRequestForm
    template_name = 'hostels/room_transfer_form.html'
    success_url = reverse_lazy('room_transfer_list')

    def dispatch(self, request, *args, **kwargs):
        if not hasattr(request.user, 'studentprofile'):
            return redirect('home')
        student = request.user.studentprofile
        if not student.room:
            messages.error(request, "You cannot request a room transfer without a currently allocated room.")
            return redirect('my_room')
        return super().dispatch(request, *args, **kwargs)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['student'] = self.request.user.studentprofile
        return kwargs

    def form_valid(self, form):
        student = self.request.user.studentprofile
        form.instance.student = student
        form.instance.current_room = student.room
        form.instance.status = 'Pending'
        messages.success(self.request, "Room transfer request submitted successfully.")
        return super().form_valid(form)

class StudentRoomTransferListView(LoginRequiredMixin, ListView):
    model = RoomTransferRequest
    template_name = 'hostels/room_transfer_list.html'
    context_object_name = 'requests'

    def get_queryset(self):
        return RoomTransferRequest.objects.filter(student=self.request.user.studentprofile).order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['student'] = self.request.user.studentprofile
        return context

class AdminRoomTransferListView(AdminRequiredMixin, ListView):
    model = RoomTransferRequest
    template_name = 'hostels/room_transfer_admin_list.html'
    context_object_name = 'requests'
    ordering = ['-created_at']

class AdminRoomTransferStatusView(AdminRequiredMixin, View):
    def post(self, request, pk, action, *args, **kwargs):
        req = get_object_or_404(RoomTransferRequest, pk=pk)
        if req.status != 'Pending':
            messages.warning(request, "This request has already been processed.")
            return redirect('admin_room_transfer_list')

        if action == 'approve':
            if req.requested_room.occupancy >= req.requested_room.capacity:
                messages.error(request, f"Cannot approve transfer. Room {req.requested_room.room_number} is at full capacity.")
            else:
                student = req.student
                student.assign_to_room(req.requested_room)
                req.status = 'Approved'
                req.save()
                messages.success(request, f"Approved room transfer request for {student}.")
        elif action == 'reject':
            req.status = 'Rejected'
            req.save()
            messages.success(request, f"Rejected room transfer request for {req.student}.")
        return redirect('admin_room_transfer_list')
