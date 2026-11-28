from rest_framework import serializers

from course_app.models import Courses

from modules_app.models import Modules
from modules_app.serializers import ModuleSerializer


class CourseSerializer(serializers.ModelSerializer):
  
  module_count = serializers.SerializerMethodField(read_only=True)
  
  course_modules = serializers.SerializerMethodField(read_only=True)
  
  class Meta:
    
    model = Courses
    
    fields = "__all__"
    
    read_only_fields = ["id","trainer","created_at","updated_at"]
    
  def get_module_count(self,obj):
    
    return Modules.objects.filter(course=obj).count()
  
  def get_course_modules(self,obj):
    
    module_objects = Modules.objects.filter(course=obj)
    
    serializer_instance = ModuleSerializer(module_objects,many=True)
    
    return serializer_instance.data
    
  
  
  
    
    
