# 20261121 RE · [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易

## 题目

- 来源：PCHAL-2026-4833（Easy）
- 题型：RE

## 信号

信号:PyInstaller+UPX的RSA验证题,pyinstxtractor解出pyc,xdis反汇编得逻辑

## 突破口

突破口:RSA密文分块=目标常量,pow(m,e,n),n含小因子5²×881

## 弯路 / 陷阱

陷阱:n剩647bit合数分解超时,e极大,时间不足,缺大数分解工具

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
