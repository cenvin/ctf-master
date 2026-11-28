# 20261118 RE · [NewStarCTF 公开赛赛道]哈德兔的口

## 题目

- 来源：PCHAL-2026-4867（Easy）
- 题型：RE

## 信号

APK native check:libcheck.so的check是RC4,key=decode(decode(s字段)),输入经反射libfllaa方法后RC4加密比56字节常量@0x3b000(f09010b7...)

## 突破口

androguard逆出K方法:decode常量得类名/方法名,decode是native位运算+末尾字节反转

## 弯路 / 陷阱

缺环境:so依赖bionic libc,glibc/ctypes及Unicorn模拟PLT成本过高

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
