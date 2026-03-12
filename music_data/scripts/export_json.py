import pandas as pd

# 读取数据
billboard = pd.read_csv("../data/spotify_enriched.csv")
spotify = pd.read_csv("../data/spotify_features_dataset.csv")

# 统一列名
spotify = spotify.rename(columns={
    "track_name": "title",
    "artists": "artist"
})

# 小写方便匹配
billboard["title"] = billboard["title"].str.lower()
billboard["artist"] = billboard["artist"].str.lower()

spotify["title"] = spotify["title"].str.lower()
spotify["artist"] = spotify["artist"].str.lower()

# 合并
merged = pd.merge(
    billboard,
    spotify[["title","artist","tempo","danceability","energy","valence"]],
    on=["title","artist"],
    how="left"
)

# 保存
merged.to_csv("../data/final_dataset.csv", index=False)

print(merged.head())