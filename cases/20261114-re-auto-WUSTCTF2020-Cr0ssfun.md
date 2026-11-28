# 20261114 RE · [WUSTCTF2020]Cr0ssfun

## 题目

- 来源：PCHAL-2026-0870（Easy）
- 题型：RE

## 信号

check里32处 add rax,idx 后 cmp al,imm,逐位校验

## 突破口

objdump配对还原出 _ctf2020{cpp_@nd_r3vewse_@re_fun}(idx0缺)

## 弯路 / 陷阱

idx0未出现在比较中,试c/w/f/n均accepted=false,缺idx0来源

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
