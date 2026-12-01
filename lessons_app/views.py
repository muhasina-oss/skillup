from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework import authentication
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView

from lessons_app.permissions import IsOwner
from lessons_app.serializers import LessonSerializer
from lessons_app.models import Lessons

from modules_app.models import Modules

# Create your views here.

class LessonCreateView(APIView):
  
  authentication_classes = [authentication.TokenAuthentication]
  
  permission_classes = [IsOwner]
  
  def post(self,request,pk=None):
    
    form_data = request.data
    
    serializer_instance = LessonSerializer(data=form_data)
    
    instance = get_object_or_404(Modules,id=pk)
    
    self.check_object_permissions(request,instance)
    
    if serializer_instance.is_valid():
      
      serializer_instance.save(trainer=request.user,module=instance)
      
      return Response(data=serializer_instance.data)
    
    else:
      
      return Response(data=serializer_instance.errors)
    
class LessonRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
  
  authentication_classes = [authentication.TokenAuthentication]
  
  permission_classes = [IsOwner]
  
  serializer_class = LessonSerializer
  
  queryset = Lessons.objects.all()