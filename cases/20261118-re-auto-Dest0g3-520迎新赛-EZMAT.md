# 20261118 RE · [Dest0g3 520迎新赛]EZMATH

## 题目

- 来源：PCHAL-2026-4843（Easy）
- 题型：RE

## 信号

.NET6程序输入GUID,ilspycmd反编译得FormatChecker+Checker

## 突破口

Encrypt2逆num=v^(v>>25)^(v>>50),Encrypt1逆乘83987模4062393413逆元,还原32hex重组成GUID

## 弯路 / 陷阱

陷阱:输入是去横杠后的32个ASCII hex,flag要包Dest0g3{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
