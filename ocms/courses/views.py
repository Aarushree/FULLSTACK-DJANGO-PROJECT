from django.shortcuts import render
from rest_framework import generics
from .models import Course
from .serializers import CourseSerializer
from rest_framework.permissions import AllowAny

class CourseListView(generics.ListAPIView):
    queryset = Course.objects.filter(is_published=True)
    serializer_class = CourseSerializer
    permission_classes = [AllowAny]

    filterset_fields = ['level', 'category']
    search_fields = ['title']
    ordering_fields = ['price', 'created_at']
# Create your views here.
