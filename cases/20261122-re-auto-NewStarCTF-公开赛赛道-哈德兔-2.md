# 20261122 RE · [NewStarCTF 公开赛赛道]哈德兔的口

## 题目

- 来源：PCHAL-2026-4867（Easy）
- 题型：RE

## 信号

APK+libcheck.so，题面谐音My fourth half of encrypt

## 突破口

K方法用自写base64解出RC4类名/方法名和密文，check用RC4(pre)加密post比对56字节

## 弯路 / 陷阱

缺自定义base64表与onCreate的s值，时间耗尽未还原flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
