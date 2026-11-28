from django.db import models

from course_app.models import Courses

from accounts.models import User

# Create your models here.

class Modules(models.Model):
  
  course = models.ForeignKey(Courses,on_delete=models.CASCADE,related_name="course")
  
  title = models.CharField(max_length=100)
  
  description = models.TextField()
  
  duration = models.CharField(max_length=100)
  
  exam_date = models.DateField()
  
  module_number = models.PositiveIntegerField(default=0)

  created_at = models.DateTimeField(auto_now_add=True)
  
  updated_at = models.DateTimeField(auto_now=True)
  
  trainer = models.ForeignKey(User,on_delete=models.CASCADE)
  
  def __str__(self):
    
    return self.title
  
  def save(self,*args,**kwargs):
    
    last_object = Modules.objects.filter(course=self.course).last()
    
    if last_object:
      
      self.module_number = last_object.module_number+1
      
    else:
      
      self.module_number = 1
    
    return super().save(*args,**kwargs)