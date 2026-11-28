# 20261114 CRYPTO · [NewStarCTF 2023 公开赛道]滴啤

## 题目

- 来源：PCHAL-2026-3815（Easy）
- 题型：CRYPTO

## 信号

py给n、d%(p-1)=dp、c，e=65537；题面「不分解也能求」「滴啤」=dp

## 突破口

rsa_extra.py --dp 直接dp攻击成功k=1757，出flag{cd5ff82d-...}

## 弯路 / 陷阱

zsh无mapfile致首轮参数空报usage；改sed -n提取参数

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
