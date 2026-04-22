from django.contrib import admin
from .models import Achievement

@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title_ru', 'org_ru', 'year')
    search_fields = ('title_ru', 'org_ru')
    list_filter = ('year',)