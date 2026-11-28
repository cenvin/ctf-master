# 20261119 PWN · [ZJCTF 2019]EasyHeap

## 题目

- 来源：PCHAL-2026-0245（Easy）
- 题型：PWN

## 信号

非PIE Ubuntu16堆溢出,有system@plt和free@got

## 突破口

缺思路:WP的0x7f伪造size法是magic变量填值,BSS全0导致fastbin attack失效,unlink需heap地址泄露

## 弯路 / 陷阱

fastbin打free@got改system走通流程但free未触发shell,超时

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
