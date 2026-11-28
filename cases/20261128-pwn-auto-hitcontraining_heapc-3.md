# 20261128 PWN · hitcontraining_heapcreator

## 题目

- 来源：PCHAL-2026-3017（Easy）
- 题型：PWN

## 信号

64位heapcreator:off-by-one null改size致堆重叠,伪造chunk指free@GOT=0x602018 leak libc成功(free_addr末3位4f0)

## 突破口

公开exp bash-c/pwn_repo完整可用,edit free GOT为system后delete(0)触发

## 弯路 / 陷阱

缺正确libc偏移(0x83940/差值法均core),free@GOT leak字节对齐待校准,4分钟止损

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
