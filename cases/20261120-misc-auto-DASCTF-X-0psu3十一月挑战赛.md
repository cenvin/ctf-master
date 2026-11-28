# 20261120 MISC · [DASCTF X 0psu3十一月挑战赛｜越艰巨·越狂热]IceTea

## 题目

- 来源：PCHAL-2026-4544（Easy）
- 题型：MISC

## 信号

蚁剑webshell流量,上传ezbase(自定义base64表)加密flag.txt

## 突破口

提取elf脱壳得编码表abcdefghijklmnop...,密文IceTea.txt

## 弯路 / 陷阱

缺思路:密文边界/表映射未对齐,超4分钟铁律

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
