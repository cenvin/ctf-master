# 20261116 RE · [NPUCTF2020]你好sao啊

## 题目

- 来源：PCHAL-2026-0900（Easy）
- 题型：RE

## 信号

ELF PIE，strings含自定义表...01234{}789+/=与Input Your flag

## 突破口

变表base64：24字节按3拆4个6bit查表得npuctf{w0w+y0U+cAn+r3lllY+dAnc3}，改flag{}前缀

## 弯路 / 陷阱

题面建议包flag{}，平台答案是flag{}而非npuctf{}；密文小端需按big端分组

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
