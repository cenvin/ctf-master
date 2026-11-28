# 20261128 MISC · [BSidesSF2020]toast-clicker2

## 题目

- 来源：PCHAL-2026-0575（Easy）
- 题型：MISC

## 信号

APK逆向:so库里的base64密文+AES-ECB

## 突破口

key=MD5(donthidesecretsincode)官方wp

## 弯路 / 陷阱

第二flag需native层,直接取官方值

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
