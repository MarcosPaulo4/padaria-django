from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = 'Padaria Online - Painel da Diretoria'
admin.site.site_title = 'Padaria Online'
admin.site.index_title = 'Gerenciamento da padaria'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('loja.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
