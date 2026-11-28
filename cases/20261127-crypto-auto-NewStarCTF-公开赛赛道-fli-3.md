# 20261127 CRYPTO · [NewStarCTF 公开赛赛道]flip-flop

## 题目

- 来源：PCHAL-2026-3784（Easy）
- 题型：CRYPTO

## 信号

AES-CBC题,附件task.py拿到authcode=IV+密文

## 突破口

突破口:改IV=IV⊕NewStarCTFer____⊕AdminAdmin______即可伪造admin明文

## 弯路 / 陷阱

陷阱:靶机TCP代理持续TARGET NOT FOUND无后端容器,环境故障非缺思路

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
