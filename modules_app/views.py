from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication
from rest_framework.generics import UpdateAPIView,RetrieveAPIView,DestroyAPIView

from rest_framework_simplejwt.authentication import JWTAuthentication

from accounts.permissions import IsTrainer

from course_app.models import Courses

from modules_app.serializers import ModuleSerializer
from modules_app.models import Modules
from modules_app.permissions import ModuleTrainerOnly

# Create your views here.

class ModuleCreateiew(APIView):
  
  authentication_classes = [authentication.TokenAuthentication]
  
  permission_classes = [ModuleTrainerOnly]
  
  def post(self,request,pk=None):
    
    course_object = get_object_or_404(Courses,id=pk)
    
    self.check_object_permissions(request, course_object)
    
    form_data = request.data
    
    serializer_instance = ModuleSerializer(data=form_data)
    
    if serializer_instance.is_valid():
      
      serializer_instance.save(course=course_object,trainer=request.user)
      
      return Response(data=serializer_instance.data)
    
    else:
      
      return Response(data=serializer_instance.errors)
    
class ModuleRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
  
  authentication_classes = [authentication.TokenAuthentication]
  
  permission_classes = [IsTrainer]
  
  serializer_class = ModuleSerializer
  
  queryset = Modules.objects.all()
    
    
  
  