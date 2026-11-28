# 20261117 RE · [FlareOn1]Shellolololol

## 题目

- 来源：PCHAL-2026-0705（Easy）
- 题型：RE

## 信号

栈构造shellcode,重组字节先XOR0x66

## 突破口

push拼出密钥nopasaurus解出get ready段

## 弯路 / 陷阱

第三段密钥依赖运行时栈,离线解不出查官方writeup

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
