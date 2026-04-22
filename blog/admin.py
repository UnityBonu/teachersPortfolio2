from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title_ru', 'author', 'category_ru', 'date_ru')
    search_fields = ('title_ru', 'author')
    list_filter = ('category_ru',)