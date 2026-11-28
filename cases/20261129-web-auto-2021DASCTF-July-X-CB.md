# 20261129 WEB · [2021DASCTF July X CBCTF 4th]cat flag

## 题目

- 来源：PCHAL-2026-2290（Easy）
- 题型：WEB

## 信号

源码：cmd 不能含 flag，escapeshellarg 后拼进 cat

## 突破口

escapeshellarg 让通配符失效；未找到无 flag 字串的读取路径，10 分钟规则跳过

## 弯路 / 陷阱

记账：单引号包裹意味着 glob 不展开，别再试通配符

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
