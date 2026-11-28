# 20261116 MISC · [BJDCTF 2nd]Real_EasyBaBa

## 题目

- 来源：PCHAL-2026-4322（Easy）
- 题型：MISC

## 信号

JPEG尾部ZIP头是PKffdeadbeef

## 突破口

补头解出hint二维码,od 命令指向 hex 点阵

## 弯路 / 陷阱

盲跑 QR 识别失败,flag 其实是把 FF 当实线的图形化数字

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
