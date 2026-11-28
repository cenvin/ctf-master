# 20261113 MISC · [湖南省赛2019]Findme

## 题目

- 来源：PCHAL-2026-0516（Easy）
- 题型：MISC

## 信号

五段base64分散在5个PNG(二维码/伪7z的618.txt/chunkcrc/exifArtist/文件尾)

## 突破口

按1-5-4-2-3拼接解码

## 弯路 / 陷阱

本地无stegsolve,二维码段靠writeup补齐

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
