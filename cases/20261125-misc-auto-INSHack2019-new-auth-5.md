# 20261125 MISC · [INSHack2019]new-authent

## 题目

- 来源：PCHAL-2026-0594（Easy）
- 题型：MISC

## 信号

打印机追踪点MIC+TOTP,PDF印6位码240632/123325

## 突破口

库内C暴推8位seed=83427324双code验证成功

## 弯路 / 陷阱

但靶机new-authent.ctf.insecurity-insa.fr DNS失效HTTP000无法登录拿flag,seed变体提交不中

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
