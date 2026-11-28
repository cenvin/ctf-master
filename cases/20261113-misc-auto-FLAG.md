# 20261113 MISC · FLAG

## 题目

- 来源：PCHAL-2026-0470（Easy）
- 题型：MISC

## 信号

梗图PNG无尾附数据,题面提示hctf换flag;LSB位平面异常

## 突破口

RGB交错最低位(MSB-first)提取得PK头zip;按本地头解析+zlib解压出ELF,搜得hctf{dd0gf4c3tok3yb0ard4g41n~~~}

## 弯路 / 陷阱

网上scxdc3版本是另一题flag提交false;zip尾部被LSB噪声污染EOCD找不到,必须直接取deflate数据

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
