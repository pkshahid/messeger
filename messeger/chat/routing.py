from django.urls import re_path,path
from . import consumers

websocket_urlpatterns = [
    # re_path(r'ws/chat/(?P<room_slug>\w+)/$', consumers.ChatConsumer.as_asgi()),
    path('ws/chat/<path:room_slug>/', consumers.ChatConsumer.as_asgi(),name="chat-room-socket"),
]