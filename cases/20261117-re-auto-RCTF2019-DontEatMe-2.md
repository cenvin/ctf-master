# 20261117 RE · [RCTF2019]DontEatMe

## 题目

- 来源：PCHAL-2026-0654（Easy）
- 题型：RE

## 信号

32位迷宫+blowfish,WP交叉验证

## 突破口

迷宫路径ddddwwwaaawwwddd,key=000f1a01353a3b20 blowfish加密得db824ef8...

## 弯路 / 陷阱

陷阱:题面要求flag{}包裹,RCTF{}被拒,提交2次才对

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
