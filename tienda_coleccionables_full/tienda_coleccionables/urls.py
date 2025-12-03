from django.contrib import admin
from django.urls import path, include
from tienda.views import landing_page

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', landing_page, name='landing'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/', include('tienda.urls_register')),
    path('tienda/', include('tienda.urls')),
]
