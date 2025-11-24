from django.urls import path
from . import views

urlpatterns = [
    path('', views.caesar_view, name='caesar'),
    path('result/', views.caesar_result_view, name='caesar_result'),
]
