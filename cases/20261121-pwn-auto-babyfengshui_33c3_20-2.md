# 20261121 PWN · babyfengshui_33c3_2016

## 题目

- 来源：PCHAL-2026-0065（Easy）
- 题型：PWN

## 信号

32位NoPIE堆风水UAF,菜单add/del/show/update

## 突破口

SSL靶机成功leak free@got=804b010得libc,改写free@got为system触发core(证明改写成功)

## 弯路 / 陷阱

system参数/libc偏移未对,core未getshell;需确定远程libc版本

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
