from django.urls import path

from modules_app.views import ModuleCreateiew,ModuleRetrieveUpdateDeleteView

urlpatterns = [
    
    path('modules/add/<int:pk>/',ModuleCreateiew.as_view()),
    
    path('modules/edit/<int:pk>/',ModuleRetrieveUpdateDeleteView.as_view())
    
    
    
]
