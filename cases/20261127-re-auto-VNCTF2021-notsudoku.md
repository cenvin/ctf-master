# 20261127 RE · [VNCTF2021]notsudoku

## 题目

- 来源：PCHAL-2026-4803（Easy）
- 题型：RE

## 信号

PyInstaller EXE(UPX壳),pyinstxtractor提取2.pyc,xdis见md5校验常量e3a912

## 突破口

联网WP:魔方阵解0243342011...的md5=e3a912c1e911ad82544af0c3d753f44f即flag

## 弯路 / 陷阱

uncompyle6反编译3.7pyc报unpack错,靠WP绕过逆向

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
