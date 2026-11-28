# 20261114 MISC · [MRCTF2020]Hello_ misc

## 题目

- 来源：PCHAL-2026-3952（Easy）
- 题型：MISC

## 信号

rar含hello/flag.rar与try to restore it.png;MRCTF2020 Hello_misc多步隐写

## 突破口

png LSB提加密zip,数值转二进制取前2位重组得rar密码0ac1fe6b77be5dbe;docx字体色加base64隐写1换空格得flag

## 弯路 / 陷阱

多层串联:zsteg/stegsolve提zip,密码靠二进制前两位;docx需改字体色;别只解一层

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
