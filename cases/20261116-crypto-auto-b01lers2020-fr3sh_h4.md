# 20261116 CRYPTO · [b01lers2020]fr3sh_h4rv3st

## 题目

- 来源：PCHAL-2026-1164（Easy）
- 题型：CRYPTO

## 信号

缺思路:EXIF Artist(315)藏48字节hex,唯一信号

## 突破口

单/重复XOR、加减、steghide空密码/outguess、解压、GBK/UTF8均乱码

## 弯路 / 陷阱

4d0d1d间隔4提示重复key但穷举乱码;run_stego耗时2m40s只吐EXIF,疑缺特定key或通道工具

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
