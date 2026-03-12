import pandas as pd

# 1. 读取 billboard + spotify_id
billboard = pd.read_csv("../data/spotify_enriched.csv")

# 2. 读取 kaggle features
spotify_features = pd.read_csv("../data/spotify_features_dataset.csv")

# 3. 改列名统一
spotify_features = spotify_features.rename(columns={
    "track_id": "spotify_id"
})

# 4. merge
merged = pd.merge(
    billboard,
    spotify_features[[
        "spotify_id",
        "tempo",
        "danceability",
        "energy",
        "valence"
    ]],
    on="spotify_id",
    how="left"
)

# 5. 看匹配率
print("总行数:", len(merged))
print("缺失 tempo:", merged["tempo"].isna().sum())

# 6. 填默认值
merged = merged.fillna({
    "tempo": 120,
    "danceability": 0.5,
    "energy": 0.5,
    "valence": 0.5
})

# 7. 保存
merged.to_csv("../data/final_dataset_1990_2020.csv", index=False)

print(merged.head())