# [ACTF2020 新生赛] BackupFile · 备份文件 + intval 弱比较

- 日期：2026-11-12（连刷 11 题 · 第 6 题）
- 方向：Web / 源码泄露 + 弱类型（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{d4c6de34-073c-4ec7-947f-0ffb055e1880}`

## 信号

1. 首页只有一句 `Try to find out source file!`（28 字节），其它路径全 28 字节。
2. 批量探测里只有 `index.php.bak` 是 347 字节，其余（`index.php~`、`.swp`、`www.zip`…）都是 28。

## 假设与排序

- **H1**：备份文件泄露源码。题面直说 "source file"，先验最高。
- H2：`/.git` 泄露 → `.git/HEAD` 返回首页 28 字节，排除。
- H3：`www.zip` → 同样 28 字节，排除。

## 验证

`index.php.bak` 源码：

```php
if(!is_numeric($key)) exit("Just num!");
$key = intval($key);
$str = "123ffwsfwefwf24r2f32ir23jrw923rskfjwtsw54w3";
if($key == $str) echo $flag;
```

`$key` 先被 `intval` 成整数，再与以 `123` 开头的字符串做松散比较 → `123 == "123ff..."` 为真。

`?key=123` 直接出 flag（`123.0`、`0123` 同样成立）。

## 突破口

`is_numeric` 只保证"长得像数字"，`intval` 又把尾巴砍掉，最后却拿整数和**字符串**比——三步各自都"安全"，串起来就漏。判断点不是"能不能过 is_numeric"，而是"比较时另一边是什么类型"。

## 陷阱

- 批量探测时**用响应大小区分命中**（28 vs 347），比逐个看内容快。
- `123.0`/`0123` 都过，说明判据是 `intval` 后的值，不是原始串。

## 沉淀

- playbook「is_numeric + intval + 松散比较」三联；复用现有工具无需新脚本。
