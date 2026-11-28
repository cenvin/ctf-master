# 20261121 RE · [NewStarCTF 公开赛赛道]哈德兔的口

## 题目

- 来源：PCHAL-2026-4867（Easy）
- 题型：RE

## 信号

APK+JNI native so,题面谐音哈夫曼编码

## 突破口

dex与libcheck.so无直接flag,需jadx+IDA逆向so

## 弯路 / 陷阱

缺APK逆向时间

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
