from rest_framework import serializers

from course_app.models import Courses

class CourseSerializer(serializers.ModelSerializer):
  
  class Meta:
    
    model = Courses
    
    fields = "__all__"
    
    read_only_fields = ["id","created_by","created_at","updated_at"]
