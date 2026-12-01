from django.db import models

from modules_app.models import Modules

from accounts.models import User

# Create your models here.

class Lessons(models.Model):
  
  title = models.CharField(max_length=100)
  
  description = models.TextField()
  
  module = models.ForeignKey(Modules,on_delete=models.CASCADE,related_name="lessons")
  
  video_url = models.URLField()
  
  duration = models.CharField(max_length=100)
  
  created_at = models.DateTimeField(auto_now_add=True)
  
  updated_at = models.DateTimeField(auto_now=True)
  
  trainer = models.ForeignKey(User,on_delete=models.CASCADE)
  
  lesson_number = models.PositiveIntegerField()
  
  def __str__(self):
    
    return self.title
  
  def save(self,*args,**kwargs):
    
    if self._state.adding:
      
      last_object = Lessons.objects.filter(module=self.module).last()
      
      if last_object:
        
        self.lesson_number = last_object.lesson_number + 1
        
      else:
        
        self.lesson_number = 1
    
    return super().save(*args,**kwargs)