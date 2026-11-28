# 20261121 PWN · babyfengshui_33c3_2016

## 题目

- 来源：PCHAL-2026-0065（Easy）
- 题型：PWN

## 信号

信号:33C3 babyfengshui堆风水,free@got泄漏成功末12位750

## 突破口

突破口:已用SSL连接+exp跑到泄漏free,但system偏移未定

## 弯路 / 陷阱

陷阱:靶机nc_ssl需ssl=True,system-free差值试多组未出shell,缺对应libc2.23版本

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
