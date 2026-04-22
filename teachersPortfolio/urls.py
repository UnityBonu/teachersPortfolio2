from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('teachers.urls')),
    path('achievements/', include('achievements.urls')),
    path('blog/', include('blog.urls')), # Блогни улаш
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)