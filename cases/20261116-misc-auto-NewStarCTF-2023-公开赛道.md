# 20261116 MISC · [NewStarCTF 2023 公开赛道]依旧是空白

## 题目

- 来源：PCHAL-2026-4535（Easy）
- 题型：MISC

## 信号

zip含White.png/White.txt;PNG的IHDR的CRC异常;txt仅空格/Tab/换行

## 突破口

CRC枚举反推真实高1044修复图片得密码s00_b4by_f0r_y0u,txt是SNOW隐写解出flag

## 弯路 / 陷阱

misc_auto查零宽与whitespace语言均未命中,不是whitespace编程而是SNOW

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
