# 20261113 MISC · [GUET-CTF2019]虚假的压缩包

## 题目

- 来源：PCHAL-2026-0479（Easy）
- 题型：MISC

## 信号

Key.txt RSA c=26,e=3,n=33解出m=5

## 突破口

密码是'答案是5'(GBK编码,AES-zip需pyzipper)

## 弯路 / 陷阱

亦真亦假按hex位^5得docx,白色字体flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
