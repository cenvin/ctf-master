# 20261119 CRYPTO · [DASCTF 2024暑期挑战赛｜为热爱，并肩作战]DAS_DSA

## 题目

- 来源：PCHAL-2026-3877（Easy）
- 题型：CRYPTO

## 信号

DSA nonce:k=b2l(pad(msg)^KEY)KEY32位DAS字符即flag,gift给p256q/x公钥,31条签名

## 突破口

已确认线性化:KEY[j]用one-hot s[j][t],k_i线性于96个s+私钥x,签名式k*si=h+x*r modq线性

## 弯路 / 陷阱

缺思路:方程欠定(65自由度/30独立式)需one-hot+格LLL消元,z3通用求解150s超时,库已卡三次

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
