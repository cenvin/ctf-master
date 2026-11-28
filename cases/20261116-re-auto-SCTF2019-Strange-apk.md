# 20261116 RE · [SCTF2019]Strange apk

## 题目

- 来源：PCHAL-2026-0661（Easy）
- 题型：RE

## 信号

apk含assets/data(异或加密的dex壳)与classes.dex,主活动隐藏需脱壳

## 突破口

官方writeup:前12位base64=c2N0ZntXM2xjMG1l→sctf{W3lc0me,后半~8t8...取偶数位去8,本地拼接一致

## 弯路 / 陷阱

assets/data是与syclover循环异或的壳;sctf{}须换flag{},偶数位下标别弄反

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
