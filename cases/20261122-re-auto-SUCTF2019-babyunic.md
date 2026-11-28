# 20261122 RE · [SUCTF2019]babyunic

## 题目

- 来源：PCHAL-2026-0674（Easy）
- 题型：RE

## 信号

unicorn模拟ARM64机器码，run.sh用LD_PRELOAD un.so.1

## 突破口

func是aarch64码，运行时input your flag:fail

## 弯路 / 陷阱

缺ARM64逆向经验，capstone未找到cmp立即数

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
