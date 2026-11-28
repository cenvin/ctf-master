# 20261120 MISC · [VNCTF2021]Do_you_like_Rhythm_Doctor

## 题目

- 来源：PCHAL-2026-4334（Easy）
- 题型：MISC

## 信号

rdzip关卡文件main.rdlevel,192个AddOneshotBeat

## 突破口

每行48事件按bar+beat排序,pulseType的Square/Wave当0/1,每8bit一字节

## 弯路 / 陷阱

每行6字节末尾是填充,row0-3拼得flag,库音频套路未直接命中

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
