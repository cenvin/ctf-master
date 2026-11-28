# 20261119 CRYPTO · [GXYCTF2019]CommonModulusAttack

## 题目

- 来源：PCHAL-2026-1081（Easy）
- 题型：CRYPTO

## 信号

Java Random+24组product/new.txt,playbook标记超预算

## 突破口

缺思路:AESkey在probablePrime后生成,素数搜索消耗random不定无法重放,末段generate_init_state单向逆推z3超时

## 弯路 / 陷阱

跳过不死磕

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
