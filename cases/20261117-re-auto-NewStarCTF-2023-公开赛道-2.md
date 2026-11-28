# 20261117 RE · [NewStarCTF 2023 公开赛道]AndroXor

## 题目

- 来源：PCHAL-2026-4909（Easy）
- 题型：RE

## 信号

APK的MainActivity给出25字节cArr密文,异或密钥happyx3循环

## 突破口

xor验证flag{3z_And0r1d_X0r_x1x1}

## 弯路 / 陷阱

so文件是干扰,逻辑其实在dex里

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
