# 20261120 RE · [NewStarCTF 公开赛赛道]哈德兔的口

## 题目

- 来源：PCHAL-2026-4867（Easy）
- 题型：RE

## 信号

APK com.newstarctf.decode,libcheck.so的decode/check+libfllaa.so,dex反射getMethod/invoke调base64

## 突破口

wp确认链:反射base64→RC4魔改加密(密钥Hikari#a0344y3y#1930121)比对数组,需frida hook native

## 弯路 / 陷阱

缺frida动态环境与IDA,wp的flag是图片无法文字提取,超预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
