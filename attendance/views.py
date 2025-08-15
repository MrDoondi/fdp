from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.filters import SearchFilter,OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Attendance, Performance
from .serializers import AttendanceSerializer, PerformanceSerializer
# Create your views here.
class AttendanceViewSet(viewsets.ModelViewSet):
    '''
    API endpoint that allows attendance records to be viewed or edited.
    '''
    queryset=Attendance.objects.all()
    serializer_class=AttendanceSerializer
    #Explicitly defining the filter backends and feilds
    filter_backends=[DjangoFilterBackend,SearchFilter,OrderingFilter]
    filterset_fields=['employee__name','date','status']
    search_fields=['employee__name','date','status']
    ordering_fields=['date','status']

    

class PerformanceViewSet(viewsets.ModelViewSet):
    '''
    API endpoint that allows performance reviews to be viewed or edited.
    '''
    queryset=Performance.objects.all()
    serializer_class=PerformanceSerializer

    #adding filtering to the performance view
    filter_backends=[DjangoFilterBackend,SearchFilter,OrderingFilter]
    filterset_fields=['employee__name','rating','review_date']
    search_fields=['employee__name','rating','review_date']
    ordering_fields=['review_date','rating']
    
