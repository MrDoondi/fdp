import random
from django.core.management.base import BaseCommand
from faker import Faker
from employees.models import Department, Employee
from attendance.models import Attendance, Performance
from datetime import date, timedelta

class Command(BaseCommand):
    help = 'Seeds the database with fake data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding database...')

        # Initialize Faker
        fake = Faker()

        # --- Create Departments ---
        # Clear existing data to avoid duplicates
        Department.objects.all().delete() 
        departments_list = ['Human Resources', 'Engineering', 'Marketing', 'Sales', 'Finance', 'Support']
        departments = []
        for dept_name in departments_list:
            dept = Department.objects.create(name=dept_name)
            departments.append(dept)
        self.stdout.write(self.style.SUCCESS(f'{len(departments)} departments created.'))

        # --- Create Employees ---
        # Clear existing data
        Employee.objects.all().delete()
        employees = []
        for _ in range(50): # Create 50 employees
            employee = Employee.objects.create(
                name=fake.name(),
                email=fake.unique.email(),
                phone_number=fake.phone_number(),
                address=fake.address(),
                date_of_joining=fake.date_between(start_date='-5y', end_date='today'),
                department=random.choice(departments)
            )
            employees.append(employee)
        self.stdout.write(self.style.SUCCESS(f'{len(employees)} employees created.'))

        # --- Create Attendance and Performance for each Employee ---
        # Clear existing data
        Attendance.objects.all().delete()
        Performance.objects.all().delete()
        
        for employee in employees:
            # Create attendance for the last 60 days
            for i in range(60):
                Attendance.objects.create(
                    employee=employee,
                    date=date.today() - timedelta(days=i),
                    status=random.choice([choice[0] for choice in Attendance.STATUS_CHOICES]) # Use your defined choices
                )
            
            # Create 1 to 3 performance reviews
            for _ in range(random.randint(1, 3)):
                Performance.objects.create(
                    employee=employee,
                    rating=random.randint(1, 5),
                    review_date=fake.date_between(start_date='-2y', end_date='today')
                )

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
