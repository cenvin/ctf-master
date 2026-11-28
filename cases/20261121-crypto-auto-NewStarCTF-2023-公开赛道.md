# 20261121 CRYPTO · [NewStarCTF 2023 公开赛道]Smart

## 题目

- 来源：PCHAL-2026-3831（Easy）
- 题型：CRYPTO

## 信号

异常曲线ECDLP题名Smart

## 突破口

需Smart攻击:Sage的Qp提升+形式群log,环境无sage

## 弯路 / 陷阱

自写padic标量乘val不降,pG未入形式群;曲线#E==p已验证

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
