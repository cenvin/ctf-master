# 20261115 CRYPTO · [CISCN2018]sm

## 题目

- 来源：PCHAL-2026-1065（Easy）
- 题型：CRYPTO

## 信号

512个ps最低置位唯一,r是子集XOR,ef为AES-ECB密文

## 突破口

按2-adic估值升序贪心还原choose,md5出key解密ef

## 弯路 / 陷阱

别被同目录附件.txt的RSA共模数据带偏

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
