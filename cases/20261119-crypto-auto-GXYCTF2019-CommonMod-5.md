# 20261119 CRYPTO · [GXYCTF2019]CommonModulusAttack

## 题目

- 来源：PCHAL-2026-1081（Easy）
- 题型：CRYPTO

## 信号

PRNG+双层AES+共模Hastad,链过长

## 突破口

old.txt恢复JavaRandom state_20=7277804606859,可Java反射重放72次nextBytes拿AESkey+Hastad开17根得init_state

## 弯路 / 陷阱

末段generate_init_state逆推flag存在K=int(seed,2)=flag循环依赖近似单向,超4分钟

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
