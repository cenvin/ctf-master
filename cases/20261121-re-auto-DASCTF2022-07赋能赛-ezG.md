# 20261121 RE · [DASCTF2022.07赋能赛]ezGo

## 题目

- 来源：PCHAL-2026-4848（Easy）
- 题型：RE

## 信号

Go逆向实为Rabin加密e=2,writeup给出p/q/n/c

## 突破口

CRT求4根mp=c^((p+1)/4),组合yp*p*mq+yq*q*mp

## 弯路 / 陷阱

第4个根解出DASCTF{}明文

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
