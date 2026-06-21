from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),       # បានកែតម្រូវត្រឹមត្រូវនៅត្រង់ជួរនេះ
    path('', include('orders.urls')),      # កំណត់ឱ្យ POS ជាទំព័រដើមគេ (Homepage)
    path('menu/', include('menu.urls')),
    path('dashboard/', include('dashboard.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)