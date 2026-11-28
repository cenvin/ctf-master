# 20261126 RE · [NewStarCTF 2023 公开赛道]花

## 题目

- 来源：PCHAL-2026-4920（Easy）
- 题型：RE

## 信号

PE32花指令(je/jne跳1字节垃圾),函数符号泄露Rc4_Init/Rc4_Crypt

## 突破口

key=栈上WOWOWOWWOWOWOW(4个mov立即数小端),密文在0x403020,RC4对称直接解密

## 弯路 / 陷阱

objdump被花指令扰乱但main流程清晰;无需去花,直接从数据段提取key+ct

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
