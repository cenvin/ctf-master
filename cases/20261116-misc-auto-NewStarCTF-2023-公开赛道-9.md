# 20261116 MISC · [NewStarCTF 2023 公开赛道]BabyAntSword

## 题目

- 来源：PCHAL-2026-4540（Easy）
- 题型：MISC

## 信号

war里yesec.jsp明文密码n3wst4r

## 突破口

env有JAVA_VERSION=7u121

## 弯路 / 陷阱

ls删前有.secret 37字节,内容UUID在响应里

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
