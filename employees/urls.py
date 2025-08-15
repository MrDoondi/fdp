from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DepartmentViewSet, EmployeeViewSet, charts_view, public_employees_data, public_attendance_data

#Create a router and register our viewsets with it
router=DefaultRouter()
router.register(r'departments', DepartmentViewSet,basename='department')
router.register(r'employees', EmployeeViewSet,basename='employee')

#The API URLs are now determined automatically by the router
urlpatterns=[
    path('',include(router.urls)),
    path('charts/', charts_view, name='charts'),
    path('public/employees-data/', public_employees_data, name='public_employees_data'),
    path('public/attendance-data/', public_attendance_data, name='public_attendance_data'),
]
