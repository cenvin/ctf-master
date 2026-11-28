# 20261114 MISC · [XMAN2018排位赛]file

## 题目

- 来源：PCHAL-2026-0550（Easy）
- 题型：MISC

## 信号

10MB ext4镜像，16张cat图，rdump全导出无明文flag

## 突破口

lsdel=0、lost+found空、图片尾无附加数据

## 弯路 / 陷阱

flag应在未分配块(1392块)，需extundelete/photorec

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
