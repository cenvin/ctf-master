# 20261116 MISC · [Dest0g3 520迎新赛]Pngenius

## 题目

- 来源：PCHAL-2026-4413（Easy）
- 题型：MISC

## 信号

PNG 的 IEND 后尾附 209B 真加密 ZIP 含 flag.txt，LSB 字节流里藏 Password for zip:Weak_Pas5w0rd

## 突破口

run_stego 导出的 LSB 流直接读到密码，unzip -P 解出 Dest0g3{2908C1AA-...}

## 弯路 / 陷阱

zip_diag 判真加密、zip_real_crack 缺 bkcrack，伪加密修复无效，Dest0g3 系列须留原前缀

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
