# 20261116 RE · [CFI-CTF 2018]Automated Reversing

## 题目

- 来源：PCHAL-2026-0852（Easy）
- 题型：RE

## 信号

tar含binaries.zip(970个小ELF)+solution.py+generator.py,generator的Lorem文本里直接藏flag

## 突破口

按solution.py读每个binary偏移0xca/cb/ce的op/key/check反运算,还原全文提取CFI{...},本地验证一致

## 弯路 / 陷阱

出题包自带解法别忽略;CFI{}须换flag{};970个binary按编号0..969遍历别漏

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
