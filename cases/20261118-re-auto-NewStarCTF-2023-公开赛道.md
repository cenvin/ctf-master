# 20261118 RE · [NewStarCTF 2023 公开赛道]EzPE

## 题目

- 来源：PCHAL-2026-4908（Easy）
- 题型：RE

## 信号

exe头WZ应MZ且NT头90应80,修复后是flag校验程序

## 突破口

WP给出37字节enc数组,逆序异或enc[i]^=i^enc[i+1]还原

## 弯路 / 陷阱

flag{Y0u_kn0w_what_1s_PE_File_F0rmat}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
