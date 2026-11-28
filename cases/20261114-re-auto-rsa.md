# 20261114 RE · rsa

## 题目

- 来源：PCHAL-2026-0632（Easy）
- 题型：RE

## 信号

output/给pub.key(256bit n,e=65537)+flag.enc 32B

## 突破口

factordb直接查到p,q,求d解出明文尾部flag{decrypt_256}

## 弯路 / 陷阱

陷阱:无,纯弱模数

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
