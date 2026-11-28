# 20261115 RE · [NewStarCTF 2023 公开赛道]ELF

## 题目

- 来源：PCHAL-2026-4904（Easy）
- 题型：RE

## 信号

main先encode再base64与.rodata 0x400c20比较

## 突破口

encode=(c^0x20)+0x10,逆向(c-0x10)^0x20,先b64decode再逆变换

## 弯路 / 陷阱

别被IJKLMNOPH干扰,那是base64表;按c-0x10需&0xff

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
