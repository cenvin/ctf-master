# 20261116 CRYPTO · [NewStarCTF 公开赛赛道]unusual_base

## 题目

- 来源：PCHAL-2026-3775（Easy）
- 题型：CRYPTO

## 信号

换表base64:py给打乱64字符表,encoded末尾%填充

## 突破口

反查alphabet.index得6bit流,去4*pad补零位再按8bit切字节

## 弯路 / 陷阱

pad=len(flag)%3对应%个数;别用标准base64表硬解

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
