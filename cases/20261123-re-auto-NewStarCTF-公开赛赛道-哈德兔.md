# 20261123 RE · [NewStarCTF 公开赛赛道]哈德兔的口

## 题目

- 来源：PCHAL-2026-4867（Easy）
- 题型：RE

## 信号

APK native check是RC4,key=decode(decode(s)),decode是自定义base64(位运算+末尾反转)

## 突破口

用androguard逆出K方法全常量,s字段和decode常量都拿到;bionic依赖libc版本LIBC不匹配,patched后仍失败

## 弯路 / 陷阱

缺工具:需NDK sysroot或unicorn完整模拟JNI,超预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
