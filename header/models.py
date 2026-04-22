from django.db import models

class Teacher(models.Model):
    full_name_ru = models.CharField(max_length=255, verbose_name="ФИО (RU)")
    full_name_ky = models.CharField(max_length=255, verbose_name="ФИО (KY)")
    full_name_en = models.CharField(max_length=255, verbose_name="Full Name (EN)")
    
    rank = models.CharField(max_length=100, verbose_name="Должность/Степень") 
    experience = models.PositiveIntegerField(verbose_name="Стаж (лет)")
    
    photo = models.ImageField(upload_to='teachers/', verbose_name="Фото")
    is_teacher_of_month = models.BooleanField(default=False, verbose_name="Преподаватель месяца")
    
    # Статистика
    publications = models.PositiveIntegerField(default=0)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=5.0)
    reviews_count = models.PositiveIntegerField(default=0)
    scopus_count = models.PositiveIntegerField(default=0)
    
    # Соц. сети
    telegram = models.CharField(max_length=100, blank=True)
    cv_file = models.FileField(upload_to='cv/', blank=True)

    def __str__(self):
        return self.full_name_ru

    class Meta:
        verbose_name = "Преподаватель"
        verbose_name_plural = "Преподаватели"
