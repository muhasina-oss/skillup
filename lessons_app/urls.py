from django.urls import path

from lessons_app.views import LessonCreateView,LessonRetrieveUpdateDeleteView

urlpatterns = [
  
  path('lessons/add/<int:pk>/',LessonCreateView.as_view()),
  
  path('lessons/edit/<int:pk>/',LessonRetrieveUpdateDeleteView.as_view()),
    
    
]
