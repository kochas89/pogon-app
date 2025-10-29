from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('teamB/', views.players_list_bteam, name='teamB'),
    path('u19/', views.u19, name='u19'),
    path('u17/', views.u17, name='u17'),
    path('u15/', views.u15, name='u15'),
    path('u14/', views.u14, name='u14'),
    path('player/<int:pk>/', views.player_profile, name='player_profile'),
]