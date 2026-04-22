from django.shortcuts import render
from .models import Teacher

def index(request):
    teachers = Teacher.objects.all()
    tom = Teacher.objects.filter(is_teacher_of_month=True).first()
    
    return render(request, 'index.html', {
        'teachers': teachers,
        'tom': tom
    })