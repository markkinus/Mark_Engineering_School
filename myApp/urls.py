from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('course/', views.course, name='course'),
    path('players/', views.players, name='players'),
]