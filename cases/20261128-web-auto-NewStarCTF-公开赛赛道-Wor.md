# 20261128 WEB · [NewStarCTF 公开赛赛道]Word-For-You(2 Gen)

## 题目

- 来源：PCHAL-2026-5146（Easy）
- 题型：WEB

## 信号

comments.php?name 报错注入可回显 XPATH syntax error

## 突破口

information_schema 列出 wfy.wfy_comments，group_concat 分段 substr 读出隐藏留言中的 flag

## 弯路 / 陷阱

updatexml 单次只回 30 字符，长串必须分段 substr 拼

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。

## 推理链（人工补）

报错回显直接给 XPATH syntax error，是 error-based 注入通道。information_schema 一次性列出表，再按列取值；updatexml 单次只回 30 字符，长串必须分段 substr 拼接。
