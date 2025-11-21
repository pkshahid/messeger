from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path('', views.chat_home, name='chat_home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('chat/', views.chat_room, name='chat_room'),
    path('chat/<slug:room_slug>/', views.chat_room, name='chat_room'),
    path('start-chat/', views.get_or_create_private_room, name='start_chat'),
    path('start-chat/<int:user_id>/', views.get_or_create_private_room, name='start_chat'),
    path('create-group/', views.create_group, name='create_group'),
]