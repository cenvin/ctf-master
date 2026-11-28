# 20261116 CRYPTO · [NewStarCTF 2023 公开赛道]eazy_crt

## 题目

- 来源：PCHAL-2026-3822（Easy）
- 题型：CRYPTO

## 信号

py源码给m/n/S_/S且CRT组合Sp=(m+t)^dp与Sq=m^dq

## 突破口

CRT故障注入:gcd(pow(S_,65537,n)-m,n)分离出q,p=n/q,md5(str(p))

## 弯路 / 陷阱

rsa_extra未分解成功,gamma/c1/c2/S全是干扰,p与q勿颠倒

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
