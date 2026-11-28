# 20261128 WEB · [HarekazeCTF2019]Avatar Uploader 1

## 题目

- 来源：PCHAL-2026-1274（Easy）
- 题型：WEB

## 信号

源码upload.php:finfo判image/png但getimagesize的type非PNG时输出FLAG1

## 突破口

构造PNG魔数+IHDR长度错误(13但只2字节)触发What happened分支

## 弯路 / 陷阱

套路:flash存session需带cookie跟重定向读,不能只看302

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
