# 20261114 MISC · [SUCTF2018]dead_z3r0

## 题目

- 来源：PCHAL-2026-0547（Easy）
- 题型：MISC

## 信号

无后缀文件,前3行base64,后段pyc marshal(cycle.py/encryt/getPlainText/LordCasser)

## 突破口

反编译得encryt(key=LordCasser)循环异或,解密文得假flag提示c4tch th3 st3g05auru5,WP确认Stegosaurus字节码隐写flag{Z3r0_fin411y_d34d}

## 弯路 / 陷阱

marshal.loads从0xe3直取失败(FLAG_REF/死零);真flag不在异或而在pyc隐写

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
