from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название категории")
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "категория поста"
        verbose_name_plural = "Категории постов"


class Post(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.CharField(max_length=255, verbose_name="Название поста")
    image = models.ImageField(upload_to='blog/', verbose_name="Обложка статьи")
    author = models.CharField(max_length=255, verbose_name="Автор (ФИО)")
    date = models.DateTimeField(auto_now_add=True)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "cтатья"
        verbose_name_plural = "Статьи"