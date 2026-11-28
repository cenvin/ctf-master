# 20261119 WEB · [Dest0g3 520迎新赛]SimpleRCE

## 题目

- 来源：PCHAL-2026-2853（Easy）
- 题型：WEB

## 信号

eval+超长黑名单str_ireplace

## 突破口

echo()/phpinfo()可用,glob读根受open_basedir限

## 弯路 / 陷阱

file/flag/system等被禁,读文件链式构造缺时间

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
