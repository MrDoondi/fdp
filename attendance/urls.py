from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AttendanceViewSet, PerformanceViewSet

#create a router and register our viewsets with it
router=DefaultRouter()
router.register(r'attendances', AttendanceViewSet,basename='attendance')
router.register(r'performances', PerformanceViewSet,basename='performance')

#the API URLs are now determined automatically by the router
urlpatterns=[
    path('',include(router.urls)),
]
