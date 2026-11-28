# [Dest0g3 520迎新赛] EasyPHP · 错误处理器当输出通道

- 日期：2026-11-12（连刷 20 题 · 第 3 题）
- 方向：Web / PHP 错误处理 + 类型混淆（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{5a9baf5c-e1c8-416a-b7f3-c0289870e787}`

## 信号

首页 `highlight_file(__FILE__)` 把源码原样贴出来：

```php
include "fl4g.php";
$dest0g3 = $_POST['ctf'];
$time = date("H"); $timme = date("d"); $timmme = date("i");
if(($time > "24") or ($timme > "31") or ($timmme > "60")){ echo $fl4g; }
else { echo "Try harder!"; }
set_error_handler(function() use(&$fl4g) { print $fl4g; });
$fl4g .= $dest0g3;
```

正常访问恒走 `else` → `Try harder!`。

## 假设与排序

- **H1**：`set_error_handler` 已经在 `$fl4g .= $dest0g3` **之前**注册，只要让这一行报错，handler 就会 `print $fl4g` → 先验最高。
- H2：让 `date("H") > "24"` → `H` 取值 00~23，永远不成立，排除。
- H3：直接读 `fl4g.php` → include 后变量才存在，直接访问是源码泄露（但题目要求走逻辑）。

## 验证

`$fl4g` 是字符串，`.=` 一个**数组**会触发 `Array to string conversion` 警告：

```
POST ctf[]=1   -> CTF2{5a9baf5c-e1c8-416a-b7f3-c0289870e787}
POST ctf[0]=x  -> 同上
POST ctf=1     -> 无输出（正常拼接，不报错）
```

三种输入的差异正是判据：只有数组才报错，字符串不报错。

## 突破口

题目把"输出"藏在 `set_error_handler` 里，而**错误是被我们自己制造的**。不是找"怎么让 if 成立"，而是找"怎么让下一行报错"。可控输入进入一个**有类型要求的操作**（字符串拼接）= 一个可主动触发的错误源。

## 陷阱

- 第一反应会盯着 if 里的 `> "24"` 想绕过去（比如改时区、伪造 header）。实际上那段是**死代码**，真正的出口在 handler。
- handler 的注册顺序是关键：它写在 `.=` 之前，才能捕获这一行的警告。读源码时要按**执行顺序**看，不是按段落看。
