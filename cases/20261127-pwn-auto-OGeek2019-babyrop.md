# 20261127 PWN · [OGeek2019]babyrop

## 题目

- 来源：PCHAL-2026-0232（Easy）
- 题型：PWN

## 信号

OGEEK2019 babyrop,32位栈溢出ret2libc,二进制已下载

## 突破口

ERR 409环境配额:旧flip-flop靶机未释放,active=1/limit=1无法起新靶

## 弯路 / 陷阱

pwntools可用但剩时不足搭完整泄露链,环境限制非缺思路

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
