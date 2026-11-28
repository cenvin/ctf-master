# 20261123 RE · [SCTF2019]music

## 题目

- 来源：PCHAL-2026-0658（Easy）
- 题型：RE

## 信号

APK逆向+res/raw/sctf.db

## 突破口

变形RC4密钥=md5(hellosctf大写),WP查得flag

## 弯路 / 陷阱

陷阱:原文sctf{}需改包flag{},6ONG要改SONG;读库无命中靠搜索

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
