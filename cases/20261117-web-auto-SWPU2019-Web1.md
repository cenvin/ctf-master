# 20261117 WEB · [SWPU2019]Web1

## 题目

- 来源：PCHAL-2026-1342（Easy）
- 题型：WEB

## 信号

WP命中:SWPU2019 Web1注册登录+广告二次注入

## 突破口

空格用/**/绕过,or被过滤用mysql.innodb_table_stats+无列名注入

## 弯路 / 陷阱

payload查users第2列flag,detail.php?id=1触发,CTF2{uuid}

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
