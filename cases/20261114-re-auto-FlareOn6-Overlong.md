# 20261114 RE · [FlareOn6]Overlong

## 题目

- 来源：PCHAL-2026-0706（Easy）
- 题型：RE

## 信号

PE32仅1KB text,主函数把.rdata 0x402008的28字节用自写UTF-8解码送MessageBox

## 突破口

脚本复刻byte>>3==0x1e/>>4==0xe/>>5==6三级分支解全部175B得I never broke...@flare-on.com

## 弯路 / 陷阱

陷阱:长度0x1c只解前11字符

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
