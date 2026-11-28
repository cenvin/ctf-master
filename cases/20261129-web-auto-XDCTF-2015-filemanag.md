# 20261129 WEB · [XDCTF 2015]filemanager

## 题目

- 来源：PCHAL-2026-2265（Easy）
- 题型：WEB

## 信号

rename.php 的 oldname/newname 去掉扩展名；newname 支持 ../ 写文件

## 突破口

未找到读 flag 的入口，10 分钟规则跳过

## 弯路 / 陷阱

记账：只验证写方向，读方向还需要新观察层

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
