# 2026-11-12 REVERSE · UPX 脱壳取明文 + 异或累乘逆推

## 题目

- 来源 / 题型 / 难度：BUUCTF · 新年快乐 / xor / 简单
- 附件：`新年快乐.exe`（PE32，UPX 3.91，3 段）；`xor`（Mach-O 64 位）

## 信号清单

1. `新年快乐.exe` 的节名是 `UPX0/UPX1/UPX2`，`strings` 只看到壳的跳转 —— **壳题，先脱再谈分析**。
2. `xor` 是 Mach-O：GNU objdump 不支持，`strings` 只能看到 `Input your flag:` 和一段乱码 nibble，说明密文在 `__cstring`。
3. `xor` 的关键指令序列：`movsx eax,[rbp+rcx-0x110]; movsx edx,[rbp+rcx-0x10f]; xor eax,edx; mov [rbp+rcx-0x110],al` —— 这是**前缀异或累乘**（`buf[i] ^= buf[i-1]`），不是单字节 key。

## 验证过程

| 实验 | 结果 |
|---|---|
| `upx -d`（apt 装 upx-ucl） | 21 KB → 27 KB，恢复 `.text/.rdata` |
| 脱壳后搜 `.rdata` 可读串 | `please input the true flag:` / `this is true flag!` / `HappyNewYear!` |
| 提交 `flag{HappyNewYear!}` | 通过 |
| 对 Mach-O 用 `capstone` 反汇编 `__text`（`LC_SEGMENT_64` 里取 `__text` 的 addr/offset/size） | 定位校验循环（i 从 1 到 0x21） |
| 逆推：`input[0]=t[0]`，`input[i]=t[i]^t[i-1]` | `flag{QianQiuWanDai_YiTongJiangHu}` |

## 弯路

- 先试单字节 `^k`、`^i`、`^"QWB"` 循环，全失败。**看到 `buf[i]` 与 `buf[i-1]` 同时出现在 xor 两侧，就该直接认为「累乘」，别再猜 key**。
- 以为是 Mach-O → 不能用 objdump，浪费一轮；`capstone` 手撸段表 20 行就够。

## 沉淀

> 壳题先看节名（UPX0/1/2、.aspack、.vmp），能脱就脱；脱不了再谈动态。
> 异或题的三种形态：单字节 key、固定多字节 key 循环、**前缀累乘**。反汇编里 `xor reg, [i-1]` 是第三种的确凿证据。
