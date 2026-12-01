from django.shortcuts import get_object_or_404

from rest_framework import serializers

from modules_app.models import Modules

from course_app.models import Courses

from datetime import datetime,date

from lessons_app.models import Lessons
from lessons_app.serializers import LessonSerializer

class ModuleSerializer(serializers.ModelSerializer):
  
  lesson_count = serializers.SerializerMethodField(read_only=True)
  
  lessons = serializers.SerializerMethodField(read_only=True)
  
  class Meta:
    
    model = Modules
    
    fields = "__all__"
    
    read_only_fields = ["id","trainer","created_at","updated_at","course"]
    
  def validate(self,validated_data):
    
    exam_date = validated_data.get("exam_date")
    
    today =  datetime.now()
    
    today_date = today.date()
    
    if exam_date < today_date:
      
      raise serializers.ValidationError("invalid date, Enter a valid date")
    
    return validated_data
  
  def get_lesson_count(self,obj):
    
    return Lessons.objects.filter(module=obj).count()
  
  def get_lessons(self,obj):
    
    lesson_object = Lessons.objects.filter(module=obj)
    
    serializer_instance = LessonSerializer(lesson_object,many=True)
    
    return serializer_instance.data
  
  