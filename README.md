# 《火影忍者》手游 官方命名与译名规范

> 用途：整理《火影忍者》手游官方 CGI 动画 / 视频时，统一中文命名与角色术语译名。
> 后续下载视频、批量重命名、做字幕/资料整理时，直接复用本规范与对照表。

---

## 一、官方名称规范（强制）

| 项 | 规范 | 说明 |
|---|---|---|
| 游戏名 | **《火影忍者》手游** | 大陆地区正式名，带书名号 `《》`；**不写** "OL" / "Online" |
| 研发 / 发行 | 魔方工作室群研发，腾讯发行 | 官方正版火影格斗手游 |
| 周年庆盛典 | **「重燃祭」** | 对应英文 `Reignite Festival`（线下盛典【火影重燃祭】，十周年主题"意志重燃"） |
| 官方网站 | https://hyrz.qq.com/main.shtml | 译名校验以官网/官方物料为准 |

> ⚠️ B 站 `441897078`（火影忍者手游情报君）为情报/爆料向账号，**非官方发布号**，仅供参考，不作为命名依据。

---

## 二、角色 / 术语 大陆官方译名对照

### 角色
| 英文 | 中文 |
|---|---|
| Naruto Uzumaki | 漩涡鸣人 |
| Sasuke | 佐助 |
| Obito Uchiha | 宇智波带土 |
| Shisui Uchiha | 宇智波止水 |
| Pain | 佩恩 |
| Konan | 小南 |
| Kimimaro | 君麻吕 |
| Danzo | 团藏 |
| Orochimaru | 大蛇丸 |
| Kabuto | 药师兜 |
| Anko | （御手洗）红豆 |
| Tsunade | 纲手 |
| Mei Terumi | 照美冥 |
| Ay | 艾（四代雷影） |
| Gaara | 我爱罗 |
| Shukaku | 守鹤 |
| Deidara | 迪达拉 |
| Kurotsuchi | 黑土 |
| Akatsuchi | 赤土 |
| Choji | 秋道丁次 |
| Sai | 佐井 |
| Asuma | 阿斯玛 |
| Tenten | 天天 |
| Neji Hyuga | 日向宁次 |
| Hinata Hyuga | 日向雏田 |
| Hanabi Hyuga | 日向花火 |
| Rock Lee | 李洛克 |
| Bruce Lee | 李小龙 |

### 术语
| 英文 | 中文 |
|---|---|
| Ten Tails Jinchuriki | 十尾人柱力 |
| Sword of Nunoboko | 天沼矛 |
| Susano'o | 须佐能乎 |
| Kurama Link | 九喇嘛连结 |
| JKD (Jeet Kune Do) | 截拳道 |
| Wing Chun | 咏春 |
| Tai Chi | 太极 |
| Wudang / Emei | 武当 / 峨眉 |
| Grandmaster | 宗师 |

### 剧场版官方片名
| 英文 | 中文 |
|---|---|
| Bonds: Naruto Shippuden the Movie | 《火影忍者疾风传 剧场版：羁绊》 |
| The Will of Fire | 《火影忍者疾风传 剧场版：火之意志》 |
| Road to Ninja: Naruto the Movie | 《火影忍者剧场版：忍者之路》 |
| THE LAST: Naruto the Movie | 《THE LAST -火影忍者剧场版-》 |

### 生肖年（新春贺岁 CGI）
🐭鼠 / 🐮牛 / 🐯虎 / 🐰兔 / 🐉龙 / 🐍蛇 / 🐴马 …… 按对应年份补全（如 2026=马年）。

---

## 三、文件清单

| 文件 | 说明 |
|---|---|
| `火影手游CGI播放列表_中英对照.json` | 结构化数据（`index / en / cn`），供脚本调用、批量重命名 |
| `火影手游CGI播放列表_中英对照.txt` | 人类可读的中英对照清单（01~26） |
| `get_playlist.py` | YouTube 播放列表标题抓取脚本（标准库 urllib，无需安装 yt-dlp） |

数据来源播放列表：`Naruto Mobile - Exclusive CGI Animation`
https://www.youtube.com/playlist?list=PLyhNQLFtI2280mnQAenoWrxlfH4hnIkvW

---

## 四、使用方式

抓取/更新播放列表标题（列表有新增视频时重跑）：

```bash
py get_playlist.py
```

> 脚本会把原始英文标题写入 `playlist_titles_raw.json`；新增条目按本规范补译后追加到中英对照文件即可。
