# 20261119 RE · [NewStarCTF 公开赛赛道]哈德兔的口

## 题目

- 来源：PCHAL-2026-4867（Easy）
- 题型：RE

## 信号

APK包名com.newstarctf.decode,已用androguard反出MainActivity全部逻辑和混淆串

## 突破口

decode是nativeSIMD base64+反转,RC4校验:key=decode(s),s=

## 弯路 / 陷阱

%tJ

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
