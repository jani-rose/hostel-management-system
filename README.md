# Hostel Management System

A comprehensive Hostel Management System developed using Django and Django Class-Based Views (CBVs) to streamline hostel administration and student services. The system provides centralized management of student records, room allocations, complaints, leave requests, visitor tracking, mess change requests, notices, and room transfer requests through dedicated student and administrator dashboards.

---

## Project Overview

The Hostel Management System is designed to simplify hostel operations by providing digital workflows for common hostel activities. Students can manage their profiles, submit requests, track statuses, and access hostel information, while administrators can manage hostel resources, approve requests, and monitor overall hostel operations.

---

## Features

### Authentication & User Management

* Student Registration
* Login and Logout
* Student Profile Management
* Profile Photo Upload
* Secure Authentication using Django Authentication System

---

### Student Management

* View Student Profile
* Update Personal Information
* Room Allocation Tracking
* Parent Information Management

---

### Hostel & Room Management

* Hostel Creation and Management
* Room Creation and Management
* Room Allocation System
* Occupancy Tracking
* Room Availability Monitoring

---

### Complaint Management

* Submit Complaints
* Categorized Complaints

  * Electrical
  * Plumbing
  * Internet
  * Furniture
  * Cleaning
  * Other
* Complaint Status Tracking
* Complaint Resolution Workflow

---

### Leave Request Management

* Apply for Leave
* Specify Destination and Emergency Contact
* Leave Approval Workflow
* Leave Status Tracking

---

### Visitor Management

* Register Visitors
* Visitor Approval Workflow
* Check-In and Check-Out Tracking
* Visitor Status Monitoring

---

### Mess Management

* Mess Registration
* Mess Change Requests
* Approval and Rejection Workflow
* Request Status Tracking

---

### Room Transfer Management

* Room Transfer Requests
* Current Room and Requested Room Tracking
* Approval Workflow
* Request Status Monitoring

---

### Notice Board

* Hostel Announcements
* Important Notifications
* Notice Management
* Notice History

---

### Dashboard System

#### Student Dashboard

* Profile Overview
* Room Information
* Complaint Summary
* Leave Request Summary
* Visitor Request Summary
* Mess Request Summary
* Room Transfer Summary
* Recent Notices

#### Administrator Dashboard

* Total Students
* Total Hostels
* Total Rooms
* Occupied Rooms
* Available Rooms
* Pending Complaints
* Pending Leave Requests
* Pending Visitor Requests
* Pending Mess Change Requests
* Pending Room Transfer Requests

---

## Database Relationships

```text
Hostel
  ↓
Room
  ↓
StudentProfile

StudentProfile
  ↓
Complaint

StudentProfile
  ↓
LeaveRequest

StudentProfile
  ↓
Visitor

StudentProfile
  ↓
MessChangeRequest

StudentProfile
  ↓
RoomTransferRequest
```

---

## Class-Based Views Used

* TemplateView
* ListView
* DetailView
* CreateView
* UpdateView
* DeleteView
* FormView

The project was developed primarily using Django Class-Based Views as part of the project requirements.

---

## Technology Stack

### Backend

* Python
* Django 6.0.6
* Django Authentication System

### Frontend

* HTML
* CSS
* Bootstrap 5
* JavaScript

### Database

* SQLite

### Media Handling

* Pillow

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd hostel-management-system
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Apply Migrations

```bash
python manage.py migrate
```

### Run Server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

---

## Future Enhancements

* Hostel Fee Management
* Email Notifications
* Attendance Tracking
* REST API Integration
* QR-Based Visitor Passes
* Advanced Analytics Dashboard

---

## Project Structure

```text
accounts/
students/
hostels/
complaints/
leaves/
visitors/
mess/
notices/

templates/
static/
media/

hostel_management/
manage.py
requirements.txt
```

---

## Author

Jani Rose Lawwellman

Developed as part of Django internship training with a focus on Django Class-Based Views, modular application design, and hostel administration workflows.
