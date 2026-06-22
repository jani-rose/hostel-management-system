import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hostel_management.settings')
django.setup()

from django.contrib.auth.models import User
from students.models import StudentProfile
from hostels.models import Hostel, Room
from mess.models import Mess
from notices.models import Notice

def seed():
    print("Seeding database...")
    
    # 1. Create Messes
    m1, _ = Mess.objects.get_or_create(name="Veg Mess")
    m2, _ = Mess.objects.get_or_create(name="Non-Veg Mess")
    m3, _ = Mess.objects.get_or_create(name="Mess A")
    m4, _ = Mess.objects.get_or_create(name="Mess B")
    print("Messes seeded.")

    # 2. Create Hostels
    h1, _ = Hostel.objects.get_or_create(
        name="Ramanujan Hostel",
        defaults={
            'warden_name': 'Dr. K. Prasad',
            'warden_phone': '9876543210',
            'capacity': 100
        }
    )
    h2, _ = Hostel.objects.get_or_create(
        name="Aryabhata Hostel",
        defaults={
            'warden_name': 'Dr. S. Nair',
            'warden_phone': '9876543211',
            'capacity': 120
        }
    )
    print("Hostels seeded.")

    # 3. Create Rooms
    r1, _ = Room.objects.get_or_create(
        hostel=h1,
        room_number="101",
        defaults={'floor': 1, 'capacity': 2, 'occupancy': 0}
    )
    r2, _ = Room.objects.get_or_create(
        hostel=h1,
        room_number="102",
        defaults={'floor': 1, 'capacity': 2, 'occupancy': 0}
    )
    r3, _ = Room.objects.get_or_create(
        hostel=h2,
        room_number="201",
        defaults={'floor': 2, 'capacity': 3, 'occupancy': 0}
    )
    print("Rooms seeded.")

    # 4. Create Users and Profiles
    if not User.objects.filter(username="admin").exists():
        admin = User.objects.create_superuser("admin", "admin@hostel.com", "admin123", first_name="John", last_name="Doe")
        print("Admin user created (username: admin, password: admin123)")
    else:
        print("Admin user already exists.")

    if not User.objects.filter(username="student1").exists():
        user1 = User.objects.create_user("student1", "student1@hostel.com", "student123", first_name="Alex", last_name="Smith")
        prof1, _ = StudentProfile.objects.get_or_create(
            user=user1,
            defaults={
                'register_number': 'REG001',
                'phone': '9999988888',
                'gender': 'Male',
                'department': 'Computer Science',
                'year': '1',
                'parent_name': 'Robert Smith',
                'parent_phone': '8888877777',
                'address': '123 Baker Street, London',
                'mess': m1
            }
        )
        # Allocate user1 to room 101
        prof1.assign_to_room(r1)
        print("Student1 user created (username: student1, password: student123)")
    else:
        print("Student1 already exists.")

    if not User.objects.filter(username="student2").exists():
        user2 = User.objects.create_user("student2", "student2@hostel.com", "student123", first_name="Emma", last_name="Watson")
        prof2, _ = StudentProfile.objects.get_or_create(
            user=user2,
            defaults={
                'register_number': 'REG002',
                'phone': '9999988887',
                'gender': 'Female',
                'department': 'Mechanical Engg',
                'year': '2',
                'parent_name': 'Richard Watson',
                'parent_phone': '8888877776',
                'address': '456 Elm Street, New York',
                'mess': m2
            }
        )
        print("Student2 user created (username: student2, password: student123)")
    else:
        print("Student2 already exists.")

    # 5. Create Notices
    Notice.objects.get_or_create(
        title="Water Supply Maintenance",
        defaults={'content': "Please note that the water supply in Ramanujan Hostel will be suspended on Saturday, June 20th from 9:00 AM to 1:00 PM for scheduled maintenance work. Please store water in advance."}
    )
    Notice.objects.get_or_create(
        title="Hostel Rules Update",
        defaults={'content': "In view of safety guidelines, students are required to enter the hostel premises before 9:30 PM. Any late entry must be pre-authorized by the warden through leave requests."}
    )
    print("Notices seeded.")
    print("Seeding complete successfully!")

if __name__ == '__main__':
    seed()
