# 20261121 RE · [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易

## 题目

- 来源：PCHAL-2026-4833（Easy）
- 题型：RE

## 信号

UPX+PyInstaller的Python3.10题,RSA(pub_key=n,e)后c每4字符转整数,cup.encrypt(len,ᘡ,[54]*4)比对155个目标数

## 突破口

dump出pyc和RSA参数

## 弯路 / 陷阱

cup.pyc被PYZ加密,缺decrypt,超4分钟

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
