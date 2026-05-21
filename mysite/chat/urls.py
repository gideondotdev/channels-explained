from django.urls import path
from . import views


urlpatterns = [
    
    path("", views.index, name="index"),
    path("<str:room_name>/", views.room, name="room"),
    path('search/user',views.search,name='search'),
    path('chats/message',views.private_chat,name='private')
]

