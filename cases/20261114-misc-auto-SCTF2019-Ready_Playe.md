# 20261114 MISC · [SCTF2019]Ready_Player_One

## 题目

- 来源：PCHAL-2026-0489（Easy）
- 题型：MISC

## 信号

Unity IL2CPP游戏(7z 48MB)，unity3d内有592对象

## 突破口

UnityPy导出22张纹理全是美术资源，metadata/GameAssembly无明文

## 弯路 / 陷阱

flag运行时代码生成，需Il2CppDumper+IDA

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
