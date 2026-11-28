# 20261119 RE · [NewStarCTF 公开赛赛道]Petals Level Up (easy)

## 题目

- 来源：PCHAL-2026-4873（Easy）
- 题型：RE

## 信号

32字节密码校验,flag=md5(input),两个混淆控制流变换函数

## 突破口

逆推:func1每字节xor0xdf,func2五轮ror+xor常量+邻位反馈xor(buf[i+1]未变换),从target[0x4020]倒序解出bakabakaba#AtsukoKagari#aw1dyq2r

## 弯路 / 陷阱

陷阱:邻位xor在i=N-1读的是已变换t[0],其余读未变换buf1[i+1],一度全用t导致verify失败

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
