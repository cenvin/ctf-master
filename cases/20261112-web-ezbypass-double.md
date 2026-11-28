# [MRCTF2020] Ez_bypass · 两道门两种弱类型

- 日期：2026-11-12（连刷 20 题 · 第 21 题）
- 方向：Web / 弱类型绕过（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{76b821e8-ad5a-4b53-a25d-9cf67c1084fb}`

## 信号

```php
if (md5($id) === md5($gg) && $id !== $gg) {
    echo 'You got the first step';
    if (!is_numeric($passwd) && $passwd == 1234567) { ... highlight_file('flag.php'); }
}
```

题面 `I put something in F12 for you`（源码在 F12 里）。

## 假设与排序

- **H1**：第一关要"md5 相等但值不等" → 数组让 `md5()` 返回 null，`null === null` 成立，且两个数组 `!==` 成立。
- **H2**：0e 碰撞对（QNKCDZO / 240610708）→ 两个参数名不同，`!==` 成立也可能，但 `===` 要求 md5 完全相同（都是 0e 串也只是 `==` 成立），排除。
- **H3**：`passwd` 传数组 → `is_numeric(array)` 返回 false，但 `array == 1234567` 也是 false，排除。

## 验证

```
?id[]=1&gg[]=2  +  POST passwd=1234567a
-> You got the first stepGood Job!  <flag.php 源码>
```

`passwd` 走的是 **PHP 7 的"数字前缀"规则**：`"1234567a"` 转成 1234567，`==` 成立，而 `is_numeric("1234567a")` 为 false。

## 突破口

两道门考的是**同一件事的两个侧面**：`md5` 对数组返回 null（第一关），字符串转数字只取前缀（第二关）。都不是"绕过检测"，而是让函数在非预期类型上给出非预期的返回值。

## 陷阱

- PHP 8 起 `"1234567a" == 1234567` 为 false，这条会失效；同环境下 `"1234567 "`（尾部空格）在 PHP 8 反而成立，可以互备。
- `highlight_file('flag.php')` 输出的是源码文本，flag 形如 `$flag = "CTF2{...}"`，正则要能吃 `$flag = "..."` 这种形态，`{...}` 直接匹配即可。
