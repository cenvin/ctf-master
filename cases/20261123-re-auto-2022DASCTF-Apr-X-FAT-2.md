# 20261123 RE · [2022DASCTF Apr X FATE 防疫挑战赛]奇怪的交易

## 题目

- 来源：PCHAL-2026-4833（Easy）
- 题型：RE

## 信号

读库命中:PyInstaller+XXTEA+RSA

## 突破口

xdis反编译主逻辑+cup.pyc:flag→RSA(pow(m,e,n))→str每4字符打包u32→XXTEA(key=54)加密比target155组

## 弯路 / 陷阱

XXTEA解密(标准MX)还原617位c;n/e均2047位Wiener攻击得小d255位→m=pow(c,d,n)

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
