from django.urls import path
from . import views

urlpatterns = [
    path('', views.community_board, name='community_board'),
    path('area/<int:area_id>/', views.community_board, name='community_board_area'),
    path('escalate/<int:report_id>/', views.escalate_report, name='escalate_report'),
]
