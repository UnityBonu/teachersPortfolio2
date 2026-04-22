from django.shortcuts import render
from .models import Teacher
from achievements.models import Achievement

def index(request):
    teachers = Teacher.objects.all()
    tom = Teacher.objects.filter(is_teacher_of_month=True).first()
    
    # Получаем все достижения из базы
    achievements = Achievement.objects.all().order_by('-year')
    
    context = {
        'teachers': teachers,
        'tom': tom,
        'achievements': achievements,
    }
    return render(request, 'index.html', context)