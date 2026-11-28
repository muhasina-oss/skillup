from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework import authentication,permissions
from rest_framework.generics import ListAPIView,CreateAPIView,RetrieveAPIView,DestroyAPIView,UpdateAPIView

# from rest_framework_simplejwt.authentication import JWTAuthentication

from accounts.permissions import IsTrainer

from course_app.serializers import CourseSerializer
from course_app.models import Courses

# Create your views here.

class CourseListView(ListAPIView):
  
  authentication_classes = [authentication.TokenAuthentication]
  
  permission_classes = [IsTrainer]
  
  serializer_class = CourseSerializer
  
  queryset = Courses.objects.all()
  
class CourseCreateView(CreateAPIView):
  
  authentication_classes = [authentication.TokenAuthentication]
  
  permission_classes = [IsTrainer]
  
  serializer_class = CourseSerializer
  
  queryset = Courses.objects.all()
  
  def perform_create(self,serializer):
    
    serializer.save(trainer=self.request.user)
    
class CourseUpdateRetrieveDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
  
  authentication_classes = [authentication.TokenAuthentication]
  
  permission_classes = [IsTrainer]
  
  serializer_class = CourseSerializer
  
  queryset = Courses.objects.all()