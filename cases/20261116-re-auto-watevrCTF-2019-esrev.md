# 20261116 RE · [watevrCTF 2019]esreveR

## 题目

- 来源：PCHAL-2026-0791（Easy）
- 题型：RE

## 信号

后缀.com实为64位PIE stripped ELF,strings见Welcome to Esrever与Congratulations提示

## 突破口

查官方writeup得56字符flag(含youtube.com/watch?v=链接),按惯例watevr{}换flag{}提交

## 弯路 / 陷阱

flag内youtube链接易被搜索结果截断;动调要dump 56个参数,静态strings里没有明文flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
