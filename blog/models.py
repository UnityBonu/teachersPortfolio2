from django.db import models

class Post(models.Model):

    category_ru = models.CharField(max_length=100, verbose_name="Категория (RU)")
    category_ky = models.CharField(max_length=100, verbose_name="Категория (KY)")
    category_en = models.CharField(max_length=100, verbose_name="Категория (EN)")
    
   
    title_ru = models.CharField(max_length=255, verbose_name="Заголовок (RU)")
    title_ky = models.CharField(max_length=255, verbose_name="Заголовок (KY)")
    title_en = models.CharField(max_length=255, verbose_name="Заголовок (EN)")
    
   
    author = models.CharField(max_length=255, verbose_name="Автор (ФИО)")
    date_ru = models.CharField(max_length=100, verbose_name="Дата (RU) - например: 12 апр 2026")
    date_ky = models.CharField(max_length=100, verbose_name="Дата (KY)")
    date_en = models.CharField(max_length=100, verbose_name="Дата (EN)")
    image = models.ImageField(upload_to='blog_covers/', verbose_name="Обложка статьи")
    url = models.CharField(max_length=255, default="#", verbose_name="Ссылка на статью")

    def __str__(self):
        return self.title_ru

    class Meta:
        verbose_name = "Статья"
        verbose_name_plural = "Статьи"