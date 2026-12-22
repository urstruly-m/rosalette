# Rosalette

Live, line-by-line Spotify lyrics on your Discord profile, with genre emojis and cover art. No paid APIs, and no Discord account token.

## Features

- Synced lyrics from [LRCLIB](https://lrclib.net), cached locally
- An emoji that matches the song's genre
- Album art for the current song
- Runs in a terminal or silently in the background

## Requirements

- Windows 10 (1809 or later) or Windows 11
- Python 3.10 or later
- Spotify and Discord desktop apps (free accounts work)

## Setup

1. Create an application at https://discord.com/developers/applications. Its name appears after "Listening to". Copy the **Application ID**.
2. In Discord, go to Settings, then Activity Privacy, and turn on activity sharing.
3. Download this project, open PowerShell in its folder and run:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

4. In `lyrics.py`, set `CLIENT_ID` to your Application ID.
5. Play a song, then run:

```powershell
.venv\Scripts\python lyrics.py
```

Press **P** to pause and **Q** to quit.

## Personalise your emojis

Open `genre.py`.

**Change a genre's emoji** by editing `EMOJIS`. Keep `k-pop` and `j-pop` above `pop`, or they will be treated as ordinary pop.

**Give an artist their own emoji**, which is handy for styles iTunes doesn't label, such as dark pop:

```python
ARTISTS = {"artist name": "🖤"}
```

**Mark favourite songs:**

```python
FAVOURITES = {"song title": "❤️"}
```

Write names in lowercase, exactly as Spotify shows them. Favourites override artists, and artists override genres. Restart Rosalette after saving.

## Run in the background

From the project folder:

```powershell
$s = (New-Object -ComObject WScript.Shell).CreateShortcut("$([Environment]::GetFolderPath('Desktop'))\Rosalette.lnk")
$s.TargetPath = "$((Get-Location).Path)\.venv\Scripts\pythonw.exe"
$s.Arguments = "lyrics.py"
$s.WorkingDirectory = (Get-Location).Path
$s.Save()
```

Double-click the desktop icon once. To stop it:

```powershell
Get-CimInstance Win32_Process -Filter "name='pythonw.exe'" | Where-Object CommandLine -like '*lyrics.py*' | ForEach-Object { Stop-Process -Id $_.ProcessId -ErrorAction SilentlyContinue }
```

To start at login, copy the shortcut into the folder opened by `shell:startup` (Win+R).

## Troubleshooting

- **Nothing on your profile:** use the Discord desktop app and check Activity Privacy and your Application ID.
- **Song not detected:** use the Spotify desktop app. If you installed Spotify as a Chrome app, change the `"spotify"` filter in `player.py` to match the name Windows reports for it.
- **No lyrics:** LRCLIB may not have a synced version of that song.
- **Lyrics early or late:** adjust `OFFSET` in `lyrics.py`.
- **Skipped lines:** Discord limits how often activity can update.

## Credits and disclaimer

Lyrics come from LRCLIB; genres and artwork from the iTunes Search API. Rosalette is not affiliated with Discord, Spotify or Apple.
