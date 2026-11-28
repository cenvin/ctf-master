# 20261125 CRYPTO · 巨人的秘密

## 题目

- 来源：PCHAL-2026-3584（Easy）
- 题型：CRYPTO

## 信号

20MB JPG图种FFD9后藏真加密ZIP,注释Wings_of_freedom,含自由之翼jpg+进击巨人mp4

## 突破口

bkcrack拿到密钥f1e405da但JPEG头明文是压缩前的假阳性,解压inflate失败

## 弯路 / 陷阱

真正明文应是deflate流,stored头明文攻击超12分钟未收敛,预算超支止损

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
