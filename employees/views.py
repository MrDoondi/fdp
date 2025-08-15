from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.filters import SearchFilter,OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import Employee, Department
from .serializers import EmployeeSerializer, DepartmentSerializer

# Create your views here.
class DepartmentViewSet(viewsets.ModelViewSet):
    '''
    API endpoint that allows departments to be viewed or edited.
    '''
    queryset=Department.objects.all()
    serializer_class=DepartmentSerializer
    filter_backends=[DjangoFilterBackend,SearchFilter,OrderingFilter]
    filterset_fields=['name']
    search_fields=['name']
    ordering_fields=['name']

class EmployeeViewSet(viewsets.ModelViewSet):
    '''
    API endpoint that allows employees to be viewed or edited.
    '''
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer

    #for filtering
    filter_backends=[DjangoFilterBackend,SearchFilter,OrderingFilter]
    filterset_fields=['name','email','department__name']
    search_fields=['name','email','department__name']
    ordering_fields=['name','email','department__name']

def charts_view(request):
    """
    View for displaying employee analytics charts
    """
    return render(request, 'charts.html')

@api_view(['GET'])
@permission_classes([AllowAny])
def public_employees_data(request):
    """
    Public endpoint to get employee data for charts (no authentication required)
    """
    employees = Employee.objects.all()
    dept_counts = {}
    
    for employee in employees:
        dept_name = employee.department.name
        dept_counts[dept_name] = dept_counts.get(dept_name, 0) + 1
    
    return Response({
        'departments': dept_counts,
        'total_employees': employees.count()
    })

@api_view(['GET'])
@permission_classes([AllowAny])
def public_attendance_data(request):
    """
    Public endpoint to get attendance data for charts (no authentication required)
    """
    from attendance.models import Attendance
    
    attendance_records = Attendance.objects.all()
    monthly_data = {}
    
    for record in attendance_records:
        month = record.date.strftime('%b')  # Jan, Feb, etc.
        if month not in monthly_data:
            monthly_data[month] = {'total': 0, 'present': 0}
        
        monthly_data[month]['total'] += 1
        if record.status == 'Present':
            monthly_data[month]['present'] += 1
    
    # Calculate percentages
    monthly_percentages = {}
    for month, data in monthly_data.items():
        if data['total'] > 0:
            monthly_percentages[month] = round((data['present'] / data['total']) * 100)
    
    return Response({
        'monthly_attendance': monthly_percentages,
        'total_records': attendance_records.count()
    })

