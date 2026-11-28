# 20261118 PWN · bjdctf_2020_babyrop

## 题目

- 来源：PCHAL-2026-1965（Easy）
- 题型：PWN

## 信号

标准ret2libc溢出40+pop rdi0x400733

## 突破口

libc.rip按puts低12位690/read250锁定2.23-0ubuntu11,puts=0x6f690修正库里错误假设

## 弯路 / 陷阱

陷阱:库记puts偏移错+靶机占位banner记录已过时,实际真程序;先leak puts再system需页对齐

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
