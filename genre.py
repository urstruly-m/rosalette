import requests

# Keys are matched against the iTunes genre name, in lowercase.
# Order matters: "k-pop" and "j-pop" must come before "pop".
EMOJIS = {
    "k-pop": "🫰", "j-pop": "🎐", "pop": "✨", "hip-hop": "🔥", "r&b": "💜",
    "rock": "🎸", "metal": "🤘", "alternative": "🌙", "country": "🤠",
    "dance": "🪩", "electronic": "⚡", "singer/songwriter": "🍂",
    "latin": "💃", "jazz": "🎷", "classical": "🎻", "soundtrack": "🎬",
}
DEFAULT = "🎵"

# Personalise these (names in lowercase). See the README.
ARTISTS = {}
FAVOURITES = {}

cache = {}


def get_emoji(track):
    title, artist = track.title.lower(), track.artist.lower()
    if title in FAVOURITES:
        return FAVOURITES[title]
    if artist in ARTISTS:
        return ARTISTS[artist]
    key = (artist, title)
    if key not in cache:
        try:
            results = requests.get(
                "https://itunes.apple.com/search",
                params={"term": f"{track.artist} {track.title}",
                        "entity": "song", "limit": 1, "country": "GB"},
                timeout=5,
            ).json()["results"]
        except Exception:
            return DEFAULT
        genre = results[0].get("primaryGenreName", "").lower() if results else ""
        cache[key] = next((e for g, e in EMOJIS.items() if g in genre), DEFAULT)
    return cache[key]
