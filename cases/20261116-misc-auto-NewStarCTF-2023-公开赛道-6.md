# 20261116 MISC · [NewStarCTF 2023 公开赛道]R通大残

## 题目

- 来源：PCHAL-2026-4532（Easy）
- 题型：MISC

## 信号

PNG完好CRC全OK却几乎全黑,题名R通大残提示R通道隐写

## 突破口

StegSolve勾R通道8个位平面可见flag,writeup一致给flag{a96d2cc1-UUID}

## 弯路 / 陷阱

run_stego.py的LSB扫描未命中(非LSB是整通道);全黑别误判文件损坏去补字节

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
