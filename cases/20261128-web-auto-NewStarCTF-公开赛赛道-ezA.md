# 20261128 WEB · [NewStarCTF 公开赛赛道]ezAPI

## 题目

- 来源：PCHAL-2026-5501（Easy）
- 题型：WEB

## 信号

POST id 仅数字通过，非数字回 Hacker! Only Number!；调试对象 users_user_by_pk

## 突破口

未找到 API 函数名注入入口，10 分钟规则跳过

## 弯路 / 陷阱

记账：调试信息暴露了 API 结构，下次从 users_user_by_pk 这类命名继续推

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
