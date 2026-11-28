# 20261120 MISC · [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]IceTea

## 题目

- 来源：PCHAL-2026-4544（Easy）
- 题型：MISC

## 信号

cap是蚁剑流量,首流hex导出UPX加壳ELF,脱壳得自定义base64表abcdefghijklmnopqrstuvwxyz0123456789...

## 突破口

流4响应标准base64解出IceTea.txt密文,再用自定义表解码得flag

## 弯路 / 陷阱

蚁剑响应需弃前2字符,双层base64:先标准后自定义表

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
