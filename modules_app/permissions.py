from rest_framework.permissions import BasePermission
from course_app.models import Courses

class ModuleTrainerOnly(BasePermission):

  def has_permission(self, request, view):

      return (
        
          request.user.is_authenticated
          
          and request.user.role == "trainer"
      )

  def has_object_permission(self, request, view, obj):

      if isinstance(obj, Courses):

          return request.user == obj.trainer

      return request.user == obj.course.trainer