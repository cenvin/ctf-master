# 20261125 PWN · jarvisoj_level4

## 题目

- 来源：PCHAL-2026-3023（Easy）
- 题型：PWN

## 信号

32位ret2libc:buf偏移140,泄露read@got末350/write末3c0差0x70,靶机SSL可达

## 突破口

libc基址对齐但版本定为2.30/2.38/x32多个候选,system/execve各候选均dumped core,ret对齐也失败

## 弯路 / 陷阱

缺确切libc版本,read末350在libc.rip无唯一匹配,超时

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
