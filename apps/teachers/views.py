from django.shortcuts import render, get_object_or_404
from apps.blog.models import Post
from apps.teachers.models import Teacher

def index(request):
    all_teachers = Teacher.objects.all()
    teachers = all_teachers[:12]
    count = all_teachers.count()
    
    posts = Post.objects.all().order_by('-id')[:3]
    
    context = {
        'teachers': teachers,
        'has_more': count > 12, 
        'posts': posts,
    }
    return render(request, 'index.html', context)

def all_teachers(request):
    teachers = Teacher.objects.all()
    return render(request, 'pages/all_teachers.html', {'teachers': teachers})


def teacher_detail(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    
    context = {
        'teacher': teacher,
    }
    return render(request, 'pages/teacher_detail.html', context)