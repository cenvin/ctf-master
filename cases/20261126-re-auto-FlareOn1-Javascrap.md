# 20261126 RE · [FlareOn1]Javascrap

## 题目

- 来源：PCHAL-2026-0718（Easy）
- 题型：RE

## 信号

FlareOn1 Javascrap:zip密码malware,嵌PHP webshell(order+terms重建eval出POST触发器)

## 突破口

三层PHP混淆已逆:terms[order]→base64→POST键eval,需在线C2交互拿flag

## 弯路 / 陷阱

缺时间:靶站C2交互+webshell命令构造超预算,本地PNG仅webshell无flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
