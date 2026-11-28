# 20261120 MISC · [DASCTF X GFCTF 2022十月挑战赛！]ansic

## 题目

- 来源：PCHAL-2026-4478（Easy）
- 题型：MISC

## 信号

APK内picEncode.dex逆出encode.jpg滤镜,反变换还原出JWT

## 突破口

JWT签名HMAC爆破得W1lm->base64解flag.zip,class爆破得jphs密码bptsd

## 弯路 / 陷阱

大写I/小写l难辨,靠writeup正确JWT与结构锚定

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
