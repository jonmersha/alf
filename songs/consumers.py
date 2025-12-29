import json
from channels.generic.websocket import AsyncWebsocketConsumer

class LiveSongConsumer(AsyncWebsocketConsumer):
    # This replaces the 'label' or 'connect' error
    async def connect(self):
        self.room_group_name = 'live_program'

        # Join the group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        # Leave the group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    # Receive message from the group
    async def song_update(self, event):
        # Send data to the Flutter app via WebSocket
        await self.send(text_data=json.dumps({
            'title': event['title'],
            'lyrics': event['lyrics'],
            'youtubeId': event['youtubeId'],
        }))