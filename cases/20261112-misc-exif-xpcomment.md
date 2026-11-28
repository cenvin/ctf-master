# 2026-11-12 MISC · 文件属性里的 UTF-16 备注（EXIF 非标准标签）

## 题目

- 来源 / 题型 / 难度：BUUCTF · 文件中的秘密 / 简单
- 附件：一张 Luffy 图（JPEG，170 KB）

## 信号清单

1. 题名直指「文件中的秘密」→ 优先怀疑**文件属性/备注**（Windows 右键属性里能看到的字段），而不是像素隐写。
2. `PIL.getexif()` 返回空字典，`im.info` 只有 jfif —— 但文件头有 APP1/Exif 段（4264 + 2269 字节），说明存在**未被 PIL 映射的标签**。
3. 该段里 `0x9C9C` 标签，type=1（BYTE），count=78。

## 假设与验证

| 假设 | 验证 | 结果 |
|---|---|---|
| flag 在 EXIF ASCII 标签 | 手工解析 TIFF IFD，打印所有 type=2 | 无 |
| flag 在 Windows 扩展标签（XPComment/XPTitle） | `0x9C9C` 按 **UTF-16LE** 解码 | `flag{870c5a72806115cb5439345d8b014396}` |

手工解析要点：`Exif\0\0` → TIFF 头（`MM`/`II` 定字节序）→ IFD0 偏移 → 每条 12 字节（tag/type/count/value）→ 值 ≤4 字节内联，否则跟指针。

## 弯路

- 直接把 APP1 段当 latin1 打印：能看到一堆 `f\0l\0a\0g\0{`，但 `strings` 默认按 4 字节对齐输出，容易漏读 —— 识别 UTF-16 的「零字节间隔」特征就不会漏。

## 沉淀

> **EXIF 三查**：标准 ASCII 标签（ImageDescription/Artist）→ Windows XP* 标签（UTF-16LE）→ XMP 段（`dc:title`/`dc:description`）。
> 见到 `0x9C9C` 就按 UTF-16LE 读，不要用 `strings`。
