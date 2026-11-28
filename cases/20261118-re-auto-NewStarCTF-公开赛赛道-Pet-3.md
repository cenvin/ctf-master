# 20261118 RE · [NewStarCTF 公开赛赛道]Petals Level Up (easy)

## 题目

- 来源：PCHAL-2026-4873（Easy）
- 题型：RE

## 信号

flag=md5(input),input32字符,memcmp比变换值B=b379f170...b4ba

## 突破口

LD_PRELOAD hook memcmp成功dump A/B,输入A得0x5b(与技能库吻合),但变换值域仅64个不含target多数值

## 弯路 / 陷阱

缺状态/二次变换解析,疑链式或call rax二次变换,gdb基址/Unicorn均未复现

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
