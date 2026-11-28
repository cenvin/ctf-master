# 20261120 RE · [FlareOn5]FLEGGO

## 题目

- 来源：PCHAL-2026-0721（Easy）
- 题型：RE

## 信号

FLEGGO是FlareOn5第3题,48个PE各需密码,资源段BRICK偏移0x2AB0含password/filename/letter(XOR 0x1A)/返回值排序

## 突破口

库无精确命中,字符串只有诱饵flag{123456@flare-on.com}

## 弯路 / 陷阱

靠公开writeup得flag,题面要求flag{}包裹

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
