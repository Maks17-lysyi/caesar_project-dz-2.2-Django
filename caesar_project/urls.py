from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('caesar/', include('cipher.urls')),
    path('feedback/', include('feedback_app.urls')),
    path('', lambda request: redirect('caesar/')),  # редирект кореневого шляху
]
