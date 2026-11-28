# 20261116 MISC · [NewStarCTF 2023 公开赛道]阳光开朗大男孩

## 题目

- 来源：PCHAL-2026-4522（Easy）
- 题型：MISC

## 信号

zip 内 secret.txt 社会主义核心价值观 84 词，flag.txt 是 emoji 串，指向 emoji-AES

## 突破口

wp 给 key s000_h4rd_p4sssw0rdddd，emoji-AES 解得 flag{3m0ji_1s_s0000_1nt3rest1ng...}

## 弯路 / 陷阱

本地按 12 词表 base12 直解未命中，key 须去掉 this_password_is_ 前缀别用整串

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
