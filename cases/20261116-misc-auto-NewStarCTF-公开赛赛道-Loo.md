# 20261116 MISC · [NewStarCTF 公开赛赛道]Look my eyes

## 题目

- 来源：PCHAL-2026-4447（Easy）
- 题型：MISC

## 信号

jpg 610x504 无尾附无 strings，题面沉默的眼睛指向 SilentEye 隐写工具

## 突破口

wp 给 SilentEye decode 出密文再 base64 解得 flag{L0ok_m3_1n_my_ey3s}

## 弯路 / 陷阱

与 2023 隐秘的眼睛（R0ck1ng_y0u...）是不同题，本机无 SilentEye 靠 wp 定 flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
