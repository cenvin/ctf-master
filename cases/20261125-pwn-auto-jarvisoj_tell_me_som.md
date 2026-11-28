# 20261125 PWN · jarvisoj_tell_me_something

## 题目

- 来源：PCHAL-2026-1612（Easy）
- 题型：PWN

## 信号

64位栈溢出偏移136读0x100,有pop rdi/ret2csu写read@got

## 突破口

SSL靶机send payload后无ROP执行只回正常message,偏移136-152均无崩溃,疑似wrapper吞二进制

## 弯路 / 陷阱

缺可用ROP执行+libc版本

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
