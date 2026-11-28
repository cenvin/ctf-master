# 20261118 CRYPTO · [Dest0g3 520迎新赛]Mr.Doctor

## 题目

- 来源：PCHAL-2026-3757（Easy）
- 题型：CRYPTO

## 信号

二次LCG(seed40位),给Amiya/Rosmontis/Blaze/Doctor及前两输出,flag按4字节做sha256%seed3再异或随机delta拼成W

## 突破口

已用 Ash>>12 枚举低12位恢复s1,再解 mod D 二次方程恢复seed=626844643882并验证 Ash/SliverAsh 全对

## 弯路 / 陷阱

卡在爆破:sha256(chunk)原像空间大,字典法(小写+数字/全62/含下划线)均未匹配W首段,疑似W常量或分段字节序理解有偏差,缺正确分段解析思路

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
