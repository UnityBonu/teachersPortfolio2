from django.contrib import admin
from .models import Teacher

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    # 'full_name' эмас, 'full_name_ru' бўлиши керак (моделдаги ном билан бир хил)
    list_display = ('full_name_ru', 'department', 'experience', 'is_teacher_of_month') 
    list_filter = ('department', 'is_teacher_of_month')
    search_fields = ('full_name_ru', 'department') # Бу ерда ҳам ўзгартиринг
    list_editable = ('is_teacher_of_month',)