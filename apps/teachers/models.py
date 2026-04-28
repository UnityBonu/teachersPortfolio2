from django.db import models


class Teacher(models.Model):
    full_name = models.CharField(max_length=255, verbose_name="ФИО") 
    photo = models.ImageField(upload_to='teachers/', verbose_name="Фото")
    department = models.CharField(max_length=100, verbose_name="Кафедра")
    role_ru = models.CharField(max_length=255, verbose_name="Должность") 
    experience = models.PositiveSmallIntegerField(default=0, verbose_name="Стаж")
    education = models.CharField(max_length=255, verbose_name="Образование")
    room = models.CharField(max_length=50, verbose_name="Кабинет")
    publications = models.PositiveSmallIntegerField(default=0, verbose_name="Публикации")
    schedule = models.CharField(max_length=255, verbose_name="График")
    subjects = models.TextField(verbose_name="Предметы (через запятую)")
    phone = models.CharField(max_length=15, verbose_name="Телефон препода")
    email = models.EmailField(max_length=150, verbose_name="Почта препода")

    def __str__(self):
        return self.full_name
    
    class Meta:
        verbose_name = "преподаватель"
        verbose_name_plural = "Преподаватели"


