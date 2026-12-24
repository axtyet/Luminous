# 目录
- [起点](#起点)
- [Spotify](#spotify)
- [Spotify歌词翻译](#spotify歌词翻译)
- [哔哩哔哩](#哔哩哔哩)
- [贴吧](#贴吧)

**_点击下方各自链接,查看能去哪些广告_**

## 起点
> Loon和Surge均支持对tcp链接进行解密,可以完美去广告
> qx目前不支持对TCP链接进行MITM,需全程开启代理软件

qx去广告无效的解决办法:

目前只能删除起点app,重新下载安装使用

| 软件 | 链接 |
| :-----| :---- |
| Surge | https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/module/qidian.sgmodule |
| Loon | https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/plugin/qidian.plugin |
| qx | Rewrite:https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/module/qidian.conf |


## Spotify
> 需要系统版本>=iOS15  
> Spotify音质不能设置为超高

| 软件 | 链接 |
| :-----| :---- |
| Surge | https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/module/spotify.module |
| Loon | https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/plugin/spotify.plugin |
| qx | Rewrite:https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/module/spotify.conf |


## Spotify歌词翻译
> https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/js/spotify-lyric.js


## 哔哩哔哩
> 需要系统版本>=iOS15

| 软件 | 链接 |
| :-----| :---- |
| Surge | https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/module/bilibili.sgmodule |
| Loon | https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/plugin/bilibili.plugin |
| qx | Filter:https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/rule/bilibili-ad-qx.list  <br> Rewrite:https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/module/bilibili-qx.conf |


## 贴吧
> 需要系统版本>=iOS15

| 软件 | 链接 |
| :-----| :---- |
| Surge | https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/module/tieba.sgmodule |
| Loon | https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/plugin/tieba.plugin |
| qx | Filter:https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/rule/tieba-ad-qx.list  <br> Rewrite:https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/app2smile/module/tieba-qx.conf |
