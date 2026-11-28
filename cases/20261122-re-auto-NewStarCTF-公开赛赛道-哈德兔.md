# 20261122 RE · [NewStarCTF 公开赛赛道]哈德兔的口

## 题目

- 来源：PCHAL-2026-4867（Easy）
- 题型：RE

## 信号

APK含libcheck.so的JNI check/decode

## 突破口

逆出check=RC4(key,输入)比对0x30000的56字节目标,flag=decode(常量串)

## 弯路 / 陷阱

decode是自定义字母表SIMD base64,缺unicorn模拟字母表,超4分钟

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
