# 2026-11-12 MISC · 图片尾部嵌 ZIP + 伪加密 + 图片马里的第二张图

## 题目

- 来源 / 题型 / 难度：BUUCTF · ningen / 藏藏藏 / 简单~中等（同族两题合并记录）

## 信号清单

1. `rfind(FFD9)` 之后还有 204 / 12807 字节 → 尾部附加数据。
2. 附加数据以 `PK\x03\x04` 开头 → ZIP；`ningen` 的条目是 `ningen.txt` 38 字节。
3. `藏藏藏` 的 ZIP 里是 `福利.docx`，docx 的 `word/media/image1.png` 是二维码。

## 验证过程

| 实验 | 结果 | 结论 |
|---|---|---|
| 直接 `unzip` ningen 内的 zip | `unable to get password` | 报「需要密码」 |
| 读本地头 flags（偏移 6）与中央目录 flags：都是 `0x0001` | 加密位置位，但条目是 STORED | 疑似**伪加密**：把两处 flag 清零 |
| 清零后再解 | 解出但 CRC 错、内容是随机字节 | 真加密，伪加密假设被证伪 |
| 密码尝试：`8368` 命中 | `flag{b025fc9ca797a67d2103bfbc407a6d5f}` | 4 位数字弱口令 |

## 弯路

- 「伪加密」是高频套路，但**伪加密解出来的数据是明文且 CRC 正确**；CRC 错 + 数据随机 = 真加密，不要在这条路上继续改字节。
- 二维码用 `cv2.QRCodeDetector` 解不出（291×291、无 quiet zone），换 `zxing-cpp` 一次成功。工具能力差异要记：**QR 首选 zxing-cpp，opencv 作备选**。

## 沉淀

> **图片尾部附加**先看有没有 `PK`/`Rar!`/`7z`；ZIP 先判伪加密（两处 flags），CRC 错就别恋战，转弱口令/掩码爆破。
> 一个文件里可以套很多层：jpg → zip → docx → png(QR) → flag，每层都问「这层的容器格式是什么」。
