# 20261118 CRYPTO · [GXYCTF2019]CommonModulusAttack

## 题目

- 来源：PCHAL-2026-1081（Easy）
- 题型：CRYPTO

## 信号

24组n=c=init^17mod n+AES加密的new.txt

## 突破口

javap逆出Random流程,old.txt20个nextInt恢复种子,重放probablePrime(24/24对上product),CRT+开17次方得init

## 弯路 / 陷阱

flag需逆generate_init_state,init已知但z3逆推超时

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
