import bisect
import hashlib
import json
import re
from pathlib import Path

import requests

CACHE = Path(__file__).parent / "cache"
STAMP = re.compile(r"\[(\d+):(\d+(?:\.\d+)?)\]")


def parse_lrc(text):
    lines = []
    for raw in text.splitlines():
        words = STAMP.sub("", raw).strip()
        for minutes, seconds in STAMP.findall(raw):
            lines.append((int(minutes) * 60 + float(seconds), words))
    return sorted(lines)


def line_at(lines, position):
    index = bisect.bisect_right([t for t, _ in lines], position) - 1
    return lines[index][1] if index >= 0 else ""


def get_lines(track):
    key = f"{track.artist}|{track.title}|{round(track.duration)}"
    path = CACHE / (hashlib.sha1(key.encode()).hexdigest() + ".json")
    if path.exists():
        return parse_lrc(json.loads(path.read_text(encoding="utf-8")))

    response = requests.get(
        "https://lrclib.net/api/get",
        params={"track_name": track.title, "artist_name": track.artist,
                "album_name": track.album, "duration": round(track.duration)},
        headers={"User-Agent": "Rosalette/0.1"},
        timeout=10,
    )
    if response.status_code == 404:
        synced = ""
    else:
        response.raise_for_status()
        synced = response.json().get("syncedLyrics") or ""

    CACHE.mkdir(exist_ok=True)
    path.write_text(json.dumps(synced), encoding="utf-8")
    return parse_lrc(synced)