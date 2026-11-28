# 20261118 MISC · [NewStarCTF 公开赛赛道]qsdz's girlfriend 2

## 题目

- 来源：PCHAL-2026-4450（Easy）
- 题型：MISC

## 信号

girlfriend.png是98x98猫脸Arnold变换图

## 突破口

参数a=0x726e,b=0x6f6c64逆变换1次即还原(WP说n是shuffle times误导)

## 弯路 / 陷阱

还原图文字=按理说这个点猪也该醒了,题面要flag{图片中的文字}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
