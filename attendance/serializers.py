from rest_framework import serializers
from .models import Attendance, Performance
from employees.serializers import EmployeeSerializer

class AttendanceSerializer(serializers.ModelSerializer):
    #to show employee name not just their id
    employee=serializers.StringRelatedField()

    class Meta:
        model=Attendance
        fields=['id','employee','date','status']

class PerformanceSerializer(serializers.ModelSerializer):
    employee=serializers.StringRelatedField()

    class Meta:
        model=Performance
        fields=['id','employee','rating','review_date']
