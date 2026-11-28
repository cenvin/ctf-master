# 20261125 PWN · jarvisoj_level4

## 题目

- 来源：PCHAL-2026-3023（Easy）
- 题型：PWN

## 信号

靶机TCP可用(SSL:9999)回显HelloWorld,推翻库记录IO失效

## 突破口

pwntools+DynELF解析system成功,32位ret2libc偏移140

## 弯路 / 陷阱

缺正确libc版本:read低12位与库不符,BSS越界0x804a600不可写已修正,system调用返回timeout监控截断,4分钟内无法拿shell

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
