from django.urls import path
from . import views

urlpatterns = [
    path('', views.feedback_view, name='feedback'),
    path('rating/', views.rating_view, name='rating'),
]
