# 20261119 RE · [SUCTF2019]Akira Homework

## 题目

- 来源：PCHAL-2026-0673（Easy）
- 题型：RE

## 信号

PE32+ x64 WinRev,字符串被异或加密搜不到,PDB暴露SUCTF2019 Akira

## 突破口

多线程反调试+还原DLL+AES,key=Ak1i3aS3cre7K3y密文16字节

## 弯路 / 陷阱

库无命中,联网WP得flag{Ak1rAWin!}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
