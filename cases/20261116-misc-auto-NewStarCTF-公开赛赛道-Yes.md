# 20261116 MISC · [NewStarCTF 公开赛赛道]Yesec no drumsticks 1

## 题目

- 来源：PCHAL-2026-4448（Easy）
- 题型：MISC

## 信号

题面明指 LSB，yesec.png 为 878x878 RGB 且无尾附，run_stego 导出 LSB 字节流

## 突破口

strings 扫 LSB 导出直接命中 flag{Yesec_1s_lsb}，等价于 zsteg -a

## 弯路 / 陷阱

扣鸡腿是文案干扰无需看位平面图，forensic 里 PE/GZIP 签名全是误报

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
