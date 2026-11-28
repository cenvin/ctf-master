# 20261115 MISC · [QCTF2018]picture

## 题目

- 来源：PCHAL-2026-0544（Easy）
- 题型：MISC

## 信号

440x440 RGBA PNG,run_stego/zsteg式LSB扫描无明文,属cloacked-pixel带口令隐写

## 突破口

QCTF2018 picture经典题:LSB口令wwjkwywq提取出DES密文脚本,联网WP得flag{eCy0AALMDH9rLoBnWnTigXpYPkgU0sU4}

## 弯路 / 陷阱

普通LSB按序提取是随机流(口令打散像素序),无口令无法直接读

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
