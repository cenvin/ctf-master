# 20261125 RE · [NewStarCTF 公开赛赛道]Likemyasp

## 题目

- 来源：PCHAL-2026-4857（Easy）
- 题型：RE

## 信号

ASP!魔数实为UPX壳,改ASP!/ASP0/ASP1→UPX!/UPX0/UPX1后upx -d脱壳

## 突破口

脱壳后24字节4字节打包:逐字节xor0a/14/1e移位+取反,与.data6个QWORD比较

## 弯路 / 陷阱

pefile映射VA0x140004038→raw0x2638(非0x238)逆向得flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
