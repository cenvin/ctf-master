# 20261116 RE · [CFI-CTF 2018]powerPacked

## 题目

- 来源：PCHAL-2026-0853（Easy）
- 题型：RE

## 信号

tar内ELF 32位MSB PowerPC静态无节头，strings有UPX!，题名powerPacked

## 突破口

UPX壳ppc程序，strcmp密文EHK}kanqxgarqygtre凯撒-2得CFI{i_love_powerpc，包flag{}

## 弯路 / 陷阱

缺PPC动调qemu和upx对ppc支持，改走公开结论；原CFI{换flag{并补尾部}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
