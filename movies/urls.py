from django.urls import path
from . import views

app_name = 'movies'

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('<int:pk>/', views.movie_detail, name='movie_detail'),
    path('add/', views.movie_create, name='movie_add'), 
    path('<int:pk>/edit/', views.movie_edit, name='movie_edit'),
    path('<int:pk>/delete/', views.movie_delete, name='movie_delete'),
    path('category/add/', views.category_add, name='category_add'),
    path('search/', views.search, name='search'),
]
