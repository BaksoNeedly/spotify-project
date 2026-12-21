# Take all songs data in songs.txt.
def fetch_songs() -> list[dict[str, str]]:
    raw_songs: list[dict[str, str]] = []
    with open("songs.txt", "r") as file:
        for raw_line in file.readlines():
            raw_line = raw_line.strip()

            if not raw_line:
                continue

            raw_song_line: list[str] = raw_line.split("|")
            if len(raw_song_line) != 4:
                continue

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

# Search for a song by id, then return data. But when the song is not found, then return None.
def fetch_song(target_id: str) -> dict[str, str] | None:
    songs = fetch_songs()
    target_song = None
    
    if not songs:
        return None
    for song in songs:
        song_id = song.get("id")
        if not song_id or song_id != target_id:
            continue
        
        target_song = song
        
    # EXAMPLE OUTPUT
    # [
    #   {
    #      'id': 'S1', 
    #      'title': 'MARIPOSA', 
    #      'artist': 'Peach Tree Rascals', 
    #      'genre': 'Indie'
    #   }
    # ]
    return target_song

# Take all playlists in playlists.txt.
def fetch_playlists() -> list[dict[str, str]]:
    raw_playlists: list[dict[str, str]] = []
    with open("playlists.txt", "r") as file:
        for raw_line in file.readlines():
            raw_line = raw_line.strip()
            
            parts = raw_line.split("|")

            if len(parts) != 3:
                continue
            
            raw_playlists.append({
                "id": parts[0],
                "playlist": parts[1],
                "mood": parts[2],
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
def fetch_listenings() -> list[dict[str, str]]:
    raw_listening: list[dict[str, str]] = []
    with open("listening.txt", "r") as file:
        for _ in file.readlines():
            _ = _.strip()

            raw_lines = _.split("|")
            if len(raw_lines) != 3:
                continue

            raw_listening.append({
                "song_id": raw_lines[0],
                "playcount": raw_lines[1],
                "rating": raw_lines[2]
            })
            
    # EXAMPLE OUTPUT
    # [
    #   {
    #      'song_id': 'S1',
    #      'playcount': '1000', 
    #      'rating': '5\n'
    #   }
    # ]
    return raw_listening

# Fetch one listening record by song ID.
def fetch_listening(target_song_id: str) -> dict[str, str] | None:
    for listening in fetch_listenings():
        song_id = listening.get("song_id", "").strip()
        if song_id.upper() == target_song_id.strip().upper():
            # EXAMPLE OUTPUT
            # {
            #   'song_id': 'S1',
            #   'playcount': '1000',
            #   'rating': '5\n'
            # }
            return listening

    return None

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
    
    # EXAMPLE OUTPUT
    # [
    #   'S1',
    #   'S2
    # ]
    #
    return songs

# Get the next song id.
# Providing an id for 'save song' function.
def get_next_song_id() -> str:
    songs = fetch_songs()
    
    if not songs:
        return "S0"
    
    ids: list[int] = []
    for song in songs:
        id = song.get("id")
        
        if not id:
            return "S0"
        
        ids.append(int(id[1:]))
        
    # EXAMPLE OUTPUT
    # S2
    return f"S{max(ids)+1}"

        
def fetch_songs_by_genre(genre: str) -> list[dict[str, str]]:
    results: list[dict[str, str]] = []
    
    for song in fetch_songs():

        song_genre = song.get("genre")
        if not song_genre or song_genre != genre:
            continue
        
        results.append(song)
        
    # EXAMPLE OUTPUT
    # [
    #   {
    #     'id': 'S1',
    #     'title': 'MARIPOSA',
    #     'artist': 'Peach Tree Rascals',
    #     'genre': 'Indie'
    #   }
    # ]
    return results

def get_top_song() -> dict[str, str] | None:
    result: dict[str, str] = {}
    
    for listening in fetch_listenings():
        playcount = int(listening.get("playcount", 0))
        
        if not playcount:
            continue
        
        if not result:
            result = listening
        elif playcount > int(result.get("playcount", 0)):
            result = listening
    
    song = None        
    listening_song_id = result.get("song_id")
    if listening_song_id:
        song = fetch_song(listening_song_id)
        
    return song
            
def get_top_genre_song() -> tuple[str, list[dict[str, str]]] | None:
    results: tuple[str, list[dict[str, str]]] | None = None
    
    top_song = get_top_song()
    if top_song:
        genre = top_song.get("genre")
        
        if genre:
            songs: list[dict[str, str]] = []
            for song in fetch_songs_by_genre(genre):
                songs.append(song)
            results = (genre, songs)
    return results

# EXAMPLE OUTPUT
# (
#   'Sad\n',
#   [
#     {
#       'id': 'S1',
#       'title': 'Lalu Biru',
#       'artist': 'Eleanor',
#       'genre': 'Sad'
#     }
#   ]
# )
