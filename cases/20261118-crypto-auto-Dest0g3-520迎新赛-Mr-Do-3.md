# 20261118 CRYPTO · [Dest0g3 520迎新赛]Mr.Doctor

## 题目

- 来源：PCHAL-2026-3757（Easy）
- 题型：CRYPTO

## 信号

给LCG截断输出+SHA256分块异或

## 突破口

爆破低12位状态+二次同余解seed,hexdigest转整数字典匹配4字节块

## 弯路 / 陷阱

sha256需hexdigest().encode()非digest,UUID块含-,前缀Dest0g3

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
