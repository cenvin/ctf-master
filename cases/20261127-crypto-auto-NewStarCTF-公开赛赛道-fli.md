# 20261127 CRYPTO · [NewStarCTF 公开赛赛道]flip-flop

## 题目

- 来源：PCHAL-2026-3784（Easy）
- 题型：CRYPTO

## 信号

AES-CBC翻转题需靶机取authcode

## 突破口

思路是IV^旧明文^目标明文翻转首块

## 弯路 / 陷阱

缺环境:网关TARGET_NOT_FOUND重启两次仍不通

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
