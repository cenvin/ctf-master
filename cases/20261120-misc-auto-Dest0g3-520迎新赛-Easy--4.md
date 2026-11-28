# 20261120 MISC · [Dest0g3 520迎新赛]Easy predict

## 题目

- 来源：PCHAL-2026-4421（Easy）
- 题型：MISC

## 信号

Solidity合约query需提交blockhash(seed)才返回flag,flag存immutable合约字节码hex里

## 突破口

给ropsten历史tx,需查部署块号+1取blockhash或读合约bytecode

## 弯路 / 陷阱

etherscan超时ropsten废弃无RPC,公开wp只讲方法未给flag,库3次确认卡此

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
