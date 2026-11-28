# 20261120 MISC · [Dest0g3 520迎新赛]Easy predict

## 题目

- 来源：PCHAL-2026-4421（Easy）
- 题型：MISC

## 信号

Solidity合约预测下一区块blockhash,给ropsten历史tx

## 突破口

库精确命中:查部署块号+1算blockhash

## 弯路 / 陷阱

缺环境:ropsten废弃,RPC/etherscan均无响应

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
