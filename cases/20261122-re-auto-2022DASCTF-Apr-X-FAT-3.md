# 20261122 RE · [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易

## 题目

- 来源：PCHAL-2026-4833（Easy）
- 题型：RE

## 信号

PyInstaller32.10打包的Python逆,from cup import*有自定义encrypt

## 突破口

脱UPX+解PYZ得主逻辑:RSA n/e均2047位,Wiener攻击成功破出p/q/d

## 弯路 / 陷阱

flag=s2n→pow(m,e,n)→c分块→encrypt原地改155个32位整数与目标ᘙ比

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
