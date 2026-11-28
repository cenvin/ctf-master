# [CISCN2019 华北赛区] Hack World · 布尔盲注二分

- 日期：2026-11-12（连刷 20 题 · 第 5 题）
- 方向：Web / SQL 布尔盲注（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{fa09d7a3-e61a-40dd-b937-5af01dc20e27}`

## 信号

1. 题面直接给答案位置：`Table 'flag' and the column is 'flag'`。
2. `id=1` → `Hello, glzjin wants a girlfriend.`；`id=2` → `Do you want to be my girlfriend?`；`id=3` → `Error Occured`。
3. `1 and 1=1` → `SQL Injection Checked.`（关键词独立过滤，不是语法错）。

## 假设与排序

- **H1**：布尔盲注，两种文案就是 true/false 通道 → 先验最高（有稳定二元反馈）。
- H2：union 回显 → `1'` 返回 `bool(false)`，没有回显位，排除。
- H3：堆叠注入 → 无多语句迹象，排除。

## 验证

`and`/`or`/空格被拦，改用 `if(cond,1,2)`（无空格）：

```
if((ascii(substr((select(flag)from(flag)),1,1))>100),1,2) -> Do you want to be my girlfriend?
if((ascii(substr((select(flag)from(flag)),1,1))>50),1,2)  -> Hello, glzjin wants a girlfriend.
```

先各发一次确认哪个文案对应 true，然后二分：每字符 7 次请求，42 字符约 300 请求。

## 突破口

`>` 的返回值直接决定走 1 还是 2，所以「比较」本身就是探测手段，不需要回显位。二分把 O(94) 压到 O(7)。

## 陷阱

- `1 and 1=1` 被 WAF 单独拦，但换成 `if(...)` 后同一个 `and` 语义不再触发——**过滤的是词，不是语义**。
- 二分前不确认 true/false 对应哪个文案，会把结果整体取反。
