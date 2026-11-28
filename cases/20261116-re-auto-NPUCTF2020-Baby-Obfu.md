# 20261116 RE · [NPUCTF2020]Baby Obfuscation

## 题目

- 来源：PCHAL-2026-0897（Easy）
- 题型：RE

## 信号

PE32+ 18节混淆exe，FOX1~5为gcd/nor/and/sub/pow，enc数组与key[2,3,4,5]

## 突破口

按(enc-1)//100^key+key递推15字符得NPUCTF{0bfu5er}，内容包flag{}提交

## 弯路 / 陷阱

恒真恒假分支干扰，缺IDA与angr，照搬公开化简结论自算；原NPUCTF{换flag{

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
