# 20261123 WEB · [NewStarCTF 2023 公开赛道]Unserialize？

## 题目

- 来源：PCHAL-2026-2932（Easy）
- 题型：WEB

## 信号

NewStarCTF反序列化evil类__destruct system ban cat/tac/more/tail/base

## 突破口

public属性cmd序列化长度需精确(私有\0evil\0cmd是9)

## 弯路 / 陷阱

start.sh泄露flag路径,用nl读

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
