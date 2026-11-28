# 20261119 MISC · [Dest0g3 520迎新赛]Easy predict

## 题目

- 来源：PCHAL-2026-4421（Easy）
- 题型：MISC

## 信号

Solidity合约query需提交注册后区块的blockhash,给ropsten历史tx需链上取证

## 突破口

需查tx部署块号+1算blockhash

## 弯路 / 陷阱

ropsten测试网废弃且无RPC入口,etherscan API无响应,缺链上环境

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
