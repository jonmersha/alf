from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Song

@api_view(['POST'])
def trigger_song(request):
    song_id = request.data.get('songId')
    song = Song.objects.get(id=song_id)

    # 1. Get the channel layer
    channel_layer = get_channel_layer()

    # 2. Broadcast to all participants
    async_to_sync(channel_layer.group_send)(
        'live_program',
        {
            'type': 'song_update', # Matches method name in Consumer
            'title': song.title,
            'lyrics': song.lyrics,
            'youtubeId': song.youtube_id,
        }
    )

    return Response({"status": "Success", "message": "Song pushed to live!"})