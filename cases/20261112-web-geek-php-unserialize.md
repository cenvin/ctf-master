# [极客大挑战 2019] PHP · www.zip 泄露 + __wakeup 属性数绕过

- 日期：2026-11-12（连刷 11 题 · 第 8 题）
- 方向：Web / 反序列化（BUUCTF）
- 结果：`accepted=true`，1 分，attempt=1
- flag：`CTF2{9a70b727-9bc6-4750-8dbc-81379ab1692d}`

## 信号

1. 首页文案「每次猫猫都在我键盘上乱跳，所以我有一个良好的备份网站的习惯」→ 直指备份。
2. `www.zip` 200（5941B），解压得 `index.php`、`class.php`、`flag.php`。
3. `index.php`：`$res = unserialize(@$_GET['select']);`
4. `class.php`：`__wakeup()` 把 `username` 强制改 `guest`；`__destruct()` 要求 `password == 100` 且 `username === 'admin'`。
5. `flag.php` 里 `$flag = 'Syc{dog_dog_dog_dog}'` —— 又是诱饵（平台 flag 是 `CTF2{}`）。

## 假设与排序

- **H1**：`__wakeup` 可跳过（CVE-2016-7124）：序列化串里声明的属性数 **大于** 实际属性数，`unserialize` 失败但对象仍建立。
- H2：直接传 `username=admin` → 会被 `__wakeup` 改成 `guest`，排除。
- H3：改 `password` 为 100 但不改 username → 输出 "hello my friend"，排除。

## 验证

payload（private 属性带 `\0Name\0` 前缀，长度 14）：

```
O:4:"Name":3:{s:14:"\0Name\0username";s:5:"admin";s:14:"\0Name\0password";i:100;}
```

声明 **3** 个属性、实际 2 个 → `__wakeup` 被跳过 → `__destruct` 里 username 仍是 admin → 输出 flag。

## 突破口

出题人用 `__wakeup` 卡住 username，但 `__wakeup` 的触发依赖反序列化**成功**；属性数不匹配会让它失败却不阻止对象创建。绕过点不在"改值"，而在"让唤醒函数不执行"。

## 陷阱

- private 属性名必须带 `\0类名\0`，长度按**字节**算（`\0Name\0username` = 14）。
- URL 里 `\0` 要保留 `%00`，直接拼会被截断。
- `flag.php` 里的 `Syc{}` 是诱饵，别拿去提交。

## 沉淀

- playbook「反序列化：让 __wakeup 不执行」；reasoning「诱饵 flag」再 +1。
