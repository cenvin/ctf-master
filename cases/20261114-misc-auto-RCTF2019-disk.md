# 20261114 MISC · [RCTF2019]disk

## 题目

- 来源：PCHAL-2026-0486（Easy）
- 题型：MISC

## 信号

encrypt.vmdk内rctf{unseCure_quick_form4t_vo1ume明文重复多次(快速格式化残留)

## 突破口

wp:VeraCrypt密码rctf与RCTF2019明暗双分区，隐藏卷后半段_and_corrupted_1nner_v0lume}拼全去前缀

## 弯路 / 陷阱

本机无VeraCrypt/DiskGenius挂不了隐藏卷，后半段靠wp而非本地取证

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
