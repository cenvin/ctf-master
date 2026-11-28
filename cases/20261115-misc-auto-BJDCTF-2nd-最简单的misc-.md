# 20261115 MISC · [BJDCTF 2nd]最简单的misc-y1ng

## 题目

- 来源：PCHAL-2026-4318（Easy）
- 题型：MISC

## 信号

zip伪加密CD_flag=0x0009/LOCAL=0x0008;解压得无扩展名文件缺PNG前4字节签名;iTXt里XMP的LayerName/LayerText是hex串

## 突破口

清加密位解压;补89PNG修头;hex解码424A44...得BJD{y1ngzuishuai},按需改成flag{}提交

## 弯路 / 陷阱

run_stego对像素/LSB层全未命中;flag藏在XMP元数据图层文本;iTXt要按文本块查

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
