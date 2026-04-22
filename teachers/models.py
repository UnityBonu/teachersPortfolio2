from django.db import models

class Teacher(models.Model):
    full_name = models.CharField(max_length=255, verbose_name="ФИО")
    initials = models.CharField(max_length=5, verbose_name="Инициаллар")
    photo = models.ImageField(upload_to='teachers_photos/', verbose_name="Расм")
    department = models.CharField(max_length=100, verbose_name="Кафедра")
    
    role_ru = models.CharField(max_length=255, verbose_name="Роль (RU)")
    role_ky = models.CharField(max_length=255, verbose_name="Роль (KY)")
    role_en = models.CharField(max_length=255, verbose_name="Роль (EN)")
    experience = models.PositiveIntegerField(default=0, verbose_name="Стаж")
    
    education = models.CharField(max_length=255, verbose_name="Образование")
    room = models.CharField(max_length=50, verbose_name="Кабинет")
    publications = models.PositiveIntegerField(default=0, verbose_name="Публикации")
    schedule = models.CharField(max_length=255, verbose_name="График")
    subjects = models.CharField(max_length=255, verbose_name="Предметы (через запятую)")
    
    rating = models.FloatField(default=5.0)
    reviews_count = models.PositiveIntegerField(default=0)
    
    is_phd = models.BooleanField(default=False)
    is_teacher_of_month = models.BooleanField(default=False)
    telegram = models.CharField(max_length=100, blank=True, null=True)

    def get_subjects_list(self):
        return [s.strip() for s in self.subjects.split(',')]

    def __str__(self):
        return self.full_name