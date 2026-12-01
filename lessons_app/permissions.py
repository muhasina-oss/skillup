from rest_framework.permissions import BasePermission

from modules_app.models import Modules

class IsOwner(BasePermission):
  
  def has_object_permission(self, request, view, obj):
    
    if isinstance(obj, Modules):

        return request.user == obj.trainer

    return request.user == obj.module.trainer
  
  def has_permission(self, request, view):

      return (
        
          request.user.is_authenticated
          
          and request.user.role == "trainer"
      )
    