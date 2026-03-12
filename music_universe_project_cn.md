
# 音乐宇宙可视化项目文档（中文版）

## 1 项目目标
构建一个三维音乐可视化系统，让歌曲像星星一样分布在宇宙空间中。
用户可以通过空间结构和交互探索音乐数据。

主要目标：
- 观察音乐特征的空间分布
- 发现音乐风格的自然聚类
- 观察音乐随时间的演化
- 通过交互探索音乐数据

系统包含两个核心视图：
1. 时间演化星系（Timeline Galaxy）
2. 特征空间星系（Feature Space Galaxy）

---

## 2 数据来源

数据来源：Spotify Web API

主要字段：

| 字段 | 含义 |
|-----|-----|
tempo | 节奏速度（BPM） |
danceability | 舞动性 / 律动感 |
valence | 情绪明亮度 |
energy | 音乐能量 |
popularity | 歌曲热度 |
album.release_date | 发行日期 |
artist.genres | 音乐风格 |

---

## 3 可视化模式

### 3.1 时间演化星系（Timeline Galaxy）

三维坐标：

X = tempo  
Y = danceability  
Z = year  

视觉编码：

size = popularity  
color = genre cluster  
glow / brightness = energy  

用途：观察音乐在不同年代的发展变化。

---

### 3.2 特征空间星系（Feature Space Galaxy）

三维坐标：

X = tempo  
Y = danceability  
Z = valence  

时间处理：

year = slider / animation

视觉编码：

size = popularity  
color = genre cluster  
glow = energy

用途：观察音乐在特征空间中的聚类结构。

---

## 4 视觉映射函数

### size = popularity

size = s_min + (popularity/100)^1.5 * (s_max - s_min)

推荐参数：

s_min = 2  
s_max = 10

---

### brightness = energy

brightness = 0.6 + 0.2 * energy

---

### glow = energy

glow = g_min + energy^1.2 * (g_max - g_min)

推荐参数：

g_min = 0.1  
g_max = 1.0

---

## 5 风格聚类

| 类别 | 颜色 |
|-----|-----|
blues | 蓝色 |
jazz | 黄色 |
rock | 红色 |
electronic | 青色 |
pop_ballad | 粉色 |
hiphop_rap | 紫色 |
folk_country | 绿色 |
classical_score | 白色 |
other | 灰色 |

---

## 6 K-means 聚类

输入特征：

tempo  
danceability  
valence  
energy  

步骤：

1. 特征归一化
2. 运行 K-means
3. 生成 clusterId
4. 在可视化中高亮

---

## 7 透明度规则

透明度不用于主数据表达，只用于交互。

selected = 1.0  
same cluster = 0.7  
others = 0.15

---

## 8 Tooltip 信息

悬停显示：

歌曲名  
艺术家  
年份  
风格  
热度  
tempo  
danceability  
valence  
energy  

---

## 9 筛选与 Toggle

用户可以筛选：

风格：
Rock / Pop / Jazz / Electronic / HipHop

特征：
高 energy  
悲伤歌曲  
快乐歌曲  
慢歌  
快歌

年代：
1980s  
1990s  
2000s  
2010s  

---

## 10 Three.js 架构

核心模块：

SceneManager  
DataLoader  
DataProcessor  
StarField  
Shader  
UI  

---

## 11 数据流程

Spotify API  
↓  
Python 数据清洗  
↓  
生成 JSON 数据  
↓  
前端读取  
↓  
映射函数  
↓  
Three.js 渲染  

---

## 12 项目结构

music-universe-vis
│
├ data
│   └ songs.json
│
├ docs
│   └ music_universe_project_cn.md
│
├ src
│   ├ mapping.js
│   ├ genreMap.js
│   ├ clustering.js
│   ├ starField.js
│   └ app.js
│
└ README.md

---

## 13 开发路线

阶段 1
- 渲染基础星图

阶段 2
- 实现两种视图

阶段 3
- 添加交互

阶段 4
- 年份 slider 与动画

阶段 5
- 聚类分析

阶段 6
- 视觉优化

---

## 14 TODO

数据
- Spotify 数据抓取
- 数据清洗
- JSON 输出

可视化
- 星图渲染
- size 映射
- glow shader

交互
- tooltip
- cluster 高亮
- year slider

分析
- K-means
- cluster 统计

优化
- opacity 上下文
- toggle 筛选
- UI 美化

---

## 15 设计原则

1 避免重复编码  
2 空间维度表达结构  
3 size 表达热度  
4 glow 表达能量  
5 opacity 用于交互层级
