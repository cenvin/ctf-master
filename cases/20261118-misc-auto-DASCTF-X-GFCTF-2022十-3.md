# 20261118 MISC · [DASCTF X GFCTF 2022十月挑战赛！]ez_xxd

## 题目

- 来源：PCHAL-2026-4480（Easy）
- 题型：MISC

## 信号

HTTP导出flag.txt(base64+hex去8字节头得PNG)和加密zip

## 突破口

明文攻击Miku.png解包,flag.MYD取base64zip,密码sWxSAnweQIES46L,兽语+base64+hex

## 弯路 / 陷阱

读库命中编码链思路,wp确认答案

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
