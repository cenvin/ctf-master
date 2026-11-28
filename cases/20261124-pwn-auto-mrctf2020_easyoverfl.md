# 20261124 PWN · mrctf2020_easyoverflow

## 题目

- 来源：PCHAL-2026-2133（Easy）
- 题型：PWN

## 信号

64位PIE,gets溢出但用canary+check,非ret2win

## 突破口

check比较buf(-0x40)与fake_flag指针0x944的'n0t_r3@11y_f1@g',偏移48

## 弯路 / 陷阱

填48A+字符串过check触发system(/bin/sh),需先DELETE旧环境释放槽位

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
