# 2026-11-12 MISC · 伪装 xlsx 的表格题：改扩展名 + 解包看部件

## 题目

- 来源 / 题型 / 难度：BUUCTF · [BJDCTF2020]认真你就输了 / 简单
- 附件：RAR 里 `10.xls`（19 KB）

## 信号清单

1. `xlrd` 报 `Excel xlsx file; not supported`，`openpyxl` 报 `does not support old .xls` —— **两个库互相矛盾**，只有一个解释：内容是 xlsx（`PK\x03\x04`），扩展名是 .xls。
2. 表格本身是 openpyxl 的官方示例（Sheet1/Line/Parabola/Tables，全是公式），没有业务数据 → 说明 flag 不在单元格里。

## 验证过程

| 实验 | 结果 |
|---|---|
| `head -c 8` → `PK\x03\x04` | 确认是 zip 容器 |
| `cp 10.xls 10.xlsx` 后 openpyxl 打开 | 4 个 sheet，全公式，无 flag |
| `unzip` 后 `grep -ril flag` | `xl/charts/flag.txt` + `sharedStrings.xml` |
| `cat xl/charts/flag.txt` | `flag{M9eVfi2Pc#}`（外加一句「flag is also right under this nicely made chart」） |

## 弯路

- 卡在「表格读不出来」上会以为是加密/损坏；先看**文件头**再选库，扩展名只是建议。
- Office 是 zip：`docProps/`、`xl/charts/`、`word/media/` 都是藏东西的好地方，直接解包 grep 比写解析器快。

## 沉淀

> 文档题的顺序：看文件头定真格式 → 解包 → `grep -ril flag` → 再看业务部件（charts/media/customXml）。
> 题名「认真你就输了」= 别按它说的格式认真对待。
