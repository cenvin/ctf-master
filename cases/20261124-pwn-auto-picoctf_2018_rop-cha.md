# 20261124 PWN · picoctf_2018_rop chain

## 题目

- 来源：PCHAL-2026-1825（Easy）
- 题型：PWN

## 信号

picoCTF2018 rop chain:32位ELF gets溢出偏移28,链win1+win2+flag+0xbaaaaaad+0xdeadbaad,本地gdb验证打印flag成功

## 突破口

靶机tcp网关返回0字节(pwntools/socket/nc均空),非payload问题

## 弯路 / 陷阱

缺环境:靶机IO不转发输出,拿不到远程flag

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
