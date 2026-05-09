from django.urls import path
from . import views

urlpatterns = [
    path('start-tasks/', views.start_tasks, name='start_tasks'),
]
