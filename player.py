from dataclasses import dataclass
from datetime import datetime, timezone

from winrt.windows.media.control import (
    GlobalSystemMediaTransportControlsSessionManager as Manager,
    GlobalSystemMediaTransportControlsSessionPlaybackStatus as Status,
)


@dataclass
class Track:
    title: str
    artist: str
    album: str
    duration: float
    position: float
    playing: bool


class SMTCPlayer:
    def __init__(self):
        self.manager = None

    async def now_playing(self):
        if self.manager is None:
            self.manager = await Manager.request_async()
        for session in self.manager.get_sessions():
            if "spotify" in session.source_app_user_model_id.lower():
                break
        else:
            return None

        info = await session.try_get_media_properties_async()
        timeline = session.get_timeline_properties()
        playing = session.get_playback_info().playback_status == Status.PLAYING
        position = timeline.position.total_seconds()
        if playing:
            age = datetime.now(timezone.utc) - timeline.last_updated_time
            position += age.total_seconds()
        return Track(info.title, info.artist, info.album_title,
                     timeline.end_time.total_seconds(), position, playing)


if __name__ == "__main__":
    import asyncio
    print(asyncio.run(SMTCPlayer().now_playing()))