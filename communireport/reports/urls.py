from django.urls import path
from . import views

urlpatterns = [
    path('', views.submit_report, name='submit_report'),
    path('submit/', views.submit_report, name='submit_report'),
    path('track/', views.track_report, name='track_report'),
    path('confirmation/', views.confirmation, name='confirmation'),
    path('api/stats/', views.get_stats, name='api_stats'),
]