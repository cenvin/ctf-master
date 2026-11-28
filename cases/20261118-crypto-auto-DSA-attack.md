# 20261118 CRYPTO · DSA attack

## 题目

- 来源：PCHAL-2026-1009（Easy）
- 题型：CRYPTO

## 信号

4组DSA签名,sign3与sign4的r相同提示nonce重用

## 突破口

k=(h3-h4)/(s3-s4)modq恢复k,x=(s3k-h3)/r modq,g^x==y验证

## 弯路 / 陷阱

陷阱:flag是私钥x大端字节的MD5,平台要flag{}非xnuca{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
