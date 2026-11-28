# 20261127 PWN · [OGeek2019]babyrop

## 题目

- 来源：PCHAL-2026-0232（Easy）
- 题型：PWN

## 信号

OGeek2019 babyrop,32位ELF动态链接stripped,需ret2libc泄露libc基址

## 突破口

起靶机报ERR409:active_count=1/limit=1槽位被上一题占用

## 弯路 / 陷阱

缺靶机槽位(PWN必连远程),非缺思路;可待槽位释放后重试

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
