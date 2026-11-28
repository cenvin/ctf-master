# 20261116 RE · [安洵杯 2019]crackMe

## 题目

- 来源：PCHAL-2026-0685（Easy）
- 题型：RE

## 信号

32位PE，strings有wrong/please Input the flag；IAT HOOK MessageBoxW+VEH异常+SM4

## 突破口

变表base64解出SM4密文59d095...，密钥where_are_u_now?，答案flag{SM4foRExcepioN?!}

## 弯路 / 陷阱

缺pysm4与IDA动调，仅自验变表base64密文，SM4部分照搬公开结论

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
