# 20261118 CRYPTO · [GXYCTF2019]CommonModulusAttack

## 题目

- 来源：PCHAL-2026-1081（Easy）
- 题型：CRYPTO

## 信号

24组n=pq+new.txt为AES加密的c=init^17modn,Java Random题

## 突破口

库载:Hastad重放种子可到m,末段逆generate_init_state单向

## 弯路 / 陷阱

AESkey在probablePrime后生成,素数搜索消耗random不定,末段z3逆推超时,链条超预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
