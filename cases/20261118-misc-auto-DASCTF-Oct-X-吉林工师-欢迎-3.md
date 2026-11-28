# 20261118 MISC · [DASCTF Oct X 吉林工师 欢迎来到魔法世界～]魔法秘文

## 题目

- 来源：PCHAL-2026-4370（Easy）
- 题型：MISC

## 信号

PNG尾拼ZIP,flag.txt stored+ZipCrypto40字节,字体826PUA码位藏密码本

## 突破口

run_stego解出内嵌ZIP,bkcrack可用但需12字节连续明文,ASCII前缀不足

## 弯路 / 陷阱

缺思路:字体PUA到字形密码映射未破,明文疑中文,技能库已卡两次

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
