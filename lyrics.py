import asyncio
import msvcrt

from player import SMTCPlayer
from provider import get_lines, line_at
from sink import DiscordSink
from genre import get_emoji
from art import get_art

CLIENT_ID = "PASTE_YOUR_APPLICATION_ID"
OFFSET = 0.5  # seconds; raise it if lyrics lag


async def main():
    player, sink = SMTCPlayer(), DiscordSink(CLIENT_ID)
    current, lines, paused = None, [], False
    try:
        while True:
            if msvcrt.kbhit():
                key = msvcrt.getwch().lower()
                if key == "q":
                    break
                if key == "p":
                    paused = not paused
                    print("Paused" if paused else "Resumed")

            track = await player.now_playing()
            if paused or not track or not track.playing or not track.title:
                await sink.clear()
                await asyncio.sleep(0.5)
                continue

            song = (track.artist, track.title, round(track.duration))
            if song != current:
                current = song
                print(f"Now playing: {track.title} by {track.artist}")
                try:
                    lines = await asyncio.to_thread(get_lines, track)
                except Exception as error:
                    print("Lyrics lookup failed:", error)
                    lines = []
                emoji = await asyncio.to_thread(get_emoji, track)
                art = await asyncio.to_thread(get_art, track)
                await asyncio.sleep(0.2)
                continue  # read a fresh position

            if lines:
                line = line_at(lines, track.position + OFFSET) or "♪ instrumental ♪"
            else:
                line = "♪ no synced lyrics ♪"
            await sink.show(f"{emoji} {line}", f"{track.title} by {track.artist}", art)
            await asyncio.sleep(0.25)
    finally:
        await sink.clear()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass