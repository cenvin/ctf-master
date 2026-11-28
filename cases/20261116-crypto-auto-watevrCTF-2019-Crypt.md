# 20261116 CRYPTO · [watevrCTF 2019]Crypto over the intrawebs

## 题目

- 来源：PCHAL-2026-1096（Easy）
- 题型：CRYPTO

## 信号

自定义流密码，out 递推含共享 KEY，用户名前缀 Houdini:/nnewram: 是已知明文

## 突破口

XOR 与加法低位只依赖 KEY 低位，逐位恢复 K 后解密 24 条会话得 watevr 花括号串

## 弯路 / 陷阱

客户端 py 被截断误导，路由表无对应项须手推，提交要把 watevr{} 改包 flag{}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
