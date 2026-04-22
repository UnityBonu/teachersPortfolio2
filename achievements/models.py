from django.db import models

class Achievement(models.Model):
    title_ru = models.CharField(max_length=255, verbose_name="Название (RU)")
    title_ky = models.CharField(max_length=255, verbose_name="Название (KY)")
    title_en = models.CharField(max_length=255, verbose_name="Название (EN)")
    
    org_ru = models.CharField(max_length=255, verbose_name="Организация (RU)")
    org_ky = models.CharField(max_length=255, verbose_name="Организация (KY)")
    org_en = models.CharField(max_length=255, verbose_name="Организация (EN)")
    
    year = models.CharField(max_length=10, verbose_name="Год")
    icon_class = models.CharField(
        max_length=50, 
        blank=True, 
        null=True, 
        verbose_name="CSS класс иконки",
        help_text="Например: ach-icon-star"
    )

    def __str__(self):
        return self.title_ru

    class Meta:
        verbose_name = "Достижение"
        verbose_name_plural = "Достижения"