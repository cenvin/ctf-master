# 20261120 MISC · [NewStarCTF 公开赛赛道]Yesec no drumsticks 4

## 题目

- 来源：PCHAL-2026-4468（Easy）
- 题型：MISC

## 信号

黄图提示,R/G通道全255,仅B通道有变化

## 突破口

把B通道69x69像素值直接当ASCII拼出英文文本,内藏flag

## 弯路 / 陷阱

run_stego/LSB都没命中,陷阱是只看LSB,实际是整字节ASCII

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
