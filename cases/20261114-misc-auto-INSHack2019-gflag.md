# 20261114 MISC · [INSHack2019]gflag

## 题目

- 来源：PCHAL-2026-0595（Easy）
- 题型：MISC

## 信号

tar内gflag是3D打印G-code(M73/G1/G28)，题面esoteric programming

## 突破口

按Z层画XY轨迹，z=0.2打印INSA{3d_pr1nt3d_fl49}，去前缀包flag{}

## 弯路 / 陷阱

散点是空心字难辨，需连线栅格化并查writeup确认

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
