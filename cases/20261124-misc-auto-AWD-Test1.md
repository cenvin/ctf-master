# 20261124 MISC · AWD-Test1

## 题目

- 来源：PCHAL-2026-5309（Easy）
- 题型：MISC

## 信号

ThinkPHP新闻CMS+题面给glzjin/123456凭据

## 突破口

后台/admin/Login/*全抛System Error异常(疑多节点session不共享),试POST多种参数名均失败

## 弯路 / 陷阱

缺思路:登录页稳定500,未拿到后台入口

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
