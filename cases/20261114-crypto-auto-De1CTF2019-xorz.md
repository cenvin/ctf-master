# 20261114 CRYPTO · [De1CTF2019]xorz

## 题目

- 来源：PCHAL-2026-1050（Easy）
- 题型：CRYPTO

## 信号

源码c=p^key[i%k]^salt[i%14],salt=WeAreDe1taTeam,key=flag内容

## 突破口

逐字节消salt后枚举k按列英文频率加权爆破,IC最高k=30还原十四行诗得key

## 弯路 / 陷阱

纯可打印率评分误判乱码解;classical.py字母级vigenere不适用字节异或

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
