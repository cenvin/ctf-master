# 20261128 PWN · wustctf2020_easyfast

## 题目

- 来源：PCHAL-2026-2136（Easy）
- 题型：PWN

## 信号

64位stripped,NoPIE/NoRELRO,菜单add/delete/edit/backdoor(choice4需0x602090=0)

## 突破口

UAF:add(0x40)x2,delete(0),edit(0,p64(0x602080)),addx2,edit(3,p64(0))改标志,backdoor读flag

## 弯路 / 陷阱

读库命中UAF类但公开exp(cnblogs/icode.best)直接可用,靶机槽位先DELETE释放

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
