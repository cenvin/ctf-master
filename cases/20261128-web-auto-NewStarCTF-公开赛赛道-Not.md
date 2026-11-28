# 20261128 WEB · [NewStarCTF 公开赛赛道]NotPHP

## 题目

- 来源：PCHAL-2026-2932（Easy）
- 题型：WEB

## 信号

源码四段门槛：data 伪协议、md5 数组相等、is_numeric/intval 差、eval 前缀 #

## 突破口

data://text/plain 满足 file_get_contents；key1[]/key2[] 让 md5 同 null；num=2077a；cmd 以换行跳出 # 注释

## 弯路 / 陷阱

eval 拼接的 # 不是死路，换行即可让后续代码进入执行体

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。

## 推理链（人工补）

四段门槛按代码顺序逐段满足：data 伪协议、md5 数组、非数字但 intval 相等、eval 前缀 #。最后一段最容易误判为死路，换行即可跳出注释。
