# 20261118 CRYPTO · [Dest0g3 520迎新赛]Mr.Doctor

## 题目

- 来源：PCHAL-2026-3757（Easy）
- 题型：CRYPTO

## 信号

二次LCG(seed40位)枚举s1低12位+验证SliverAsh恢复seed=626844643882,delta=next()>>12%100(49,64,15..),sha%M^delta后long_to_bytes拼W

## 突破口

前两段解出d2a4/次,第三段断

## 弯路 / 陷阱

陷阱:源码table变量从未使用,flag内容任意字节不限于63字符集,字典法天然不全,需95^4爆破超预算

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
