# Final Project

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

fetch_songs()
print(fetch_songs())