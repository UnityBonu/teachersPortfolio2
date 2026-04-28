from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('all-teachers/', views.all_teachers, name='all_teachers'),
    path('teacher/<int:pk>/', views.teacher_detail, name='teacher_detail'),
]