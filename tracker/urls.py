from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('champions/', views.champion_list, name='champion_list'),
    path('champion/<int:champion_id>/', views.champion_detail, name='champion_detail'),
    path('create-build/', views.create_build, name='create_build'),
    path('saved-builds/', views.saved_builds, name='saved_builds'),
    path('delete-build/<int:build_id>/', views.delete_build, name='delete_build'),
]