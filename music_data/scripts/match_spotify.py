import pandas as pd
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import time

client_id = "ab7a345b9c9745d2aadc372f47df2650"
client_secret = "1e60c764a36943d09eaec85aefebffef"

sp = spotipy.Spotify(
    auth_manager=SpotifyClientCredentials(
        client_id=client_id,
        client_secret=client_secret
    )
)

df = pd.read_csv("../data/billboard_1990_2020_top100.csv")

# df = df[df["year"].between(1990,1992)]

results = []

for _, row in df.iterrows():
    query = f"{row['title']} {row['artist']}"
    search = sp.search(q=query, type="track", limit=1)

    items = search["tracks"]["items"]
    if len(items) == 0:
        continue

    track = items[0]

    results.append({
        "year": int(row["year"]),
        "year_rank": int(row["year_rank"]),
        "title": track["name"],
        "artist": track["artists"][0]["name"],
        "spotify_id": track["id"],
        "weeks": int(row["weeks"]) if "weeks" in row and pd.notna(row["weeks"]) else 0
    })

    time.sleep(0.3)

spotify_df = pd.DataFrame(results)
spotify_df.to_csv("../data/spotify_enriched_1.csv", index=False)

print(spotify_df.head())