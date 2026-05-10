from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('home/', views.movie_list, name='movie_list'),
    path('movie/<int:pk>/', views.movie_detail, name='movie_detail'),
    path('person/<int:pk>/<int:movie_id>/', views.person_detail, name='person_detail'),
    path('search/', views.search_movies, name='search_movies'),
]