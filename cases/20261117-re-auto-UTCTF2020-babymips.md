# 20261117 RE · [UTCTF2020]babymips

## 题目

- 来源：PCHAL-2026-0891（Easy）
- 题型：RE

## 信号

MIPS 大端 ELF,节表混淆 readelf 失效

## 突破口

capstone 反汇编找 XOR:flag[i]=enc[i]^(i+0x17)

## 弯路 / 陷阱

含反斜杠的 flag 必须 Python 直传提交,shell 转义会弄脏

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
