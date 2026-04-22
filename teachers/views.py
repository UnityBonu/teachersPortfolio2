from django.shortcuts import render
from .models import Teacher
from achievements.models import Achievement
from blog.models import Post 

def index(request):
    teachers = Teacher.objects.all()
    tom = Teacher.objects.filter(is_teacher_of_month=True).first()
    achievements = Achievement.objects.all().order_by('-year')
    posts = Post.objects.all().order_by('-id')[:3]
    
    context = {
        'teachers': teachers,
        'tom': tom,
        'achievements': achievements,
        'posts': posts, 
    }
    return render(request, 'index.html', context)