# 20261125 RE · [NewStarCTF 公开赛赛道]Likemyasp

## 题目

- 来源：PCHAL-2026-4857（Easy）
- 题型：RE

## 信号

UPX壳魔数被改成ASP!/段名ASP0-1,修复UPX!+UPX0/1后成功脱壳

## 突破口

脱壳后main用反调试int0x29+LoadLibrary动态取API+scanf比较,静态难还原

## 弯路 / 陷阱

缺时间逆向虚拟机式校验逻辑

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
