# 20261117 CRYPTO · [DASCTF X BUUOJ 五月大联动]MenezesVanstone

## 题目

- 来源：PCHAL-2026-3720（Easy）
- 题型：CRYPTO

## 信号

MV 加密仅 1 条曲线方程 y2^2*m1^3=m2^2*(x2^3+a*x2*m1^2+b*m1^3) mod p

## 突破口

未知 m1 低 13 字节(z~2^103)与 m2 高位 X~2^152,需 Coron 双变量 Coppersmith,基础格 det 条件不满足

## 弯路 / 陷阱

p=secp384r1 素数,2^320X+K 有回绕;基础 shifts 构造 det^(1/dim)>>p^m;缺 sage

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
