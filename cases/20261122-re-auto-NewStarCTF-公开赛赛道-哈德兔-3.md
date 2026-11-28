# 20261122 RE · [NewStarCTF 公开赛赛道]哈德兔的口

## 题目

- 来源：PCHAL-2026-4867（Easy）
- 题型：RE

## 信号

APK+libcheck.so,RC4校验56字节目标@.data

## 突破口

native decode=自定义base64(SSE字符映射)+base64::decode,反射调J/K解密出类名方法名再check

## 弯路 / 陷阱

unicorn模拟SSE未成功,缺可直接跑so的Android环境/完整JNI桩,差最后decode输出

## 沉淀

> 由 `harvest.py` 自动落盘（做题时只记了信号/突破口/陷阱三行）。
> 复核时请补「为什么这样想」，这是本库唯一在意的东西。
