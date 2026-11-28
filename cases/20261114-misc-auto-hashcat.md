# 20261114 MISC · hashcat

## 题目

- 来源：PCHAL-2026-0519（Easy）
- 题型：MISC

## 信号

文件是OLE+EncrypyedPackage(agile AES128 SHA1 spinCount=100000)

## 突破口

无hashcat/rockyou,纯python 26次/秒爆不动

## 弯路 / 陷阱

试了50个常见口令+4位数字不划算,缺工具

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
