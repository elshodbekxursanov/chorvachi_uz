from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('ad/<int:pk>/', detail, name='detail'),
    path('create/', create_ad, name='create'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('favorite/<int:pk>/', add_favorite, name='favorite'),
    path('favorites/', favorites, name='favorites'),
]