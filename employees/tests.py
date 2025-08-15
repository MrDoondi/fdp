from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Department, Employee
from attendance.models import Attendance, Performance
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken

class DepartmentModelTest(TestCase):
    def setUp(self):
        self.department = Department.objects.create(name="Test Department")

    def test_department_creation(self):
        self.assertEqual(self.department.name, "Test Department")
        self.assertEqual(str(self.department), "Test Department")

class EmployeeModelTest(TestCase):
    def setUp(self):
        self.department = Department.objects.create(name="Test Department")
        self.employee = Employee.objects.create(
            name="John Doe",
            email="john@example.com",
            phone_number="1234567890",
            address="123 Test St",
            date_of_joining="2023-01-01",
            department=self.department
        )

    def test_employee_creation(self):
        self.assertEqual(self.employee.name, "John Doe")
        self.assertEqual(self.employee.email, "john@example.com")
        self.assertEqual(self.employee.department, self.department)
        self.assertEqual(str(self.employee), "John Doe")

class EmployeeAPITest(APITestCase):
    def setUp(self):
        # Create test user and get token
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        refresh = RefreshToken.for_user(self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')
        
        # Create test data
        self.department = Department.objects.create(name="Test Department")
        self.employee = Employee.objects.create(
            name="Jane Doe",
            email="jane@example.com",
            phone_number="0987654321",
            address="456 Test Ave",
            date_of_joining="2023-01-01",
            department=self.department
        )

    def test_get_employees_list(self):
        url = reverse('employee-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_create_employee(self):
        url = reverse('employee-list')
        data = {
            'name': 'New Employee',
            'email': 'new@example.com',
            'phone_number': '5555555555',
            'address': '789 New St',
            'date_of_joining': '2023-06-01',
            'department': self.department.id
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Employee.objects.count(), 2)

    def test_get_employee_detail(self):
        url = reverse('employee-detail', args=[self.employee.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Jane Doe')

    def test_update_employee(self):
        url = reverse('employee-detail', args=[self.employee.id])
        data = {'name': 'Updated Name'}
        response = self.client.patch(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.employee.refresh_from_db()
        self.assertEqual(self.employee.name, 'Updated Name')

    def test_delete_employee(self):
        url = reverse('employee-detail', args=[self.employee.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Employee.objects.count(), 0)

class DepartmentAPITest(APITestCase):
    def setUp(self):
        # Create test user and get token
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        refresh = RefreshToken.for_user(self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')
        
        self.department = Department.objects.create(name="Test Department")

    def test_get_departments_list(self):
        url = reverse('department-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_create_department(self):
        url = reverse('department-list')
        data = {'name': 'New Department'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Department.objects.count(), 2)

    def test_filter_departments(self):
        url = reverse('department-list')
        response = self.client.get(url, {'name': 'Test Department'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

class EmployeeFilterTest(APITestCase):
    def setUp(self):
        # Create test user and get token
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        refresh = RefreshToken.for_user(self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')
        
        # Create test data
        self.dept1 = Department.objects.create(name="Engineering")
        self.dept2 = Department.objects.create(name="Marketing")
        
        Employee.objects.create(
            name="John Engineer",
            email="john@eng.com",
            phone_number="1111111111",
            address="123 Eng St",
            date_of_joining="2023-01-01",
            department=self.dept1
        )
        Employee.objects.create(
            name="Jane Marketer",
            email="jane@marketing.com",
            phone_number="2222222222",
            address="456 Marketing Ave",
            date_of_joining="2023-02-01",
            department=self.dept2
        )

    def test_filter_by_department(self):
        url = reverse('employee-list')
        response = self.client.get(url, {'department__name': 'Engineering'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['name'], 'John Engineer')

    def test_search_employees(self):
        url = reverse('employee-list')
        response = self.client.get(url, {'search': 'Engineer'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_ordering_employees(self):
        url = reverse('employee-list')
        response = self.client.get(url, {'ordering': 'name'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['results'][0]['name'], 'Jane Marketer')
        self.assertEqual(response.data['results'][1]['name'], 'John Engineer')
