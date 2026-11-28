# [NewStarCTF 2023] 泄漏的秘密 · 两处泄露拼一个 flag

- 日期：2026-11-12（连刷 11 题 · 第 9 题）
- 方向：Web / 信息收集（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`flag{r0bots_1s_s0_us3ful_4nd_www.zip_1s_s0_d4ng3rous}`

## 信号

1. 题面：「找出他泄漏的**两个**敏感信息」——"两个"是明确的拆分提示。
2. `robots.txt` 200 / 34B：`PART ONE: flag{r0bots_1s_s0_us3ful`
3. `www.zip` 200 / 892B：`index.php` 里 `$PART_TWO = "_4nd_www.zip_1s_s0_d4ng3rous}";`

## 假设与排序

- **H1**：两半拼接。题面说"两个"，两处又分别标了 `PART ONE` / `PART_TWO`，几乎明示。
- H2：`www.zip` 里还有别的文件（`__MACOSX/._index.php` 只是 macOS 资源叉，无内容），排除。

## 验证

拼接 `PART ONE` + `PART_TWO`：
`flag{r0bots_1s_s0_us3ful` + `_4nd_www.zip_1s_s0_d4ng3rous}` = 完整 flag。

提交 accepted（本题保留原题 `flag{}` 格式，平台未改写为 `CTF2{}`）。

## 突破口

`robots.txt` 常被当成"只防爬虫"而忽略，它本身就是一份"不想被索引的路径清单"；`www.zip` 则是备份泄露。两个低成本入口各给一半，考的是**不要拿到一半就交**。

## 陷阱

- 半截 flag 提交会被判错，且本题 flag 前缀不是 `CTF2{}`——不要因为格式不符就否定它，先看服务端是否接受。
- `__MACOSX/._index.php` 是压缩包的 macOS 元数据，不是第二半。

## 沉淀

- playbook「多段 flag：题面的数量词就是拼装说明」；reasoning「结果偏见」补"半截 flag"变体。
