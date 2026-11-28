# 20261118 MISC · [DASCTF X GFCTF 2022十月挑战赛！]滴滴图

## 题目

- 来源：PCHAL-2026-4479（Easy）
- 题型：MISC

## 信号

jpg实为PNG,尾部unicode解出this_is_paSS解内嵌zip得2.png

## 突破口

2.png改高露出假密码this_is_not_PASSWORD,反用它解开ffflaggg.zip

## 弯路 / 陷阱

mp3左声道摩斯hex=to_be_ctfer,提交要裸DASCTF{}壳不加flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
