from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView
from cipher import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/caesar/')),  # <-- ДОДАНО: редірект на /caesar/
    path('caesar/', views.caesar_view, name='caesar'),
]
