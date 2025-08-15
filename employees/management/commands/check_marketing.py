from django.core.management.base import BaseCommand
from employees.models import Employee, Department

class Command(BaseCommand):
    help = 'Check how many people are in the Marketing department'

    def handle(self, *args, **kwargs):
        try:
            # Get the Marketing department
            marketing_dept = Department.objects.get(name='Marketing')
            
            # Count employees in Marketing
            marketing_count = Employee.objects.filter(department=marketing_dept).count()
            
            self.stdout.write(
                self.style.SUCCESS(f'Marketing department has {marketing_count} employees')
            )
            
            # Show the names of employees in Marketing
            marketing_employees = Employee.objects.filter(department=marketing_dept)
            if marketing_employees:
                self.stdout.write('\nEmployees in Marketing:')
                for emp in marketing_employees:
                    self.stdout.write(f'  - {emp.name} ({emp.email})')
            
        except Department.DoesNotExist:
            self.stdout.write(
                self.style.ERROR('Marketing department not found')
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Error: {e}')
            )
