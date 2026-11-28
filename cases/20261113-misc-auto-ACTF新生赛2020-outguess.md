# 20261113 MISC · [ACTF新生赛2020]outguess

## 题目

- 来源：PCHAL-2026-3920（Easy）
- 题型：MISC

## 信号

tar内flag.txt提示guess=OutGuess,exif藏核心价值观编码

## 突破口

解码得密钥abc,outguess -k abc提取ACTF{...}

## 弯路 / 陷阱

先用无密钥提取空手,密钥必须先解编码

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
