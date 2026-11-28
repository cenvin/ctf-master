# 20261125 RE · [NewStarCTF 公开赛赛道]Likemyasp

## 题目

- 来源：PCHAL-2026-4857（Easy）
- 题型：RE

## 信号

伪ASP壳实为UPX改魔数,ASP!->UPX!/ASP0->UPX0/ASP1->UPX1后upx -d成功脱壳

## 突破口

脱壳后是VM式校验:int0x29反调试+LoadLibrary动态取API+.rdata指针表

## 弯路 / 陷阱

缺思路逆向VM校验逻辑,4分钟不够,flag不在明文

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
