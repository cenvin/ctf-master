# 20261128 CRYPTO · [DASCTF2024八月开学季！新生逐浪，热血向前]EZsignin

## 题目

- 来源：PCHAL-2026-3882（Easy）
- 题型：CRYPTO

## 信号

ECDSA类HNP:sb=r+t*w,泄露sb/r高28位,retbar取x低65位

## 突破口

构造HNP格LLL/BKZ(qflll)恢复w,求得候选误差0.9*2^100但w*G!=B_pub

## 弯路 / 陷阱

假解,10样本28位泄露不足或格缩放失衡,缺sage结构化解法

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
