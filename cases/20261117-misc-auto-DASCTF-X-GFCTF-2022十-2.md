# 20261117 MISC · [DASCTF X GFCTF 2022十月挑战赛！]滴滴图

## 题目

- 来源：PCHAL-2026-4479（Easy）
- 题型：MISC

## 信号

zip套娃多个真/伪加密条目

## 突破口

定位到honest_dog实为PNG+尾部ZIP,lairsheep/didadida需密码

## 弯路 / 陷阱

缺密码线索:4位数字暴破失败,LSB是假阳性,超时放弃

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
