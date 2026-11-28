# 20261119 MISC · [Dest0g3 520迎新赛]Easy predict

## 题目

- 来源：PCHAL-2026-4421（Easy）
- 题型：MISC

## 信号

Solidity合约:regeist设seed=block.number+1,query需提交blockhash(seed)才返回flag,给ropsten历史tx需链上取证

## 突破口

读库精确命中:查tx部署块号+1算blockhash

## 弯路 / 陷阱

缺环境:ropsten测试网废弃无RPC,etherscan API超时WebFetch超时,无法取历史blockhash,库已卡

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
