# 20261123 CRYPTO · [NewStarCTF 2023 公开赛道]broadcast

## 题目

- 来源：PCHAL-2026-3818（Easy）
- 题型：CRYPTO

## 信号

Hastad广播攻击e=17,tcp+ssl靶机选1收集17组n,c

## 突破口

CRT合并后开17次整数根

## 弯路 / 陷阱

坑:pairs存[n,c]却按[c,n]解包致pow不互质误判,另recvuntil误吃banner

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
