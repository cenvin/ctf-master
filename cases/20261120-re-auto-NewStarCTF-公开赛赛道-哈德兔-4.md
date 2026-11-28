# 20261120 RE · [NewStarCTF 公开赛赛道]哈德兔的口

## 题目

- 来源：PCHAL-2026-4867（Easy）
- 题型：RE

## 信号

APK+libcheck.so,OLLVM混淆decode=reverse+自定义base64,check用RC4

## 突破口

尝试C桩dlopen调JNI函数,so依赖bionic LIBC符号glibc无法满足

## 弯路 / 陷阱

缺安卓模拟环境,超4分钟铁律

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
