import requests

cache = {}


def get_art(track):
    key = (track.artist, track.title)
    if key not in cache:
        try:
            results = requests.get(
                "https://itunes.apple.com/search",
                params={"term": f"{track.artist} {track.title}",
                        "entity": "song", "limit": 10, "country": "GB"},
                timeout=5,
            ).json()["results"]
        except Exception:
            return None
        matches = [r for r in results
                   if track.artist.lower() in r.get("artistName", "").lower()]
        best = next((r for r in matches
                     if track.album.lower() in r.get("collectionName", "").lower()),
                    matches[0] if matches else None)
        cache[key] = (best["artworkUrl100"].replace("100x100", "512x512")
                      if best else None)
    return cache[key]