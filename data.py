# Take all songs data in songs.txt.
def fetch_songs() -> list[dict[str, str]]:
    raw_songs: list[dict[str, str]] = []
    with open("songs.txt", "r") as file:
        for raw_line in file.readlines():
            raw_song_line: list[str] = raw_line.split("|")
            id = raw_song_line[0]
            title = raw_song_line[1]
            artist = raw_song_line[2]
            genre = raw_song_line[3]
            raw_songs.append(
                {
                    "id": id,
                    "title": title,
                    "artist": artist,
                    "genre": genre
                }
            )
            
    # EXAMPLE OUTPUT
    # [
    #   {
    #      'id': 'S1', 
    #      'title': 'MARIPOSA', 
    #      'artist': 'Peach Tree Rascals', 
    #      'genre': 'Indie'
    #   }
    # ]
    return raw_songs

# Take all playlists in playlists.txt.
def fetch_playlists() -> list[dict[str, str]]:
    raw_playlists: list[dict[str, str]] = []
    with open("playlists.txt", "r") as file:
        for raw_line in file.readlines():
            raw_playlist_line = raw_line.split("|")
            raw_playlists.append({
                "id": raw_playlist_line[0],
                "playlist": raw_playlist_line[1],
                "mood": raw_playlist_line[2],
            })
            
    # EXAMPLE OUTPUT
    # [
    #   {
    #      'id': 'P1', 
    #      'playlist': 'Liked Songs', 
    #      'mood': 'Happy'
    #   }
    # ]
    return raw_playlists

# Take all listenings data in listening.txt.
def fetch_listening() -> list[dict[str, str]]:
    raw_listening: list[dict[str, str]] = []
    with open("listening.txt", "r") as file:
        for _ in file.readlines():
            raw_lines = _.split("|")
            raw_listening.append({
                "song_id": raw_lines[0],
                "playcount": raw_lines[1],
                "rating": raw_lines[2]
            })
            
    # EXAMPLE OUTPUT
    # [
    #   {
    #      'SONG_id': 'S1', 
    #      'playcount': '1000', 
    #      'rating': '5'
    #   }
    # ]
    return raw_listening

# Take all playlist's songs in playlist_songs.txt.
def fetch_playlist_songs(playlist_id: str) -> list[str]:
    songs: list[str] = []
    with open("playlist_songs.txt", "r") as file:
        for raw_line in file.readlines():
            line = raw_line.strip().split("|", 1)
            
            # When there is an playlist_songs 'P1' without following '|...' or 'P1|S1', so skip it.
            if len(line) != 2:
                continue
            
            current_playlist_id, songs_data = line
            if not current_playlist_id or not songs_data:
                continue
            
            if current_playlist_id != playlist_id:
                continue
            
            for song in songs_data.split(";"):
                song.strip()
                if song and not song in songs:
                    songs.append(song)            
    songs.sort()
    return songs