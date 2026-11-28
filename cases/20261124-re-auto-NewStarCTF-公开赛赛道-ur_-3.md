# 20261124 RE · [NewStarCTF 公开赛赛道]ur_so_naive

## 题目

- 来源：PCHAL-2026-4861（Easy）
- 题型：RE

## 信号

APK的libencry.so的encry对24字节逐位ror1+xor FALL密钥+rol链再异或下一位

## 突破口

onClick里key=FALL,androguard提取目标byte数组,正向关系target[i]=F(inp[i])^inp[i+1]从首字节枚举逆推

## 弯路 / 陷阱

陷阱:最后一位异或的是已改的target[0];库名apk历史目录冲突需新路径下载

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
