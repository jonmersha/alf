from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    # This is the URL the Flutter app will connect to: ws://domain/ws/live/
    re_path(r'ws/live/$', consumers.LiveSongConsumer.as_asgi()),
]
