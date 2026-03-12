import pandas as pd
import re
import unicodedata

def normalize_text(s):
    if pd.isna(s):
        return ""
    s = str(s).lower().strip()
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("utf-8")
    s = re.sub(r"\(feat\..*?\)", "", s)
    s = re.sub(r"\(featuring.*?\)", "", s)
    s = re.sub(r"feat\..*$", "", s)
    s = re.sub(r"featuring.*$", "", s)
    s = re.sub(r"\- remastered.*$", "", s)
    s = re.sub(r"\- version.*$", "", s)
    s = re.sub(r"\- live.*$", "", s)
    s = re.sub(r"\(.*?\)", "", s)
    s = s.replace("&", "and")
    s = re.sub(r"[^a-z0-9\s]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

# 读取 Billboard weekly 数据
df = pd.read_csv("../data/billboard1958-2021.csv")

# 假设字段名是 date / song / artist / rank
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df = df.dropna(subset=["date", "song", "artist", "rank"])

# 取 1990-2020
df["year"] = df["date"].dt.year
df = df[(df["year"] >= 1990) & (df["year"] <= 2020)].copy()

# 清洗
df["title_key"] = df["song"].apply(normalize_text)
df["artist_key"] = df["artist"].apply(normalize_text)

# 每周分数
df["score"] = 101 - df["rank"].astype(int)

# 年内聚合
yearly = (
    df.groupby(["year", "title_key", "artist_key"], as_index=False)
      .agg(
          total_score=("score", "sum"),
          best_rank=("rank", "min"),
          weeks_on_chart=("rank", "count"),
          title=("song", "first"),
          artist=("artist", "first")
      )
)

# 每年取前100
yearly = yearly.sort_values(["year", "total_score", "best_rank"], ascending=[True, False, True])
yearly["year_rank"] = yearly.groupby("year").cumcount() + 1
yearly_top100 = yearly[yearly["year_rank"] <= 100].copy()

yearly_top100.to_csv("../data/billboard_1990_2020_top100.csv", index=False, encoding="utf-8-sig")
print(yearly_top100.head())
print("rows =", len(yearly_top100))