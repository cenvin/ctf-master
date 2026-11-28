# 20261119 MISC · [Dest0g3 520迎新赛]Easy predict

## 题目

- 来源：PCHAL-2026-4421（Easy）
- 题型：MISC

## 信号

Solidity:register设seed=block.number+1,query要blockhash(seed)+10ether买flag

## 突破口

需查Ropsten链上交易定位注册区块再取下一区块hash

## 弯路 / 陷阱

Ropsten测试网已废弃无法查链,缺链上环境

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
