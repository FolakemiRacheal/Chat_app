from django.urls import path
from .consumers import ChatConsumer

websocket_urlpattern = [
    path('ws/notification/<str:room_name>/', ChatConsumer.as_asgi()),
]