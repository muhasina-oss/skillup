from django.urls import path

from course_app.views import CourseListView,CourseCreateView
from course_app.views import CourseUpdateRetrieveDeleteView
urlpatterns = [
    
  path('courses/get/',CourseListView.as_view()),
  
  path('courses/add/',CourseCreateView.as_view()),
  
  path('courses/edit/<int:pk>/',CourseUpdateRetrieveDeleteView.as_view()),
    
]

