from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('lost/', include('lostfound.urls')),
    path('needs/', include('needs.urls')),
    path('services/', include('services.urls')),
    path('community/', include('community.urls')),
]
