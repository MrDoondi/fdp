from rest_framework import serializers
from .models import Employee, Department

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Department
        fields=['id','name']

class EmployeeSerializer(serializers.ModelSerializer):
    #Use StringRelatedField to display the department name instead of the ids
    #this makes the api response more readable
    department=serializers.StringRelatedField()

    class Meta:
        model=Employee
        fields=['id','name','email','phone_number','address','date_of_joining','department']