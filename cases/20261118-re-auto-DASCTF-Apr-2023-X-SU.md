# 20261118 RE · [DASCTF Apr.2023 X SU战队2023开局之战]【简单】easyRE

## 题目

- 来源：PCHAL-2026-4892（Easy）
- 题型：RE

## 信号

PyInstaller打包Python3.11exe

## 突破口

自写CArchive提取器解压出easyRE的marshal码,反编译见random.Random(322376503)+逐字节ct=randint(0,255)^b

## 弯路 / 陷阱

逆:同种子生成randint与42字节ct异或

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
